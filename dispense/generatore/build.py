#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera le dispense PDF per tutte le materie tecniche a partire dal catalogo.

Le dispense sono spiegazioni, non trascrizioni di codice:

  - sintesi e punti chiave dell'argomento;
  - "Come funziona": spiegazioni dei concetti e di che cosa fa il codice,
    con la descrizione delle classi, dei metodi e delle proprieta';
  - "Esempi dal codice": brevi estratti (poche righe) presi dai file reali,
    solo per illustrare il concetto;
  - "Approfondimento": appunti, teoria, README, DOCX e PDF dei materiali;
  - elenco dei materiali del repository.

Il codice serve quindi a capire quali argomenti approfondire, non a essere
riprodotto per intero.

Per ogni coppia (anno, materia) produce un PDF completo con indice; per ogni
argomento produce un PDF autonomo. Aggiorna anche `dispense/data.js`.
"""

import json
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalogo
from engine import build_document

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "dispense", "pdf")

MAX_SNIPPET_LINES = 16         # righe di un singolo esempio di codice
MAX_MATERIAL_FILES = 8         # file elencati in "Materiali"
MAX_EXTRA_DOCS = 8             # documenti di approfondimento per argomento
MAX_EXTRA_CHARS = 40000        # caratteri di appunti/materiali per argomento
PDF_MAX_PAGES = 30             # non incorporare PDF piu' lunghi

NOTE_EXTS = (".md", ".txt", ".docx", ".pdf")
CODE_EXTS = (".cs", ".c", ".h", ".cpp", ".js", ".css", ".html", ".htm",
             ".ino", ".sh", ".py", ".sql", ".json", ".xml", ".fxml", ".asm")
SKIP_DIRS = {"bin", "obj", "node_modules", "packages", ".vs", ".git",
             ".vscode", "debug", "release", "build", "dist", ".idea",
             "__pycache__"}
SKIP_NAMES = {"assemblyinfo.cs", "app.config", "packages.config",
              "package-lock.json", "launchsettings.json"}
SKIP_EXTS = (".dll", ".exe", ".pdb", ".cache", ".suo", ".vsidx", ".zip",
             ".rar", ".7z", ".png", ".jpg", ".jpeg", ".gif", ".ico", ".bmp",
             ".webp", ".mp3", ".mp4", ".ttf", ".woff", ".woff2", ".eot",
             ".otf", ".sln", ".slnx", ".csproj", ".user", ".resx",
             ".settings", ".db", ".sqlite", ".pyc")


# ---------------------------------------------------------------- utilita'
def slug_anno(anno):
    return anno


def site_path(path):
    """Percorso del PDF relativo alla cartella del sito (dispense/)."""
    return os.path.relpath(path, os.path.join(ROOT, "dispense")).replace(
        os.sep, "/")


def existing_pages(path):
    with pymupdf.open(path) as doc:
        return doc.page_count


def clean_inline(text):
    """Toglie emoji, markup Markdown e tag HTML dal testo corrente."""
    text = text.replace("\ufe0f", "").replace("\u200d", "")
    text = re.sub(r"[\U0001F000-\U0001FAFF\U00002600-\U000027BF"
                  r"\U00002B00-\U00002BFF\U0001F1E6-\U0001F1FF]", "", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("**", "").replace("__", "").replace("`", "")
    text = re.sub(r"\*([^*\n]+)\*", r"\1", text)
    text = re.sub(r"[ \t]+", " ", text)
    return text.strip()


def is_noise(rel):
    rel_l = rel.lower().replace("\\", "/")
    parts = rel_l.split("/")
    if any(p in SKIP_DIRS for p in parts[:-1]):
        return True
    name = parts[-1]
    if name in SKIP_NAMES or name.endswith("designer.cs"):
        return True
    if name.endswith(".min.js") or name.endswith(".min.css"):
        return True
    if name.endswith(SKIP_EXTS):
        return True
    if "/dispense/" in "/" + rel_l + "/":
        return True
    return False


def read_text_file(path, limit=400000):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read(limit)
    except OSError:
        return None


def code_files(path):
    """File di codice indicati dalla voce (file singolo o cartella)."""
    full = os.path.join(ROOT, path)
    if os.path.isfile(full):
        return [path]
    if not os.path.isdir(full):
        return []
    found = []
    for base, dirs, files in os.walk(full):
        dirs[:] = [d for d in dirs if d.lower() not in SKIP_DIRS]
        for name in sorted(files):
            rel = os.path.relpath(os.path.join(base, name), ROOT)
            if name.lower().endswith(CODE_EXTS) and not is_noise(rel):
                found.append(rel)
                if len(found) >= 3:
                    return found
    return found


def read_docx(path):
    try:
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml")
    except (OSError, KeyError, zipfile.BadZipFile):
        return None
    try:
        root = ET.fromstring(xml)
    except ET.ParseError:
        return None
    ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    paragraphs = []
    for para in root.iter(ns + "p"):
        text = "".join(node.text or "" for node in para.iter(ns + "t"))
        paragraphs.append(text)
    return "\n\n".join(paragraphs)


def read_pdf_text(path):
    try:
        with pymupdf.open(path) as doc:
            pages = doc.page_count
            if pages > PDF_MAX_PAGES:
                return None, pages
            text = "\n\n".join(page.get_text("text") for page in doc)
    except Exception:
        return None, 0
    return text, pages


# ---------------------------------------------------------------- markdown
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
BULLET_RE = re.compile(r"^\s*([-*+]|\d+[.)])\s+(.*\S)\s*$")
TABLE_SEP_RE = re.compile(r"^:?-{2,}:?$")


def _table_rows(lines):
    rows = []
    for line in lines:
        cells = [clean_inline(c) for c in line.strip().strip("|").split("|")]
        if cells and all(TABLE_SEP_RE.match(c.replace(" ", "")) or not c
                         for c in cells):
            continue
        rows.append(cells)
    if not rows:
        return []
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    return rows


def markdown_blocks(text, label, blocks, stats):
    """Converte Markdown/testo in blocchi per il motore di impaginazione."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = text.split("\n")
    blocks.append(("h3", label))
    para, bullets = [], []

    def flush_para():
        if para:
            joined = clean_inline(" ".join(para))
            if joined:
                blocks.append(("p", joined))
            para.clear()

    def flush_bullets():
        if bullets:
            items = [clean_inline(b) for b in bullets if clean_inline(b)]
            if items:
                blocks.append(("bullets", items))
            bullets.clear()

    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            flush_para()
            flush_bullets()
            lang = stripped[3:].strip().lower()
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i].replace("\t", "    "))
                i += 1
            i += 1
            if lang.startswith("mermaid"):
                stats["mermaid"] += 1
            elif buf:
                blocks.append(("code", "\n".join(buf)))
            continue

        if stripped.startswith("|") and "|" in stripped[1:]:
            flush_para()
            flush_bullets()
            tbl = []
            while i < n and lines[i].strip().startswith("|"):
                tbl.append(lines[i])
                i += 1
            rows = _table_rows(tbl)
            if len(rows) > 1:
                cols = len(rows[0])
                if cols <= 6:
                    blocks.append(("table", (rows, [1.0 / cols] * cols)))
                else:
                    blocks.append(("bullets",
                                   [" | ".join(r) for r in rows]))
            continue

        m = HEADING_RE.match(stripped)
        if m:
            flush_para()
            flush_bullets()
            title = clean_inline(m.group(2))
            if title:
                blocks.append(("h3", title))
            i += 1
            continue

        m = BULLET_RE.match(line)
        if m:
            flush_para()
            bullets.append(m.group(2))
            i += 1
            continue

        if stripped.startswith(">"):
            flush_bullets()
            para.append(stripped.lstrip("> ").strip())
            i += 1
            continue

        if re.fullmatch(r"[-*_]{3,}", stripped):
            flush_para()
            flush_bullets()
            i += 1
            continue

        if not stripped:
            flush_para()
            flush_bullets()
            i += 1
            continue

        flush_bullets()
        para.append(stripped)
        i += 1

    flush_para()
    flush_bullets()
    if stats["mermaid"]:
        blocks.append(("note", "%d diagrammi Mermaid non riprodotti nella "
                               "dispensa: si trovano nel file originale."
                       % stats["mermaid"]))
        stats["mermaid"] = 0


