#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera le dispense PDF per tutte le materie tecniche a partire dal catalogo.

Per ogni coppia (anno, materia) produce un PDF completo con indice; per ogni
argomento produce un PDF autonomo. Aggiorna anche `dispense/data.js` con i
metadati usati dal sito statico.
"""

import json
import os
import sys

import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalogo
from engine import build_document

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "dispense", "pdf")

MAX_CODE_LINES = 42
MAX_MATERIAL_FILES = 8
CODE_SUFFIXES = (".cs", ".c", ".h", ".cpp", ".js", ".css", ".html", ".ino",
                 ".sh", ".py", ".sql", ".json")


def slug_anno(anno):
    return anno


def read_excerpt(path, limit=MAX_CODE_LINES):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            lines = fh.read().splitlines()
    except OSError:
        return None, 0
    total = len(lines)
    return "\n".join(lines[:limit]), total


def list_material_files(path, limit=MAX_MATERIAL_FILES):
    full = os.path.join(ROOT, path)
    if os.path.isfile(full):
        return [path]
    if not os.path.isdir(full):
        return []
    found = []
    for base, _dirs, files in os.walk(full):
        for name in sorted(files):
            if name.lower().endswith(CODE_SUFFIXES) or name.lower().endswith(
                    (".md", ".txt", ".fprg", ".pdf", ".docx", ".ods", ".xlsx")):
                rel = os.path.relpath(os.path.join(base, name), ROOT)
                found.append(rel)
                if len(found) >= limit:
                    return found
    return found


def topic_blocks(arg, with_cover=False):
    blocks = []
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
    if arg.get("codice"):
        blocks.append(("h2", "Esempi dal codice"))
        for rel in arg["codice"]:
            full = os.path.join(ROOT, rel)
            blocks.append(("h3", os.path.basename(rel)))
            blocks.append(("p", "File: %s" % rel))
            code, total = read_excerpt(full)
            if code is None:
                blocks.append(("note", "File non disponibile: %s" % rel))
                continue
            blocks.append(("code", code))
            if total > MAX_CODE_LINES:
                blocks.append(("note",
                               "Estratto delle prime %d righe su %d totali."
                               % (MAX_CODE_LINES, total)))
    if arg.get("materiali"):
        blocks.append(("h2", "Materiali nel repository"))
        items = []
        for rel in arg["materiali"]:
            full = os.path.join(ROOT, rel)
            if os.path.isdir(full):
                files = list_material_files(rel)
                items.append("%s/ (%d file)" % (rel, len(files)) if not files
                             else "%s/" % rel)
                items.extend("    " + os.path.relpath(f, rel)
                             for f in files)
            else:
                items.append(rel)
        blocks.append(("bullets", items))
    return blocks


def build_subject(anno, materia, materia_slug, argomenti):
    meta = {
        "title": "Dispense di %s" % materia,
        "subtitle": "Anno scolastico %s  \u2014  raccolta degli argomenti "
                    "affrontati e dei materiali del repository." % anno,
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
    for i, arg in enumerate(argomenti):
        if i:
            blocks.append(("pagebreak", None))
        blocks.extend(topic_blocks(arg))
    pdf, entries = build_document(blocks, meta, header, label,
                                  with_index=True)
    outdir = os.path.join(OUT, slug_anno(anno), materia_slug)
    os.makedirs(outdir, exist_ok=True)
    filename = "%s-%s.pdf" % (materia_slug, anno)
    path = os.path.join(outdir, filename)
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


def site_path(path):
    """Percorso del PDF relativo alla cartella del sito (dispense/)."""
    return os.path.relpath(path, os.path.join(ROOT, "dispense")).replace(
        os.sep, "/")


def existing_pages(path):
    with pymupdf.open(path) as doc:
        return doc.page_count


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
        subj_path = os.path.join(subj_dir, "%s-%s.pdf" %
                                 (materia_slug, anno))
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
