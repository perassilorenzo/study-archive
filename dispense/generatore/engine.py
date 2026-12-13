#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Motore di impaginazione per le dispense dello Study Archive.

A4, intestazione su ogni pagina, indice con leader puntinati, corpo
giustificato, blocchi di codice su fondo grigio, tabelle e box
"Sintesi"/"Nota". Ispirato all'impaginazione delle dispense del corso.
"""

import os
import pymupdf

BASE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

FONTS = {
    "serif": os.path.join(FONT_DIR, "DejaVuSerif.ttf"),
    "serifb": os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf"),
    "serifi": os.path.join(FONT_DIR, "DejaVuSerif.ttf"),
    "sans": os.path.join(FONT_DIR, "DejaVuSans.ttf"),
    "sansb": os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"),
    "sansi": "/usr/share/fonts/truetype/ubuntu/Ubuntu-RI.ttf",
    "mono": os.path.join(FONT_DIR, "DejaVuSansMono.ttf"),
    "monob": os.path.join(FONT_DIR, "DejaVuSansMono-Bold.ttf"),
}
_FONT_OBJ = {k: pymupdf.Font(fontfile=v) for k, v in FONTS.items()}

# ---------------------------------------------------------------- geometria
PW, PH = 595.28, 841.89
ML, MR = 56.0, 56.0
MT, MB = 96.0, 58.0
CW = PW - ML - MR
BOTTOM = PH - MB

# ---------------------------------------------------------------- colori
INK = (0.10, 0.10, 0.11)
MUTED = (0.36, 0.38, 0.42)
ACCENT = (0.12, 0.21, 0.37)
RULE = (0.62, 0.66, 0.71)
CODE_BG = (0.957, 0.961, 0.969)
CODE_BORDER = (0.84, 0.86, 0.89)
SINT_BG = (0.925, 0.941, 0.965)
SINT_BAR = (0.12, 0.21, 0.37)
NOTE_BG = (0.984, 0.965, 0.906)
NOTE_BAR = (0.72, 0.57, 0.18)
TBL_HEAD = (0.906, 0.918, 0.937)
TBL_BORDER = (0.78, 0.81, 0.85)


def tw(font, size, text):
    return _FONT_OBJ[font].text_length(text, size)


def put(page, x, y, text, font, size, color=INK):
    if not text:
        return
    page.insert_text((x, y), text, fontname=font, fontfile=FONTS[font],
                     fontsize=size, color=color)


def wrap(font, size, text, maxw):
    lines, cur = [], ""
    for word in text.split():
        candidate = word if not cur else cur + " " + word
        if tw(font, size, candidate) <= maxw:
            cur = candidate
            continue
        if cur:
            lines.append(cur)
            cur = ""
        if tw(font, size, word) <= maxw:
            cur = word
            continue
        chunk = ""
        for ch in word:
            if tw(font, size, chunk + ch) <= maxw:
                chunk += ch
            else:
                if chunk:
                    lines.append(chunk)
                chunk = ch
        cur = chunk
    if cur:
        lines.append(cur)
    return lines


def draw_justified(page, x, y, line, font, size, maxw):
    words = line.split()
    if len(words) < 2:
        put(page, x, y, line, font, size)
        return
    widths = [tw(font, size, w) for w in words]
    natural = sum(widths) + tw(font, size, " ") * (len(words) - 1)
    extra = maxw - natural
    gap = tw(font, size, " ") + (extra / (len(words) - 1) if extra > 0 else 0)
    cx = x
    for w, wd in zip(words, widths):
        put(page, cx, y, w, font, size)
        cx += wd + gap


class Doc:
    S_BODY = 9.8
    LEAD_BODY = 13.4
    S_CODE = 7.9
    LEAD_CODE = 10.1

    def __init__(self, page_offset=0, header=None, doc_label=""):
        self.pdf = pymupdf.open()
        self.page_offset = page_offset
        self.header = header or ["Informatica", "Study Archive"]
        self.doc_label = doc_label
        self.page = None
        self.cursor = 0
        self.index = 0
        self.entries = []
        self.h1_no = 0
        self.h2_no = 0

    def new_page(self):
        self.index += 1
        self.page = self.pdf.new_page(width=PW, height=PH)
        self._header()
        self.cursor = MT

    def _header(self):
        p = self.page
        put(p, ML, 44, self.header[0], "sansb", 8.4, INK)
        put(p, ML, 56, self.header[1] if len(self.header) > 1 else
            "Study Archive  \u2014  appunti personali", "sans", 7.4, MUTED)
        if self.doc_label:
            put(p, ML, 68, self.doc_label, "sansi", 7.4, MUTED)
        label = "pag  %d" % (self.index + self.page_offset)
        put(p, PW - MR - tw("sansb", 8.4, label), 44, label, "sansb", 8.4, INK)
        shape = p.new_shape()
        shape.draw_line((ML, 78), (PW - MR, 78))
        shape.finish(color=RULE, width=0.7)
        shape.commit()

    def space(self, h):
        self.cursor += h

    def ensure(self, h):
        if self.cursor + h > BOTTOM:
            self.new_page()
            return True
        return False

    def h1(self, title):
        self.new_page()
        self.h1_no += 1
        self.h2_no = 0
        num = str(self.h1_no)
        self.entries.append((1, num, title, self.index + self.page_offset))
        put(self.page, ML, self.cursor + 16, "%s.  %s" % (num, title),
            "sansb", 16.5, ACCENT)
        self.cursor += 30
        shape = self.page.new_shape()
        shape.draw_line((ML, self.cursor), (PW - MR, self.cursor))
        shape.finish(color=RULE, width=0.8)
        shape.commit()
        self.cursor += 14

    def h2(self, title, numbered=True):
        if numbered:
            self.h2_no += 1
            num = "%d.%d" % (self.h1_no, self.h2_no)
            self.entries.append((2, num, title, self.index + self.page_offset))
            label = "%s  %s" % (num, title)
        else:
            label = title
        self.ensure(84)
        put(self.page, ML, self.cursor + 12, label, "sansb", 12.2, ACCENT)
        self.cursor += 20

    def h3(self, title):
        self.ensure(50)
        put(self.page, ML, self.cursor + 10, title, "sansb", 10.3, INK)
        self.cursor += 16

    def paragraph(self, text):
        lines = wrap("serif", self.S_BODY, text, CW)
        self.ensure(min(len(lines), 3) * self.LEAD_BODY + 2)
        for i, line in enumerate(lines):
            if self.cursor + self.LEAD_BODY > BOTTOM:
                self.new_page()
            if i == len(lines) - 1:
                put(self.page, ML, self.cursor + self.S_BODY, line,
                    "serif", self.S_BODY)
            else:
                draw_justified(self.page, ML, self.cursor + self.S_BODY,
                               line, "serif", self.S_BODY, CW)
            self.cursor += self.LEAD_BODY
        self.cursor += 4

    def bullets(self, items, indent=16.0):
        for item in items:
            lines = wrap("serif", self.S_BODY, item, CW - indent)
            self.ensure(min(len(lines), 2) * self.LEAD_BODY + 2)
            put(self.page, ML + 2, self.cursor + self.S_BODY, "\u2022",
                "serif", self.S_BODY, ACCENT)
            for line in lines:
                if self.cursor + self.LEAD_BODY > BOTTOM:
                    self.new_page()
                put(self.page, ML + indent, self.cursor + self.S_BODY,
                    line, "serif", self.S_BODY)
                self.cursor += self.LEAD_BODY
            self.cursor += 2
        self.cursor += 2

    def code(self, text):
        text = text.strip("\n")
        raw_lines = text.split("\n")
        lines = []
        maxw = CW - 16
        for raw in raw_lines:
            if tw("mono", self.S_CODE, raw) <= maxw:
                lines.append(raw)
            else:
                chunk = ""
                for ch in raw:
                    if tw("mono", self.S_CODE, chunk + ch) <= maxw:
                        chunk += ch
                    else:
                        lines.append(chunk)
                        chunk = ch
                lines.append(chunk)
        i = 0
        while i < len(lines):
            avail = BOTTOM - self.cursor - 10
            fit = int((avail - 8) // self.LEAD_CODE)
            if fit < 3:
                self.new_page()
                continue
            chunk = lines[i:i + fit]
            h = len(chunk) * self.LEAD_CODE + 10
            shape = self.page.new_shape()
            shape.draw_rect(pymupdf.Rect(ML, self.cursor, PW - MR,
                                         self.cursor + h))
            shape.finish(fill=CODE_BG, color=CODE_BORDER, width=0.6)
            shape.commit()
            y = self.cursor + 8 + self.S_CODE
            for line in chunk:
                put(self.page, ML + 8, y, line, "mono", self.S_CODE)
                y += self.LEAD_CODE
            self.cursor += h + 6
            i += len(chunk)
            if i < len(lines):
                self.new_page()

    def _box(self, text, title, bg, bar, title_color, size=9.2, lead=12.6):
        lines = wrap("serif", size, text, CW - 26)
        h = len(lines) * lead + 30
        self.ensure(h + 8)
        shape = self.page.new_shape()
        shape.draw_rect(pymupdf.Rect(ML, self.cursor, PW - MR,
                                     self.cursor + h))
        shape.finish(fill=bg, color=bg)
        shape.commit()
        shape = self.page.new_shape()
        shape.draw_rect(pymupdf.Rect(ML, self.cursor, ML + 3,
                                     self.cursor + h))
        shape.finish(fill=bar, color=bar)
        shape.commit()
        put(self.page, ML + 12, self.cursor + 14, title.upper(), "sansb",
            7.4, title_color)
        y = self.cursor + 28
        for line in lines:
            put(self.page, ML + 12, y, line, "serif", size)
            y += lead
        self.cursor += h + 10

    def sintesi(self, text):
        self._box(text, "Sintesi", SINT_BG, SINT_BAR, ACCENT)

    def note(self, text, title="Nota"):
        self._box(text, title, NOTE_BG, NOTE_BAR, NOTE_BAR, size=9.0,
                  lead=12.2)

    def table(self, rows, widths, header=True, font_size=8.6):
        usable = CW
        cols = [usable * w for w in widths]
        x0 = ML

        def row_height(cells, header_row=False):
            hs = []
            for cell, cw in zip(cells, cols):
                lines = wrap("sansb" if header_row else "sans", font_size,
                             cell, cw - 10)
                hs.append(len(lines))
            return max(hs) * 11.6 + 10

        def fill_rect(rect, color):
            shape = self.page.new_shape()
            shape.draw_rect(rect)
            shape.finish(fill=color, color=color)
            shape.commit()

        def draw_row(cells, header_row=False, zebra=False):
            h = row_height(cells, header_row)
            top = self.cursor
            if header_row:
                fill_rect(pymupdf.Rect(x0, top, x0 + usable, top + h),
                          TBL_HEAD)
            elif zebra:
                fill_rect(pymupdf.Rect(x0, top, x0 + usable, top + h),
                          (0.975, 0.979, 0.986))
            x = x0
            for cell, cw in zip(cells, cols):
                shape = self.page.new_shape()
                shape.draw_rect(pymupdf.Rect(x, top, x + cw, top + h))
                shape.finish(color=TBL_BORDER, width=0.5)
                shape.commit()
                lines = wrap("sansb" if header_row else "sans", font_size,
                             cell, cw - 10)
                y = top + 7 + font_size
                for line in lines:
                    put(self.page, x + 5, y, line,
                        "sansb" if header_row else "sans", font_size, INK)
                    y += 11.6
                x += cw
            self.cursor += h

        body = rows[1:] if header else rows
        header_row = rows[0] if header else None
        total = 0
        if header_row is not None:
            total += row_height(header_row, True)
        total += sum(row_height(r) for r in body)
        if total <= (BOTTOM - MT) and self.cursor + total > BOTTOM:
            self.new_page()

        if header_row is not None:
            self.ensure(row_height(header_row, True) + 2)
            draw_row(header_row, header_row=True)

        for i, row in enumerate(body):
            h = row_height(row)
            if self.cursor + h + 2 > BOTTOM:
                self.new_page()
                if header_row is not None:
                    draw_row(header_row, header_row=True)
            draw_row(row, zebra=(i % 2 == 1))
        self.cursor += 8


def dispatch(doc, kind, value):
    if kind == "h1":
        doc.h1(value)
    elif kind == "h2":
        doc.h2(value)
    elif kind == "h3":
        doc.h3(value)
    elif kind == "p":
        doc.paragraph(value)
    elif kind == "bullets":
        doc.bullets(value)
    elif kind == "code":
        doc.code(value)
    elif kind == "note":
        if isinstance(value, tuple):
            doc.note(value[0], value[1])
        else:
            doc.note(value)
    elif kind == "sintesi":
        doc.sintesi(value)
    elif kind == "table":
        rows, widths = value
        doc.table(rows, widths)
    elif kind == "space":
        doc.space(value)
    elif kind == "pagebreak":
        doc.new_page()
    else:
        raise ValueError("blocco sconosciuto: %s" % kind)


def render_index(pdf, entries, meta, offset, header, doc_label):
    page = None
    idx = 0

    def new():
        nonlocal page, idx
        idx += 1
        page = pdf.new_page(width=PW, height=PH)
        put(page, ML, 44, header[0], "sansb", 8.4, INK)
        put(page, ML, 56, header[1] if len(header) > 1 else
            "Study Archive  \u2014  appunti personali", "sans", 7.4, MUTED)
        if doc_label:
            put(page, ML, 68, doc_label, "sansi", 7.4, MUTED)
        label = "pag  %d" % idx
        put(page, PW - MR - tw("sansb", 8.4, label), 44, label, "sansb",
            8.4, INK)
        shape = page.new_shape()
        shape.draw_line((ML, 78), (PW - MR, 78))
        shape.finish(color=RULE, width=0.7)
        shape.commit()

    new()
    put(page, ML, 128, meta["title"], "sansb", 24, ACCENT)
    sub_lines = wrap("sans", 11.5, meta["subtitle"], CW)
    sy = 154
    for line in sub_lines:
        put(page, ML, sy, line, "sans", 11.5, MUTED)
        sy += 15
    y = max(sy + 10, 200)
    shape = page.new_shape()
    shape.draw_line((ML, y), (PW - MR, y))
    shape.finish(color=RULE, width=0.8)
    shape.commit()
    put(page, ML, y - 10, meta["revision"], "sans", 8.2, MUTED)
    for line in meta["credits"]:
        put(page, ML, y + 16, line, "serif", 9.0, INK)
        y += 13
    y += 44
    put(page, ML, y, "Indice", "sansb", 15, ACCENT)
    y += 22
    page_y = y

    line_h = 13.2
    for level, num, title, pno in entries:
        if page_y + line_h > BOTTOM - 6:
            new()
            page_y = MT + 6
        if level == 1:
            page_y += 4
            label = "%s.  %s" % (num, title)
            put(page, ML, page_y, label, "serifb", 10.0, INK)
            size = 10.0
        else:
            label = "%s  %s" % (num, title)
            put(page, ML + 16, page_y, label, "serif", 9.2, INK)
            size = 9.2
        left = tw("serifb" if level == 1 else "serif", size, label) + (
            16 if level == 2 else 0)
        right_txt = str(pno)
        rw = tw("serif", 9.2, right_txt)
        dots_x0 = ML + left + 5
        dots_x1 = PW - MR - rw - 5
        if dots_x1 > dots_x0:
            dot_w = tw("serif", 9.2, ".")
            step = dot_w * 2.2
            x = dots_x0
            while x < dots_x1:
                put(page, x, page_y, ".", "serif", 9.2, MUTED)
                x += step
        put(page, PW - MR - rw, page_y, right_txt, "serif", 9.2, INK)
        rect = pymupdf.Rect(ML, page_y - 10, PW - MR, page_y + 3)
        if 0 < pno <= pdf.page_count:
            page.insert_link({"kind": pymupdf.LINK_GOTO, "from": rect,
                              "page": pno - 1, "to": pymupdf.Point(0, 0)})
        page_y += line_h
    return idx


def build_document(blocks, meta, header, doc_label, with_index=True):
    """Costruisce il PDF. Restituisce (documento, voci_indice)."""
    if not with_index:
        final = pymupdf.open()
        doc = Doc(page_offset=0, header=header, doc_label=doc_label)
        doc.pdf = final
        for kind, value in blocks:
            dispatch(doc, kind, value)
        final.set_metadata({
            "title": meta["title"],
            "author": "Lorenzo Perassi",
            "subject": meta.get("subject", ""),
            "keywords": meta.get("keywords", ""),
            "creator": "Study Archive",
            "producer": "PyMuPDF",
        })
        return final, doc.entries

    # 1) layout a secco per contare le voci e le pagine
    dry = pymupdf.open()
    dry_doc = Doc(page_offset=0, header=header, doc_label=doc_label)
    dry_doc.pdf = dry
    for kind, value in blocks:
        dispatch(dry_doc, kind, value)
    rows_per_page = int((BOTTOM - MT - 12) / 13.2)
    est_pages = max(1, (len(dry_doc.entries) + rows_per_page - 1) //
                    rows_per_page)

    # 2) indice provvisorio per ottenere il numero di pagine dell'indice
    dummy = [(lvl, num, title, 0) for (lvl, num, title, _p) in
             dry_doc.entries]
    toc_pdf = pymupdf.open()
    T = render_index(toc_pdf, dummy, meta, est_pages, header, doc_label)

    # 3) layout definitivo con l'offset
    final = pymupdf.open()
    doc = Doc(page_offset=T, header=header, doc_label=doc_label)
    doc.pdf = final
    for kind, value in blocks:
        dispatch(doc, kind, value)

    # 4) indice definitivo e unione
    toc_pdf = pymupdf.open()
    T2 = render_index(toc_pdf, doc.entries, meta, T, header, doc_label)
    if T2 != T:
        final = pymupdf.open()
        doc = Doc(page_offset=T2, header=header, doc_label=doc_label)
        doc.pdf = final
        for kind, value in blocks:
            dispatch(doc, kind, value)
        toc_pdf = pymupdf.open()
        T = render_index(toc_pdf, doc.entries, meta, T2, header, doc_label)
    final.insert_pdf(toc_pdf, start_at=0)

    # doc.entries contiene gia' i numeri assoluti di pagina (offset indice T)
    entries = []
    for lvl, num, title, pno in doc.entries:
        entries.append((lvl, num, title, pno))
    final.set_toc([[e[0], "%s  %s" % (e[1], e[2]), e[3]] for e in entries])
    final.set_metadata({
        "title": meta["title"],
        "author": "Lorenzo Perassi",
        "subject": meta.get("subject", ""),
        "keywords": meta.get("keywords", ""),
        "creator": "Study Archive",
        "producer": "PyMuPDF",
    })
    return final, entries