def doc_blocks(rel, blocks, budget, used):
    """Aggiunge alla dispensa il contenuto esplicativo di un file."""
    full = os.path.join(ROOT, rel)
    if full in used:
        return 0
    low = rel.lower()
    stats = {"mermaid": 0}
    label = rel
    text = None

    if low.endswith(".pdf"):
        text, pages = read_pdf_text(full)
        if text is None:
            if pages:
                blocks.append(("h3", label))
                blocks.append(("note", "PDF di %d pagine non incorporato: "
                                       "consultare il file originale." % pages))
            return 0
        # il testo estratto da PDF va rifluito: le righe singole sono
        # continuazioni del paragrafo, non paragrafi separati
        text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)
        text = "\n\n".join(
            " ".join(p.split()) for p in text.split("\n\n") if p.strip())
    elif low.endswith(".docx"):
        text = read_docx(full)
        if text is None:
            return 0
    else:
        text = read_text_file(full)
    if not text or not text.strip():
        return 0

    budget_left = MAX_EXTRA_CHARS - budget
    if budget_left <= 0:
        return 0
    truncated = False
    if len(text) > budget_left:
        text = text[:budget_left]
        truncated = True

    used.add(full)
    markdown_blocks(text, label, blocks, stats)

    if truncated:
        blocks.append(("note", "Materiale molto esteso: nella dispensa e' "
                               "riportata solo una parte, il resto e' nel "
                               "file originale."))
    return len(text)


