# School

Personal archive for ITIS notes, assignments, coding exercises and school projects.

## Structure
The repository is organized by school year and subject:

- `2024-2025/`
  - `AUTOCAD/`
  - `INFORMATICA/`
- `2025-2026/`
  - `COMPITI-VACANZE/`
  - `INFORMATICA/`, `SISTEMI&RETI/`, `TPSIT/`, `TELECOMUNICAZIONI/`
  - `INGLESE/`, `ITALIANO/`, `STORIA/`
- `2026-2027/`
  - `INFORMATICA/`, `SISTEMI&RETI/`, `TPSIT/`, `TELECOMUNICAZIONI/`, `MATEMATICA/`
  - `ENGLISH/`, `STORIA/`
- `SELF-LEARN/`
  - `OLICYBER/` — cybersecurity training notes and scripts
  - `PYTHON/` — self-study material

Each subject folder contains lessons, exercises, projects and reference material (PDFs, slides, solution archives) named by date where possible.

## Dispense
`dispense/` contains study handouts for the technical subjects (Informatica, Sistemi e Reti, TPSIT, Telecomunicazioni), organised by school year and topic. Each topic has its own PDF (summary, key points, code examples, source material) and every subject/year also has a combined PDF with a clickable index.

- `dispense/index.html` — browse by year, subject and topic, with search, open and download
- `dispense/pdf/<year>/<subject>/` — generated PDFs
- `dispense/generatore/` — catalog and layout engine (PyMuPDF) used to rebuild everything

## Conventions
- Subject folders use Italian names reflecting the school subjects (`SISTEMI&RETI`, `TPSIT`, ...).
- Some TPSIT projects are tracked as **git submodules**, each with its own repository.
- Commits are grouped by topic (subject/project) rather than mixed together.

## Purpose
This repository is used to organize study material, exercises and projects during my school years. It helps me track progress and keep everything structured over time.

## Notes
Some files may be incomplete or work-in-progress as they reflect ongoing study and practice. Build artifacts (`bin/`, `obj/`, `.vs/`) are excluded via `.gitignore`.
