# PHYSICS 82A - Final Examination reviewers

Lecture notes and a problem bank built from the professor's slides *82A potential* (Lectures 10/15, 10/22, 10/26 and 11/12).
Typeset in LaTeX in the same style as the M55 reviewers (small-caps running heads, ruled chapter titles, boxed key results,
copyright footer).

| PDF | What it is |
| --- | --- |
| `Lecture Notes.pdf` | Lecture Notes & Reviewer No. 1: 15 chapters, every slide topic with theory, derivations, figures and all slide examples and quizzes solved in full |
| `Problem Bank.pdf` | Lecture Notes & Reviewer No. 2: 111 problems with complete solutions (16 chapters), 30 multiple-choice questions with answer key and reasons, and a 100-point mock final examination with grading breakdown |

## Coverage

| Lecture | Topics | Notes chapters |
| --- | --- | --- |
| 10/15 | electrostatic screening and DNA, conductors in equilibrium, Earth's field, electric potential energy, electric potential, battery examples | 1-3 |
| 10/22 | point-charge potential, superposition, conservation of energy, equipotentials, electric potential and the heart (membrane, dipole, ECG, defibrillator) | 4-6 |
| 10/26 | capacitors, dielectrics, series and parallel, energy stored | 7-8 |
| 11/12 | current and drift velocity, Ohm's law, resistivity and temperature, colour code, power, EMF and internal resistance, meters, AC/DC, resistor networks, Kirchhoff's rules | 9-14 |

Chapter 15 of the notes is a formula sheet, a list of common mistakes and a conceptual self-test.

## Source layout

```
src/
├── build.ps1                 # builds both documents and copies the PDFs to the repo root
├── shared/preamble.tex       # common look (matches the M55 reviewers)
├── lecture-notes/
│   ├── lecture-notes.tex     # main file: \input's the chapters in order
│   ├── sections/             # one .tex file per chapter
│   └── figures/              # make_figures.py + generated equipotential figures
└── problem-bank/
    ├── problem-bank.tex
    └── sections/
```

## Building

Requires a TeX distribution with `latexmk` (MiKTeX or TeX Live) and, only if you regenerate the figures, Python with
`numpy` and `matplotlib`.

```powershell
powershell -ExecutionPolicy Bypass -File .\src\build.ps1              # both documents
powershell -ExecutionPolicy Bypass -File .\src\build.ps1 -Only lecture-notes
powershell -ExecutionPolicy Bypass -File .\src\build.ps1 -Figures     # regenerate figures first
```

The professor's slides are not included in this repository.