# ---------------------------------------------------------------- spiegazioni
CSHARP_KW = {"if", "for", "foreach", "while", "switch", "catch", "using",
             "return", "new", "lock", "fixed", "typeof", "sizeof", "nameof",
             "base", "this", "get", "set", "value", "var", "await"}


def _unique(seq):
    out = []
    for item in seq:
        if item and item not in out:
            out.append(item)
    return out


def _brace_body(lines, start):
    """Estratto del corpo che inizia alla riga `start` (dopo una graffa)."""
    snippet, depth, started = [], 0, False
    for line in lines[start:start + 80]:
        snippet.append(line)
        depth += line.count("{") - line.count("}")
        if "{" in line:
            started = True
        if started and depth <= 0:
            break
    return snippet


def _signature(lines, idx):
    """Riga della firma del metodo, compattata."""
    sig = lines[idx].strip()
    j = idx
    while ")" not in sig and j + 1 < len(lines) and j - idx < 4:
        j += 1
        sig += " " + lines[j].strip()
    sig = re.sub(r"\s+", " ", sig)
    return sig.split("{")[0].strip()


def summarize_csharp(rel, text):
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    classes = re.findall(r"\bclass\s+(\w+)(?:\s*:\s*([\w<>,\. ]+))?", text)
    methods = []
    for i, line in enumerate(lines):
        m = re.search(r"\b(public|private|protected|internal)\b[^;=()]*?"
                      r"\b([\w<>\[\],\.\?]+)\s+(\w+)\s*\(", line)
        if not m:
            continue
        ret, name = m.group(2), m.group(3)
        if name in CSHARP_KW or ret in CSHARP_KW or ret == "class":
            continue
        if "=>" in line:
            continue
        sig = _signature(lines, i)
        sig = re.sub(r"^(?:(?:public|private|protected|internal|static|"
                     r"virtual|override|async|sealed|extern|unsafe|partial)"
                     r"\s+)+", "", sig)
        if len(sig) > 96:
            sig = sig[:93].rstrip() + "..."
        methods.append(sig)
    props = _unique(re.findall(
        r"\b(?:public|internal|protected)\s+(?:static\s+)?"
        r"([\w<>\[\],\.\?]+)\s+(\w+)\s*\{\s*(?:get|set)", text))
    facts = []
    if classes:
        desc = ", ".join(
            "%s%s" % (c, " (deriva da %s)" % b.strip() if b else "")
            for c, b in classes[:4])
        facts.append("Il file dichiara %s %s."
                     % ("la classe" if len(classes) == 1 else "le classi",
                        desc))
    if props:
        facts.append("Proprieta' principali: %s."
                     % ", ".join(p for _c, p in props[:8]))
    if methods:
        facts.append("Metodi definiti: %s."
                     % "; ".join(methods[:6]))
    snippet = None
    caption = None
    for i, line in enumerate(lines):
        if re.search(r"\b(public|private|protected|internal)\b[^;=()]*?"
                     r"\b[\w<>\[\],\.\?]+\s+\w+\s*\([^;]*\)\s*$", line) and \
                i + 1 < len(lines) and "{" in lines[i + 1]:
            body = _brace_body(lines, i + 1)
            if 3 <= len(body) <= MAX_SNIPPET_LINES:
                snippet = _signature(lines, i) + "\n" + "\n".join(
                    l.replace("\t", "    ") for l in body).strip()
                caption = "Estratto da %s" % os.path.basename(rel)
                break
    return facts, snippet, caption


