# Physics 82 Final Exam Reviewer — Solutions & Pattern Practice Sets

This subfolder contains complete, verified solutions for **every item** in `Physics 82 Final Exam Reviewer.pdf` and both handwritten Kirchhoff sample sheets, paired with a full workbook of **similar-pattern practice sets** so you can drill every exam pattern without spoilers.

## Files in This Folder

| File | What it contains |
| --- | --- |
| `01-Reviewer-Solutions.pdf` | Full solutions to Reviewer Section 8 MCQs (1–20), Practice Problem A (Kirchhoff), Practice Problem B (Series–Parallel), and both handwritten Kirchhoff sample sheets (Diamond + 4-Branch Ladder). |
| `02-Pattern-Practice-Sets.pdf` | **Spoiler-free practice workbook** (Chapters 1–5) + **Quick Answer Key & Complete Solutions** (Appendix A): two 20-Q MCQ sets (40 Qs), 8 quantitative drills (W1–W8), 6 series–parallel drills (SP1–SP6), 9 Kirchhoff drills across all 4 circuit topologies (K1–K4), and a 50-point 60-minute timed mini-final exam. |
| `verify_all.py` | Python exact-arithmetic verification script (`fractions.Fraction` + `math`) checking all circuits, loop equations, and power balances across both documents. |
| `build.ps1` | Rebuilds both PDFs from `tex/` using `latexmk`. |
| `tex/` | LaTeX source files (shared preamble reused from `../../src/shared/preamble.tex`). |

---

## Quick Answer Key — `Physics 82 Final Exam Reviewer.pdf`

### Section 8 Multiple-Choice (1–20)

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **C** | **A** | **D** | **B** | **A** | **C** | **D** | **B** | **D** | **A** |

| 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A** | **B** | **D** | **B** | **D** | **B** | **A** | **C** | **D** | **C** |

### Practice Problem A (Kirchhoff — Page 5)
Using the exact arrows drawn on the reviewer ($I_2$ **up** into top-center junction, $I_1$ **left**, $I_3$ **right**):
- **$I_1 = -5\text{ A}$** ($5\text{ A}$ **rightward**, out of $B_1$'s $+$ terminal)
- **$I_2 = -4\text{ A}$** ($4\text{ A}$ **downward** through $R_2$)
- **$I_3 = +1\text{ A}$** ($1\text{ A}$ **rightward**, entering $B_2$'s $+$ terminal — $B_2$ is **charging**)
- Power check: $B_1$ supplies $140\text{ W}$; $B_2$ absorbs $7\text{ W}$; resistors dissipate $100 + 32 + 1 = 133\text{ W}$ ($140 - 7 = 133\text{ W}$).

### Practice Problem B (Series–Parallel & Power — Page 5)
- **(a)** $R_p = 3.00\ \Omega$, $R_{\text{ext}} = 9.00\ \Omega$, **$R_{\text{total}} = 10.0\ \Omega$**
- **(b)** **$I = 2.00\text{ A}$** (terminal voltage $\Delta V_{\text{term}} = 18.0\text{ V}$)
- **(c)** **$\Delta V_2 = \Delta V_3 = 6.00\text{ V}$**, **$I_2 = I_3 = 1.00\text{ A}$**
- **(d)** **$P_{\text{total}} = \varepsilon I = 40.0\text{ W}$** ($P_r = 4.00\text{ W}$, net external power $= 36.0\text{ W}$)

### Handwritten Sample Sheets
- **Sample #1 (Diamond across $12\text{ V}$):** $I_1 = \frac{2}{25}\text{ A} = 0.08\text{ A}$, $I_2 = \frac{1}{25}\text{ A} = 0.04\text{ A}$, $I = \frac{3}{25}\text{ A} = 0.12\text{ A}$; $V_1 = 4.8\text{ V}$, $V_2 = 7.2\text{ V}$; $P = 1.44\text{ W}$. *(All answers verified 100% correct.)*
- **Sample #2 (4-Branch Ladder, $\mathcal{E}_1 = 20\text{ V}$, $\mathcal{E}_2 = 16\text{ V}$):** $I_1 = 4\text{ A}$, $I_2 = 3\text{ A}$, $I_3 = 1\text{ A}$, $I_4 = 0.5\text{ A}$, $I_5 = I_6 = 1.5\text{ A}$; $P_1 = 80\text{ W}$, $P_2 = 8\text{ W}$ (rail voltage $= 12\text{ V}$, resistor dissipation $= 88\text{ W}$). *(All final answers verified 100% correct; note the sheet had a minor typo writing $I_4(8)$ twice on line 2 of loop `gcdhg` before writing $0 = 2 - I_4 - I_6$ cleanly on the next line.)*

---

## Suggested Study Roadmap

1. Read `01-Reviewer-Solutions.pdf` alongside `Physics 82 Final Exam Reviewer.pdf` and note the **Exam Traps** highlighted on MCQs 1, 2, 6, 8, 10, 14 and Kirchhoff Problem A's negative signs.
2. Drill conceptual twists with **Chapter 1** of `02-Pattern-Practice-Sets.pdf` (Set A first, then Set B).
3. Work **Chapters 2 & 3** (W1–W8 and SP1–SP6) on paper without peeking at Appendix A.
4. Master all four Kirchhoff topologies in **Chapter 4** (especially **K2.2**, **K2.3**, **K3.2**, and **K3.3**, which train negative currents and flipped battery polarities).
5. Take **Chapter 5** under a strict **60-minute timer**, then grade yourself with Appendix A.

## Rebuilding PDFs & Verifying Math

```powershell
python .\final-exam-reviewer\verify_all.py
powershell -ExecutionPolicy Bypass -File .\final-exam-reviewer\build.ps1 -Verify
```
