"""Recompute every numerical answer in the 82.1 Moving Exam Reviewer.

Run:  python verify_all.py      (exits non-zero if any answer is off)
Constants follow the 82.1 guidelines: k = 9.0e9 N m^2/C^2, J = 4.186 J/cal,
c_water = 1.00 cal/(g C).
"""
import math
import sys

K = 9.0e9
J = 4.186
C_W = 1.00
failures = 0


def check(label, actual, expected, rel=5e-3):
    global failures
    ok = math.isclose(actual, expected, rel_tol=rel, abs_tol=1e-12)
    print(("PASS" if ok else "FAIL"), f"{label}: computed {actual:.6g}, stated {expected:.6g}")
    if not ok:
        failures += 1


def par(*rs):
    return 1.0 / sum(1.0 / r for r in rs)


def pct_err(exp, acc):
    return abs(exp - acc) / acc * 100


def pct_diff(a, b):
    return abs(a - b) / ((a + b) / 2) * 100


# ---------------- Review problems (guidelines) ----------------
a1 = 0.37 / (400.0 * (100 - 25))
check("R1 alpha", a1, 1.23e-5)
check("R1 % error vs steel", pct_err(a1 * 1e6, 12.4), 0.54, rel=2e-2)
slope2 = (3.60 - 0.72) / (50 - 10)                      # mm per C
check("R2 slope (mm/C)", slope2, 0.072)
check("R2 alpha", slope2 * 1e-3 / 3.0, 2.4e-5)
check("R2 % error vs aluminum", pct_err(24.0, 23.4), 2.56, rel=1e-2)
check("R3 final T", (50 + 20) / 2, 35.0)
q4 = 150.0 * C_W * (30.0 - 20.0)
check("R4 heat gained by water (cal)", q4, 1500)
check("R4 heat in J", q4 * J, 6279)
check("R4 c_metal (cal/gC)", q4 / (100.0 * (100.0 - 30.0)), 0.214)
check("R7 V", K * 1.0e-9 / 0.50, 18.0)
check("R7 E", K * 1.0e-9 / 0.50**2, 36.0)
e9 = 12 * 2.0 * 300
check("R9 energy J", e9, 7200)
check("R9 energy cal", e9 / J, 1720)
check("R10 dT", 1720 / (500 * C_W), 3.44)
check("R10 dT doubled time", 2 * 1720 / (500 * C_W), 6.88)
check("R11 Req", 10 + 20 + 30, 60)
check("R11 V across 20", 9.0 / 60 * 20, 3.0)
r12 = par(10, 20, 30)
check("R12 Req", r12, 5.45)
check("R12 I total", 6.0 / r12, 1.10)
r13 = 20 + par(30, 60)
check("R13 Req", r13, 40)
check("R13 I2", (6.0 / r13) * par(30, 60) / 30, 0.10)
check("R14 R", 47e2, 4700)
check("R14 low", 4700 * 0.95, 4465)
check("R14 high", 4700 * 1.05, 4935)
check("R16 I", 1.5 / 50e3, 3.0e-5)
check("R17 I(10)", 3.0 / 10, 0.30)
check("R17 I(30)", 3.0 / 30, 0.10)
check("R18 % diff", pct_diff(0.15, 0.14), 6.90, rel=1e-2)
check("R18 R_A/R_B", (2 / 0.5), 4.0)

# ---------------- Station Round A ----------------
a = 0.60 / (500.0 * (90 - 20))
check("A1 alpha", a, 1.71e-5)
check("A1 % error vs copper", pct_err(a * 1e6, 17.6), 2.6, rel=2e-2)
check("A2 slope (mm/C)", (1.00 - 0.25) / (40 - 10), 0.025)
check("A2 alpha", 0.025e-3 / 2.0, 1.25e-5)
check("A2 % error vs steel", pct_err(12.5, 12.4), 0.81, rel=2e-2)
check("A3 beta", 2 * 23.4e-6, 4.68e-5)
check("A3 gamma", 3 * 23.4e-6, 7.02e-5)
check("A3 dA (m^2)", 2 * 23.4e-6 * 0.50 * 40, 9.36e-4)
check("A4 equal masses T", (80 + 30) / 2, 55)
check("A4 unequal masses T", (200 * 80 + 100 * 20) / 300, 60)
q = 250.0 * C_W * (28.0 - 22.0)
check("A5 Q water", q, 1500)
check("A5 c_metal", q / (200.0 * (95.0 - 28.0)), 0.112)
# A6: 50 g water at 80 C into 100 g water + 50 g Al cup (c = 0.215) at 20 C
t_cup = (50 * 80 + (100 + 50 * 0.215) * 20) / (50 + 100 + 50 * 0.215)
check("A6 T with cup", t_cup, 38.7)
check("A6 T without cup", (50 * 80 + 100 * 20) / 150, 40.0)
check("A7 V", K * 2.0e-9 / 0.30, 60.0)
check("A7 E", K * 2.0e-9 / 0.30**2, 200.0)
for v, r in [(90, 0.10), (45, 0.20), (30, 0.30)]:
    check(f"A8 radius for {v} V", K * 1.0e-9 / v, r)