def summarize_c(rel, text):
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    funcs = re.findall(
        r"^(?:static\s+|extern\s+|inline\s+)*"
        r"(?:void|int|float|double|char|long|short|unsigned|signed|"
        r"struct\s+\w+|size_t|\w+_t)\s+\**(\w+)\s*\(([^;{]*)\)\s*\{?",
        text, re.M)
    funcs = _unique((n, p.strip()) for n, p in funcs if n not in CSHARP_KW)
    structs = re.findall(r"\bstruct\s+(\w+)", text)
    facts = []
    if structs:
        facts.append("Il file definisce %s %s."
                     % ("la struct" if len(structs) == 1 else "le struct",
                        ", ".join(_unique(structs)[:6])))
    if funcs:
        facts.append("Funzioni definite: %s."
                     % "; ".join("%s(%s)" % (n, p) if p else "%s()" % n
                                 for n, p in funcs[:8]))
    snippet = None
    caption = None
    for i, line in enumerate(lines):
        if re.match(r"^(?:static\s+)?(?:void|int|float|double|char|long|"
                    r"short|unsigned|\w+)\s+\**\w+\s*\([^;]*\)\s*\{?\s*$",
                    line) and i + 1 < len(lines) and "{" in (
                        line + lines[i + 1]):
            body = _brace_body(lines, i)
            if 3 <= len(body) <= MAX_SNIPPET_LINES:
                snippet = "\n".join(l.replace("\t", "    ")
                                    for l in body).strip()
                caption = "Estratto da %s" % os.path.basename(rel)
                break
    return facts, snippet, caption


def summarize_js(rel, text):
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    raw = re.findall(
        r"(?:function\s+(\w+)|(?:const|let|var)\s+(\w+)\s*=\s*(?:async\s*)?"
        r"\(?[^=;]*?=>|(\w+)\s*\([^)]*\)\s*\{)", text)
    funcs = _unique(next((g for g in groups if g), "") for groups in raw)
    funcs = [f for f in funcs if f and f not in CSHARP_KW]
    events = _unique(re.findall(r"addEventListener\(\s*['\"]([\w-]+)", text))
    facts = []
    if funcs:
        facts.append("Funzioni principali: %s." % ", ".join(funcs[:10]))
    if events:
        facts.append("Eventi gestiti: %s." % ", ".join(events[:10]))
    if not facts:
        facts.append("Il file contiene %d righe di codice JavaScript."
                     % len(lines))
    snippet = None
    caption = None
    for i, line in enumerate(lines):
        if re.match(r"^\s*(?:function\s+\w+|(?:const|let|var)\s+\w+\s*=)",
                    line) and "{" in line:
            body = _brace_body(lines, i)
            if 3 <= len(body) <= MAX_SNIPPET_LINES:
                snippet = "\n".join(l.replace("\t", "    ")
                                    for l in body).strip()
                caption = "Estratto da %s" % os.path.basename(rel)
                break
    return facts, snippet, caption


def summarize_html(rel, text):
    title = re.search(r"<title>(.*?)</title>", text, re.I | re.S)
    heads = _unique(re.findall(r"<h[1-3][^>]*>(.*?)</h[1-3]>", text,
                               re.I | re.S))
    heads = [clean_inline(re.sub(r"\s+", " ", h)) for h in heads]
    facts = []
    if title:
        facts.append("Titolo della pagina: %s." %
                     clean_inline(re.sub(r"\s+", " ", title.group(1))))
    if heads:
        facts.append("Sezioni principali: %s." % "; ".join(heads[:8]))
    n_input = len(re.findall(r"<input|<select|<textarea", text, re.I))
    n_tables = len(re.findall(r"<table", text, re.I))
    if n_input:
        facts.append("Contiene %d controlli di form." % n_input)
    if n_tables:
        facts.append("Contiene %d tabelle." % n_tables)
    lines = [l for l in text.replace("\t", "    ").splitlines()
             if l.strip() and not l.strip().startswith(("```", "'''"))]
    if not facts:
        facts.append("Il file contiene %d righe di markup ed esempi."
                     % len(lines))
    snippet = "\n".join(lines[:MAX_SNIPPET_LINES])
    return facts, snippet, "Struttura della pagina %s" % os.path.basename(rel)


