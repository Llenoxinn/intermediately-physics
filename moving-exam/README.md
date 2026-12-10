# Physics 82.1 Moving Exam Reviewer

Answers to every review problem in `82.1 Moving exam guidelines.pdf`, plus two extra 20-station practice rounds for the lab moving exam. Every question is copied first, and its answer follows right after it.

## The exam

- 20 stations covering all lab activities from the beginning of class, one short question set per station.
- 2–3 minutes per station; move to the next station when the bell rings.
- Calculators and pens only. Write your name on the answer sheet: no name means no score.

## Files

| File | What it contains |
| --- | --- |
| `82.1-Moving-Exam-Reviewer.pdf` | Ch. 1 formula sheet for the 8 experiments; Ch. 2 answers to review problems 1–20 (the guidelines skip 5); Ch. 3–4 practice Station Rounds A and B (40 new stations). |
| `verify_all.py` | Recomputes every numerical answer in the PDF. |
| `build.ps1` | Rebuilds the PDF from `tex/` with `latexmk` (`-Verify` runs the checks first). |
| `tex/` | LaTeX source; reuses `../../src/shared/preamble.tex`. |

## Quick answers to the review problems

| # | Topic | Answer |
| --- | --- | --- |
| 1 | Thermal expansion | α = 1.23 × 10⁻⁵ /°C → steel (0.54 % error) |
| 2 | Expansion graph | ΔL ∝ ΔT (line through origin); slope 0.072 mm/°C → α = 2.4 × 10⁻⁵ /°C (aluminum) |
| 3 | Calorimetry | 35 °C; the 20 °C water gains heat, rising 15 °C as the other drops 15 °C |
| 4 | Calorimetry | Q_water = 1500 cal; c_metal = 0.214 cal/(g·°C) |
| 6 | Single charge | Concentric circles (spheres in 3D), perpendicular to field lines |
| 7 | V and E | V = 18 V; E = 36 N/C |
| 8 | Dipole | Lines start on +, end on −; negative V = below the zero reference near the − charge |
| 9 | Heating energy | 7200 J = 1720 cal |
| 10 | Heating ΔT | 3.44 °C; doubling the time doubles ΔT |
| 11 | Series | R_eq = 60 Ω; V₂₀ = 3.0 V |
| 12 | Parallel | R_eq = 5.45 Ω; I = 1.1 A |
| 13 | Series-parallel | R_eq = 40 Ω; I₂ = 0.10 A |
| 14 | Colour code | 4700 Ω ± 5 %; 4465–4935 Ω |
| 15 | Bands / continuity | red, red, brown, gold; no beep (open filament) |
| 16 | Current | 30 μA; ammeter in series so the same current passes through it |
| 17 | Ohm's law | 0.30 A; 0.10 A |
| 18 | Comparison | 6.9 %; R_A = 4 R_B |
| 19 | Bar magnet | Lines leave N, enter S; breaking gives two magnets |
| 20 | Electromagnet | More loops/voltage → stronger; flipping the battery reverses the field |

## Build

```powershell
powershell -ExecutionPolicy Bypass -File ".\moving-exam\build.ps1" -Verify
```