e10 = 6.0 * 1.5 * 600
check("A10 energy J", e10, 5400)
check("A10 energy cal", e10 / J, 1290)
check("A11 dT", (e10 / J) / 300, 4.30)
check("A11 dT with doubled current", 4 * (e10 / J) / 300, 17.2)
check("A12 Req", 5 + 15 + 25, 45)
check("A12 I", 12 / 45, 0.267)
check("A12 V15", 12 / 45 * 15, 4.0)
check("A13 Req", par(12, 24), 8.0)
check("A13 I total", 12 / 8, 1.5)
check("A13 I12", 12 / 12, 1.0)
check("A13 I24", 12 / 24, 0.5)
check("A14 Req", 10 + par(40, 40), 30)
check("A14 I", 9 / 30, 0.30)
check("A14 I each 40", 0.30 / 2, 0.15)
check("A14 V_R1", 0.30 * 10, 3.0)
check("A15 R", 10e3, 10e3)
check("A16 low", 330 * 0.95, 313.5)
check("A16 high", 330 * 1.05, 346.5)
check("A17 R from slope", (4.0 - 1.0) / (0.20 - 0.05), 20.0)
check("A18 % diff", pct_diff(100, 96), 4.08, rel=1e-2)

# ---------------- Station Round B ----------------
check("B1 dL (mm)", 23.4e-6 * 1.50 * 60 * 1e3, 2.11)
check("B2 % error", pct_err(18.5, 17.6), 5.11, rel=1e-2)
check("B4 T", (300 * 90 + 100 * 10) / 400, 70)
check("B4 heat lost", 300 * (90 - 70), 6000)
check("B4 heat gained", 100 * (70 - 10), 6000)
check("B5 m", 200 * (30 - 20) / (60 - 30), 66.7)
t6 = (50 * 0.092 * 200 + 100 * 20) / (50 * 0.092 + 100)
check("B6 T", t6, 27.9)
check("B7 q (nC)", 45 * 0.20 / K * 1e9, 1.0)
check("B7 E", 45 / 0.20, 225)
check("B8 r", math.sqrt(K * 4.0e-9 / 100), 0.60)
check("B8 V", K * 4.0e-9 / 0.60, 60)
check("B9 V midpoint", 2 * K * 1.0e-9 / 0.20, 90)
e = 5.0 * 2.0 * 420
check("B10 E", e, 4200)
check("B10 Q cal", 250 * 4.0, 1000)
check("B10 J", e / 1000, 4.20)
check("B10 % error", pct_err(4.20, 4.186), 0.33, rel=2e-2)
p11 = 3.0**2 * 5.0
check("B11 P", p11, 45)
check("B11 t", 400 * 10 * J / p11, 372)
check("B12 R2", 9.0 / 0.30 - 10, 20)
check("B12 V2", 0.30 * 20, 6.0)
check("B13 Req two", par(30, 30), 15)
check("B13 I two", 6 / 15, 0.40)
check("B13 Req three", par(30, 30, 30), 10)
check("B13 I three", 6 / 10, 0.60)
r = 12 + par(20, 30)
check("B14 Req", r, 24)
check("B14 I", 12 / r, 0.50)
check("B14 Vpar", 0.50 * par(20, 30), 6.0)
check("B14 I2", 6.0 / 20, 0.30)
check("B14 I3", 6.0 / 30, 0.20)
check("B15 low", 5600 * 0.90, 5040)
check("B15 high", 5600 * 1.10, 6160)
check("B17 I (mA)", 9.0 / 18e3 * 1e3, 0.50)
for rr, v in [(20, 1.0), (40, 2.0), (60, 3.0)]:
    check(f"B18 V at {rr} ohm", 0.050 * rr, v)
check("B19 % diff", pct_diff(25.0, 24.0), 4.08, rel=1e-2)
check("B19 R_A/R_B", 0.5 / 2, 0.25)

print()
if failures:
    print(f"{failures} CHECK(S) FAILED")
    sys.exit(1)
print("ALL VERIFICATIONS PASSED!")