def summarize_css(rel, text):
    selectors = _unique(re.findall(r"(^|\})\s*([^{}@/]+?)\s*\{", text))
    sel = [clean_inline(s) for _, s in selectors
           if clean_inline(s) and not clean_inline(s).startswith("@")]
    media = len(re.findall(r"@media", text))
    keyframes = len(re.findall(r"@keyframes", text))
    facts = []
    if sel:
        facts.append("Selettori principali: %s." % ", ".join(sel[:10]))
    if media:
        facts.append("Contiene %d media query (layout responsive)." % media)
    if keyframes:
        facts.append("Definisce %d animazioni @keyframes." % keyframes)
    if not facts:
        facts.append("Il file contiene %d righe di regole CSS."
                     % len(text.splitlines()))
    snippet = None
    caption = None
    for i, line in enumerate(text.splitlines()):
        if "{" in line and not line.strip().startswith(("@", "/*", "*")):
            body = _brace_body(text.splitlines(), i)
            if 3 <= len(body) <= MAX_SNIPPET_LINES:
                snippet = "\n".join(l.replace("\t", "    ")
                                    for l in body).strip()
                caption = "Regola estratta da %s" % os.path.basename(rel)
                break
    return facts, snippet, caption


def summarize_generic(rel, text):
    lines = text.splitlines()
    facts = ["Il file contiene %d righe." % len(lines)]
    snippet = "\n".join(l.replace("\t", "    ")
                        for l in lines[:MAX_SNIPPET_LINES]).strip()
    return facts, (snippet or None), "Estratto da %s" % os.path.basename(rel)


def explain_file(rel):
    text = read_text_file(os.path.join(ROOT, rel))
    if not text or not text.strip():
        return None
    low = rel.lower()
    if low.endswith(".cs"):
        facts, snip, cap = summarize_csharp(rel, text)
    elif low.endswith((".c", ".h", ".cpp")):
        facts, snip, cap = summarize_c(rel, text)
    elif low.endswith(".js"):
        facts, snip, cap = summarize_js(rel, text)
    elif low.endswith((".html", ".htm")):
        facts, snip, cap = summarize_html(rel, text)
    elif low.endswith(".css"):
        facts, snip, cap = summarize_css(rel, text)
    elif low.endswith(".ino"):
        facts, snip, cap = summarize_c(rel, text)
    else:
        facts, snip, cap = summarize_generic(rel, text)
    return {"path": rel, "facts": facts, "snippet": snip, "caption": cap}


def explanation_blocks(arg):
    """Sezione 'Come funziona' + 'Esempi dal codice'."""
    blocks = []
    authored = arg.get("spiegazioni") or []
    if authored:
        blocks.append(("h2", "Come funziona"))
        for item in authored:
            blocks.append(("h3", item["titolo"]))
            if item.get("testo"):
                blocks.append(("p", item["testo"]))
            for extra in item.get("punti") or []:
                blocks.append(("bullets", [extra]) if isinstance(extra, str)
                              else ("bullets", extra))

    examples = []
    seen = set()
    for rel in arg.get("codice") or []:
        for path in code_files(rel):
            if path in seen:
                continue
            seen.add(path)
            info = explain_file(path)
            if info:
                examples.append(info)
            if len(examples) >= 3:
                break
        if len(examples) >= 3:
            break

    if examples:
        blocks.append(("h2", "Esempi dal codice"))
        for info in examples[:2]:
            blocks.append(("h3", os.path.basename(info["path"])))
            blocks.append(("p", "File: %s" % info["path"]))
            if info["facts"]:
                blocks.append(("bullets", info["facts"]))
            if info["snippet"]:
                blocks.append(("p", info["caption"] + "."))
                blocks.append(("code", info["snippet"]))
    return blocks


def gather_notes(paths):
    notes = []
    for rel in paths:
        full = os.path.join(ROOT, rel)
        if os.path.isfile(full):
            if rel.lower().endswith(NOTE_EXTS):
                notes.append(rel)
            continue
        if not os.path.isdir(full):
            continue
        for base, dirs, files in os.walk(full):
            dirs[:] = [d for d in dirs if d.lower() not in SKIP_DIRS]
            for name in files:
                p = os.path.relpath(os.path.join(base, name), ROOT)
                if is_noise(p):
                    continue
                if name.lower().endswith(NOTE_EXTS):
                    notes.append(p)
    return sorted(set(notes))


STOPWORDS = {"con", "per", "delle", "della", "degli", "dei", "del", "dei",
             "nel", "nella", "alla", "alle", "agli", "sul", "sulla", "tra",
             "fra", "una", "uno", "gli", "che", "non", "come", "sono", "piu",
             "anche", "dal", "dallo", "dai", "dalle"}


def topic_keywords(arg):
    words = re.split(r"[^a-z0-9]+", (arg["slug"] + " " + arg["titolo"]).lower())
    return sorted({w for w in words if len(w) >= 4 and w not in STOPWORDS})


def rank_notes(notes, keywords):
    """Ordina gli appunti per attinenza all'argomento."""
    def score(rel):
        total = 0
        name = os.path.basename(rel).lower()
        total += sum(3 for k in keywords if k in name)
        text = read_text_file(os.path.join(ROOT, rel), 4000) or ""
        low = text.lower()
        total += sum(low.count(k) for k in keywords)
        return total

    scored = [(score(n), n) for n in notes]
    best = max((s for s, _ in scored), default=0)
    if best <= 0:
        return sorted(notes)[:MAX_EXTRA_DOCS]
    return [n for s, n in sorted(scored, key=lambda x: (-x[0], x[1]))
            if s > 0]


def list_material_files(path, limit=MAX_MATERIAL_FILES):
    full = os.path.join(ROOT, path)
    if os.path.isfile(full):
        return [path]
    if not os.path.isdir(full):
        return []
    found = []
    for base, dirs, files in os.walk(full):
        dirs[:] = [d for d in dirs if d.lower() not in SKIP_DIRS]
        for name in sorted(files):
            rel = os.path.relpath(os.path.join(base, name), ROOT)
            if is_noise(rel):
                continue
            found.append(rel)
            if len(found) >= limit:
                return found
    return found


def material_bullets(paths):
    items = []
    for rel in paths:
        full = os.path.join(ROOT, rel)
        if os.path.isdir(full):
            files = list_material_files(rel)
            items.append("%s/ (%d file)" % (rel, len(files)) if not files
                         else "%s/" % rel)
            items.extend(files)
        else:
            items.append(rel)
    return items


def topic_blocks(arg, used=None):
    blocks = []
    used = used if used is not None else set()
    blocks.append(("h1", arg["titolo"]))
    blocks.append(("p", arg["sintesi"]))
    blocks.append(("h2", "Punti chiave"))
    blocks.append(("bullets", arg["punti"]))
    if arg.get("tabella"):
        rows, widths = arg["tabella"]
        blocks.append(("h2", "Tabella di sintesi"))
        blocks.append(("table", (rows, widths)))
    if arg.get("nota"):
        blocks.append(("note", arg["nota"]))
    blocks.extend(explanation_blocks(arg))

    notes = gather_notes(arg.get("materiali") or [])
    notes = [p for p in notes
             if os.path.join(ROOT, p) not in
             {os.path.join(ROOT, c) for c in (arg.get("codice") or [])}]
    notes = rank_notes(notes, topic_keywords(arg))
    if notes:
        blocks.append(("h2", "Approfondimento"))
        budget = 0
        count = 0
        for rel in notes:
            if count >= MAX_EXTRA_DOCS or budget >= MAX_EXTRA_CHARS:
                break
            before = len(blocks)
            budget += doc_blocks(rel, blocks, budget, used)
            if len(blocks) > before:
                count += 1
        if count >= MAX_EXTRA_DOCS or budget >= MAX_EXTRA_CHARS:
            blocks.append(("note", "Sono presenti altri materiali nel "
                                   "repository: l'elenco completo e' in "
                                   "fondo alla dispensa."))

    if arg.get("materiali"):
        blocks.append(("h2", "Materiali nel repository"))
        blocks.append(("bullets", material_bullets(arg["materiali"])))
    return blocks


def build_subject(anno, materia, materia_slug, argomenti):
    meta = {
        "title": "Dispense di %s" % materia,
        "subtitle": "Anno scolastico %s  \u2014  spiegazioni degli argomenti "
                    "affrontati, con esempi di codice e materiali del "
                    "repository." % anno,
        "revision": "Study Archive  \u2014  revisione dicembre 2026",
        "credits": [
            "Lorenzo Perassi  \u2014  appunti e materiali personali.",
            "Fonti: lezioni, esercizi svolti, verifiche e teoria del "
            "repository Study Archive.",
        ],
        "subject": materia,
        "keywords": ", ".join(a["titolo"] for a in argomenti),
    }
    header = [materia, "Study Archive  \u2014  %s" % anno]
    label = "Dispense di %s  \u00b7  %s" % (materia, anno)
    blocks = []
    used = set()
    for i, arg in enumerate(argomenti):
        if i:
            blocks.append(("pagebreak", None))
        blocks.extend(topic_blocks(arg, used))
    pdf, entries = build_document(blocks, meta, header, label,
                                  with_index=True)
    outdir = os.path.join(OUT, slug_anno(anno), materia_slug)
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "%s-%s.pdf" % (materia_slug, anno))
    pdf.save(path, deflate=True, garbage=3)
    return path, pdf.page_count, entries


def build_topic(anno, materia, materia_slug, arg):
    meta = {
        "title": arg["titolo"],
        "subtitle": "%s  \u2014  %s" % (materia, anno),
        "subject": materia,
        "keywords": arg["titolo"],
    }
    header = [materia, "Study Archive  \u2014  %s" % anno]
    label = "%s  \u00b7  %s  \u00b7  %s" % (materia, anno, arg["titolo"])
    pdf, _ = build_document(topic_blocks(arg), meta, header, label,
                            with_index=False)
    outdir = os.path.join(OUT, slug_anno(anno), materia_slug)
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "%s.pdf" % arg["slug"])
    pdf.save(path, deflate=True, garbage=3)
    return path, pdf.page_count


def main():
    data_only = "--data-only" in sys.argv
    os.makedirs(OUT, exist_ok=True)
    data = []
    total = 0
    for entry in catalogo.DISPENSE:
        anno = entry["anno"]
        materia = entry["materia"]
        materia_slug = entry["materia_slug"]
        argomenti = entry["argomenti"]
        subj_dir = os.path.join(OUT, slug_anno(anno), materia_slug)
        subj_path = os.path.join(subj_dir, "%s-%s.pdf" % (materia_slug, anno))
        if data_only:
            subj_pages = existing_pages(subj_path)
        else:
            subj_path, subj_pages, _entries = build_subject(
                anno, materia, materia_slug, argomenti)
        total += 1
        topic_meta = []
        for arg in argomenti:
            tpath = os.path.join(subj_dir, "%s.pdf" % arg["slug"])
            if data_only:
                tpages = existing_pages(tpath)
            else:
                tpath, tpages = build_topic(anno, materia, materia_slug, arg)
            total += 1
            topic_meta.append({
                "slug": arg["slug"],
                "titolo": arg["titolo"],
                "sintesi": arg["sintesi"],
                "pagine": tpages,
                "pdf": site_path(tpath),
            })
            if not data_only:
                print("  \u2192 %s (%d pag.)" % (site_path(tpath), tpages))
        data.append({
            "anno": anno,
            "materia": materia,
            "materia_slug": materia_slug,
            "colore": catalogo.MATERIE[materia_slug]["colore"],
            "sigla": catalogo.MATERIE[materia_slug]["sigla"],
            "pagine": subj_pages,
            "pdf": site_path(subj_path),
            "argomenti": topic_meta,
        })
        print("%s / %s \u2192 %d pagine" % (anno, materia, subj_pages))

    site = {
        "anni": catalogo.ANNI,
        "materie": [
            {"slug": k, "nome": v["nome"], "colore": v["colore"],
             "sigla": v["sigla"]}
            for k, v in catalogo.MATERIE.items()
        ],
        "dispense": data,
        "totale_pdf": total,
    }
    out_js = os.path.join(ROOT, "dispense", "data.js")
    with open(out_js, "w", encoding="utf-8") as fh:
        fh.write("// Generato da generatore/build.py \u2014 non modificare a mano.\n")
        fh.write("window.DISPENSE = ")
        json.dump(site, fh, ensure_ascii=False, indent=2)
        fh.write(";\n")
    print("\nGenerati %d PDF. Dati sito: %s" % (total, out_js))


if __name__ == "__main__":
    main()
