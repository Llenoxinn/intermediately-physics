"""Exact numerical verification for all problems in 01-Reviewer-Solutions and 02-Pattern-Practice-Sets."""

from fractions import Fraction
import math


def assert_close(actual, expected, rel_tol=1e-3, label=""):
    assert math.isclose(actual, expected, rel_tol=rel_tol), (
        f"{label}: expected {expected}, got {actual}"
    )


def verify_series_parallel_single_group(name, emf, r, R_series, R_parallel_list, expected):
    """Verify a circuit with internal r, external series resistors, and one parallel bank."""
    emf = Fraction(emf)
    r = Fraction(r)
    R_series = [Fraction(x) for x in R_series]
    R_parallel_list = [Fraction(x) for x in R_parallel_list]

    inv_Rp = sum(Fraction(1, x) for x in R_parallel_list)
    Rp = Fraction(1, 1) / inv_Rp
    R_ext = sum(R_series) + Rp
    R_tot = r + R_ext
    I = emf / R_tot
    V_term = emf - I * r
    V_p = I * Rp
    I_branches = [V_p / x for x in R_parallel_list]

    P_emf = emf * I
    P_r = (I ** 2) * r
    P_series = [(I ** 2) * x for x in R_series]
    P_parallel = [(Ib ** 2) * x for Ib, x in zip(I_branches, R_parallel_list)]
    P_diss = P_r + sum(P_series) + sum(P_parallel)

    assert sum(I_branches) == I, f"{name}: branch currents do not sum to I"
    assert P_emf == P_diss, f"{name}: power balance failed ({P_emf} != {P_diss})"
    assert V_term == I * R_ext, f"{name}: terminal voltage mismatch"

    assert Rp == Fraction(expected["Rp"]), f"{name}: Rp mismatch {Rp}"
    assert R_ext == Fraction(expected["R_ext"]), f"{name}: R_ext mismatch {R_ext}"
    assert R_tot == Fraction(expected["R_tot"]), f"{name}: R_tot mismatch {R_tot}"
    assert I == Fraction(expected["I"]), f"{name}: I mismatch {I}"
    assert V_term == Fraction(expected["V_term"]), f"{name}: V_term mismatch {V_term}"
    assert V_p == Fraction(expected["V_p"]), f"{name}: V_p mismatch {V_p}"
    assert I_branches == [Fraction(x) for x in expected["I_branches"]], (
        f"{name}: I_branches mismatch {I_branches}"
    )
    assert P_emf == Fraction(expected["P_emf"]), f"{name}: P_emf mismatch {P_emf}"
    print(f"PASS {name}: R_tot={R_tot} Ohm, I={I} A, V_p={V_p} V, P={P_emf} W")


def verify_diamond(name, E, r, R1, R2, R3, R4, expected):
    """Verify diamond circuit across nodes a, d with optional internal resistance r."""
    E, r = Fraction(E), Fraction(r)
    R1, R2, R3, R4 = Fraction(R1), Fraction(R2), Fraction(R3), Fraction(R4)
    R_top = R1 + R2
    R_bot = R3 + R4
    R_par = (R_top * R_bot) / (R_top + R_bot)
    R_tot = r + R_par
    I = E / R_tot
    V_ad = E - I * r
    I1 = V_ad / R_top
    I2 = V_ad / R_bot

    # Loop checks:
    # Top loop: E - I*r - I1*R1 - I1*R2 = 0
    assert E - I * r - I1 * R1 - I1 * R2 == 0, f"{name}: top loop != 0"
    # Bottom loop: E - I*r - I2*R3 - I2*R4 = 0
    assert E - I * r - I2 * R3 - I2 * R4 == 0, f"{name}: bottom loop != 0"
    assert I1 + I2 == I, f"{name}: KCL failed"

    # Power check
    P_emf = E * I
    P_diss = (I ** 2) * r + (I1 ** 2) * (R1 + R2) + (I2 ** 2) * (R3 + R4)
    assert P_emf == P_diss, f"{name}: power balance failed"

    V1, V2, V3, V4 = I1 * R1, I1 * R2, I2 * R3, I2 * R4
    assert I1 == Fraction(expected["I1"]), f"{name}: I1 mismatch {I1}"
    assert I2 == Fraction(expected["I2"]), f"{name}: I2 mismatch {I2}"
    assert I == Fraction(expected["I"]), f"{name}: I mismatch {I}"
    assert V_ad == Fraction(expected["V_ad"]), f"{name}: V_ad mismatch {V_ad}"
    assert (V1, V2, V3, V4) == tuple(Fraction(x) for x in expected["Vs"]), (
        f"{name}: resistor voltages {(V1, V2, V3, V4)}"
    )
    assert P_emf == Fraction(expected["P_emf"]), f"{name}: P_emf mismatch {P_emf}"
    print(f"PASS {name}: I1={float(I1):.4g} A, I2={float(I2):.4g} A, I={float(I):.4g} A, P={float(P_emf):.4g} W")


def verify_3branch_standard(name, E1, R1, R2, E2, R3, pol1=1, pol2=1, expected=None):
    """
    Standard 3-branch circuit:
    - Left branch: E1 (pol1=+1 means + at top), R1; assumed I1 UP into top node
    - Middle branch: R2; assumed I2 DOWN from top node
    - Right branch: E2 (pol2=+1 means + at top), R3; assumed I3 UP into top node
    KCL: I1 + I3 = I2
    Left loop (up left, down middle): pol1*E1 - I1*R1 - I2*R2 = 0
    Right loop (up right, down middle): pol2*E2 - I3*R3 - I2*R2 = 0
    """
    E1, R1, R2, E2, R3 = map(Fraction, (E1, R1, R2, E2, R3))
    num = Fraction(pol1) * E1 / R1 + Fraction(pol2) * E2 / R3
    den = Fraction(1, 1) / R1 + Fraction(1, 1) / R2 + Fraction(1, 1) / R3
    V_top = num / den

    I1 = (Fraction(pol1) * E1 - V_top) / R1
    I2 = V_top / R2
    I3 = (Fraction(pol2) * E2 - V_top) / R3

    assert I1 + I3 == I2, f"{name}: KCL failed"
    assert Fraction(pol1) * E1 - I1 * R1 - I2 * R2 == 0, f"{name}: left loop failed"
    assert Fraction(pol2) * E2 - I3 * R3 - I2 * R2 == 0, f"{name}: right loop failed"
    # Outer loop check (up left, down right)
    assert Fraction(pol1) * E1 - I1 * R1 + I3 * R3 - Fraction(pol2) * E2 == 0, (
        f"{name}: outer loop failed"
    )

    # Net power delivered by batteries = sum(pol * E * I_up)
    P_b1 = Fraction(pol1) * E1 * I1
    P_b2 = Fraction(pol2) * E2 * I3
    P_res = (I1 ** 2) * R1 + (I2 ** 2) * R2 + (I3 ** 2) * R3
    assert P_b1 + P_b2 == P_res, f"{name}: power balance failed"

    if expected:
        assert (I1, I2, I3) == tuple(Fraction(x) for x in expected["I"]), (
            f"{name}: currents {(I1, I2, I3)}"
        )
        assert V_top == Fraction(expected["V_top"]), f"{name}: V_top {V_top}"
    print(f"PASS {name}: I1={I1} A, I2={I2} A, I3={I3} A, V_top={V_top} V, P_res={P_res} W")


def verify_3branch_probA_arrows(name, B1, R1, R2, B2, R3, expected):
    """
    Practice Problem A arrow convention (page 5 of reviewer PDF):
    - I2 points UP through R2 into top-center junction
    - I1 points LEFT from top-center junction through R1 and down through B1 (+ top)
    - I3 points RIGHT from top-center junction through R3 and down through B2 (+ top)
    KCL: I2 = I1 + I3
    Left loop (CCW: up middle, left top, down B1): -I2*R2 - I1*R1 - B1 = 0
    Right loop (CW: up middle, right top, down B2): -I2*R2 - I3*R3 - B2 = 0
    """
    B1, R1, R2, B2, R3 = map(Fraction, (B1, R1, R2, B2, R3))
    # Express V_top (with bottom = 0):
    # I2 = -V_top / R2; I1 = (V_top - B1)/R1; I3 = (V_top - B2)/R3
    # Wait: if I1 goes LEFT then DOWN B1 (+ to -), V_top - I1*R1 - B1 = 0 -> I1 = (V_top - B1)/R1.
    # Let's solve from nodal and check the exact loop equations directly:
    V_top = (B1 / R1 + B2 / R3) / (Fraction(1, 1) / R1 + Fraction(1, 1) / R2 + Fraction(1, 1) / R3)
    I2 = -V_top / R2
    I1 = (V_top - B1) / R1
    I3 = (V_top - B2) / R3

    assert I2 == I1 + I3, f"{name}: KCL I2 = I1 + I3 failed"
    assert -I2 * R2 - I1 * R1 - B1 == 0, f"{name}: left loop failed"
    assert -I2 * R2 - I3 * R3 - B2 == 0, f"{name}: right loop failed"
    # Outer loop: CCW starting at bottom-left going up B1 (+B1), right R1 (+I1*R1 against I1),
    # right R3 (-I3*R3 with I3), down B2 (-B2):
    assert B1 + I1 * R1 - I3 * R3 - B2 == 0, f"{name}: outer loop failed"

    # Physical power:
    # Current leaving + terminal of B1 is -I1; current leaving + terminal of B2 is -I3
    P_b1 = B1 * (-I1)
    P_b2 = B2 * (-I3)
    P_res = (I1 ** 2) * R1 + (I2 ** 2) * R2 + (I3 ** 2) * R3
    assert P_b1 + P_b2 == P_res, f"{name}: power balance failed"

    assert (I1, I2, I3) == tuple(Fraction(x) for x in expected["I"]), (
        f"{name}: currents {(I1, I2, I3)}"
    )
    assert V_top == Fraction(expected["V_top"]), f"{name}: V_top {V_top}"
    assert P_b1 == Fraction(expected["P_b1"]) and P_b2 == Fraction(expected["P_b2"]), (
        f"{name}: powers {(P_b1, P_b2)}"
    )
    print(f"PASS {name}: I1={I1} A, I2={I2} A, I3={I3} A, V_top={V_top} V, P_b1={P_b1} W, P_b2={P_b2} W, P_res={P_res} W")


def verify_4branch_ladder(name, E1, R1, R2, E2, R3, R4, pol2=1, expected=None):
    """
    Handwritten Sample #2 (Image #1) topology:
    Top rail: a - b - c - d; Bottom rail: e - f - g - h
    Branch 1 (a-e): E1 (+ up), R1, I1 UP
    Branch 2 (b-f): R2, I2 DOWN
    Top span (b-c): I3 RIGHT
    Branch 3 (c-g): E2 (pol2=+1 means + up), R3, I4 UP
    Top span (c-d): I5 RIGHT
    Branch 4 (d-h): R4, I6 DOWN
    """
    E1, R1, R2, E2, R3, R4 = map(Fraction, (E1, R1, R2, E2, R3, R4))
    num = E1 / R1 + Fraction(pol2) * E2 / R3
    den = Fraction(1, 1) / R1 + Fraction(1, 1) / R2 + Fraction(1, 1) / R3 + Fraction(1, 1) / R4
    V_top = num / den

    I1 = (E1 - V_top) / R1
    I2 = V_top / R2
    I3 = I1 - I2
    I4 = (Fraction(pol2) * E2 - V_top) / R3
    I5 = I3 + I4
    I6 = V_top / R4

    # Exact junction & loop checks matching handwritten Image #1
    assert I1 == I3 + I2, f"{name}: junction b failed"
    assert I3 + I4 == I5, f"{name}: junction c failed"
    assert I5 == I6, f"{name}: junction d failed"
    assert I1 - I2 + I4 - I6 == 0, f"{name}: Eq (1) failed"
    assert E1 - I1 * R1 - I2 * R2 == 0, f"{name}: loop eabfe failed"
    assert Fraction(pol2) * E2 - I4 * R3 - I2 * R2 == 0, f"{name}: loop fgcbf failed"
    assert Fraction(pol2) * E2 - I4 * R3 - I6 * R4 == 0, f"{name}: loop gcdhg failed"

    P1 = E1 * I1
    P2 = Fraction(pol2) * E2 * I4
    P_res = (I1 ** 2) * R1 + (I2 ** 2) * R2 + (I4 ** 2) * R3 + (I6 ** 2) * R4
    assert P1 + P2 == P_res, f"{name}: power balance failed"

    if expected:
        assert (I1, I2, I3, I4, I5, I6) == tuple(Fraction(x) for x in expected["I"]), (
            f"{name}: currents {(I1, I2, I3, I4, I5, I6)}"
        )
        assert V_top == Fraction(expected["V_top"]), f"{name}: V_top {V_top}"
    print(
        f"PASS {name}: I1={I1}, I2={I2}, I3={I3}, I4={I4}, I5=I6={I6} A; "
        f"V={V_top} V; P1={P1} W, P2={P2} W, P_res={P_res} W"
    )


def verify_quant_drills():
    ke = 8.99e9
    eps0 = 8.85e-12
    e = 1.60e-19
    me = 9.11e-31

    # W1: electron across 450 V, d = 1.50 cm
    E_w1 = 450.0 / 0.0150
    K_J_w1 = e * 450.0
    v_w1 = math.sqrt(2 * K_J_w1 / me)
    assert_close(E_w1, 3.00e4, 1e-6, "W1 E")
    assert_close(K_J_w1, 7.20e-17, 1e-6, "W1 K")
    assert_close(v_w1, 1.257e7, 1e-3, "W1 v")
    print(f"PASS W1: E={E_w1:.3e} V/m, K={K_J_w1:.3e} J, v={v_w1:.3e} m/s")

    # W2: +4 uC at 0, -2 uC at 0.60 m; midpoint at 0.30 m; bring +3 uC
    U_w2 = ke * (4e-6) * (-2e-6) / 0.60
    V_w2 = ke * (4e-6 / 0.30 + (-2e-6) / 0.30)
    W_w2 = 3e-6 * V_w2
    assert_close(U_w2, -0.120, 2e-3, "W2 U")
    assert_close(V_w2, 5.993e4, 1e-3, "W2 V_mid")
    assert_close(W_w2, 0.180, 2e-3, "W2 W")
    print(f"PASS W2: U={U_w2:.4f} J, V_mid={V_w2:.4e} V, W={W_w2:.4f} J")

    # W3: parallel-plate C0, Q0, U0; kappa=4 connected
    C0_w3 = eps0 * 0.20 / 1.77e-3
    Q0_w3 = C0_w3 * 120.0
    U0_w3 = 0.5 * C0_w3 * 120.0 ** 2
    assert_close(C0_w3, 1.00e-9, 1e-6, "W3 C0")
    assert_close(Q0_w3, 1.20e-7, 1e-6, "W3 Q0")
    assert_close(U0_w3, 7.20e-6, 1e-6, "W3 U0")
    assert_close(4.0 * C0_w3, 4.00e-9, 1e-6, "W3 C")
    assert_close(4.0 * Q0_w3, 4.80e-7, 1e-6, "W3 Q")
    assert_close(4.0 * U0_w3, 2.88e-5, 1e-6, "W3 U")
    print("PASS W3: C0=1.00 nF, C=4.00 nF, Q=0.480 uC, U=28.8 uJ")

    # W4: (6 series 12) parallel 8; single 12 uF @ 100 V disconnected + kappa=2.5
    Ceq_w4 = (6.0 * 12.0) / (6.0 + 12.0) + 8.0
    Q0_w4 = 12e-6 * 100.0
    U0_w4 = 0.5 * 12e-6 * 100.0 ** 2
    C_w4 = 2.5 * 12e-6
    V_w4 = Q0_w4 / C_w4
    U_w4 = 0.5 * Q0_w4 * V_w4
    U_conn_w4 = 0.5 * C_w4 * 100.0 ** 2
    assert_close(Ceq_w4, 12.0, 1e-6, "W4 Ceq")
    assert_close(Q0_w4, 1.20e-3, 1e-6, "W4 Q0")
    assert_close(U0_w4, 0.0600, 1e-6, "W4 U0")
    assert_close(V_w4, 40.0, 1e-6, "W4 V")
    assert_close(U_w4, 0.0240, 1e-6, "W4 U")
    assert_close(U_conn_w4, 0.150, 1e-6, "W4 U_conn")
    print("PASS W4: Ceq=12.0 uF, V=40.0 V, U_disc=0.0240 J, U_conn=0.150 J")

    # W5: Copper wire L=25.0 m, d=1.00 mm, rho=1.72e-8, alpha=3.90e-3
    A_w5 = math.pi * (0.5e-3) ** 2
    R0_w5 = 1.72e-8 * 25.0 / A_w5
    R_120_w5 = R0_w5 * (1 + 3.90e-3 * (120.0 - 20.0))
    R_scaled_w5 = R0_w5 * 2.0 / 4.0
    assert_close(R0_w5, 0.5475, 1e-3, "W5 R0")
    assert_close(R_120_w5, 0.7610, 1e-3, "W5 R_120")
    assert_close(R_scaled_w5, 0.2737, 1e-3, "W5 R_scaled")
    print(f"PASS W5: R0={R0_w5:.3f} Ohm, R(120C)={R_120_w5:.3f} Ohm, R(2L,2d)={R_scaled_w5:.3f} Ohm")

    # W6: 1500 W kettle at 220 V
    I_w6 = 1500.0 / 220.0
    R_w6 = 220.0 ** 2 / 1500.0
    Q_w6 = I_w6 * 240.0
    E_kWh_w6 = 1.5 * 1.5 * 30.0
    E_J_w6 = E_kWh_w6 * 3.60e6
    cost_w6 = E_kWh_w6 * 12.0
    assert_close(I_w6, 6.818, 1e-3, "W6 I")
    assert_close(R_w6, 32.27, 1e-3, "W6 R")
    assert_close(Q_w6, 1636.4, 1e-3, "W6 Q")
    assert_close(E_kWh_w6, 67.5, 1e-6, "W6 kWh")
    assert_close(E_J_w6, 2.43e8, 1e-6, "W6 J")
    assert_close(cost_w6, 810.0, 1e-6, "W6 cost")
    print("PASS W6: I=6.82 A, R=32.3 Ohm, Q=1636 C, E=67.5 kWh (243 MJ), cost=PHP 810.00")

    # W7: emf=15.0 V, r=0.50 Ohm, R=4.50 Ohm
    I_w7 = 15.0 / 5.0
    V_w7 = 15.0 - I_w7 * 0.50
    assert_close(I_w7, 3.00, 1e-6, "W7 I")
    assert_close(V_w7, 13.5, 1e-6, "W7 V")
    assert_close(15.0 * I_w7, 45.0, 1e-6, "W7 P_emf")
    assert_close(I_w7 ** 2 * 0.50, 4.50, 1e-6, "W7 P_r")
    assert_close(V_w7 * I_w7, 40.5, 1e-6, "W7 P_R")
    I2_w7 = 15.0 / 3.0
    V2_w7 = 15.0 - I2_w7 * 0.50
    assert_close(I2_w7, 5.00, 1e-6, "W7 I2")
    assert_close(V2_w7, 12.5, 1e-6, "W7 V2")
    print("PASS W7: I=3.00 A, V=13.5 V, P=(45.0, 4.50, 40.5) W; at R=2.5 Ohm: I=5.00 A, V=12.5 V")

    # W8: defibrillator C=20.0 uF, V=4.00 kV, d=20.0 cm, dt=4.00 ms
    Q_w8 = 20e-6 * 4000.0
    U_w8 = 0.5 * 20e-6 * 4000.0 ** 2
    E_w8 = 4000.0 / 0.20
    I_w8 = Q_w8 / 4.00e-3
    P_w8 = U_w8 / 4.00e-3
    assert_close(Q_w8, 0.0800, 1e-6, "W8 Q")
    assert_close(U_w8, 160.0, 1e-6, "W8 U")
    assert_close(E_w8, 2.00e4, 1e-6, "W8 E")
    assert_close(I_w8, 20.0, 1e-6, "W8 I_avg")
    assert_close(P_w8, 40.0e3, 1e-6, "W8 P_avg")
    print("PASS W8: Q=0.0800 C, U=160 J, E=2.00e4 V/m, I=20.0 A, P=40.0 kW")


def verify_special_sp():
    # SP4: E=27 V, r=1 Ohm; Pair A (6 || 3) -> 2 Ohm; R3=1 Ohm; Pair B (6 || 12) -> 4 Ohm; R6=1 Ohm
    E, r = Fraction(27), Fraction(1)
    Ra = Fraction(6 * 3, 6 + 3)
    Rb = Fraction(6 * 12, 6 + 12)
    R_ext = Ra + 1 + Rb + 1
    R_tot = r + R_ext
    I = E / R_tot
    Va = I * Ra
    Vb = I * Rb
    I1, I2 = Va / 6, Va / 3
    I4, I5 = Vb / 6, Vb / 12
    P_emf = E * I
    P_diss = I ** 2 * r + Va ** 2 / 6 + Va ** 2 / 3 + I ** 2 * 1 + Vb ** 2 / 6 + Vb ** 2 / 12 + I ** 2 * 1
    assert (Ra, Rb, R_ext, R_tot, I) == (2, 4, 8, 9, 3)
    assert (Va, I1, I2, Vb, I4, I5) == (6, 1, 2, 12, 2, 1)
    assert P_emf == P_diss == 81
    print("PASS SP4: R_tot=9 Ohm, I=3 A, Va=6 V (1A,2A), Vb=12 V (2A,1A), P=81 W")

    # SP5: E=24 V, r=0.5 Ohm; R1=2.5 Ohm; R2=12 Ohm || (R3=4 Ohm + R4=2 Ohm); R5=1 Ohm
    E, r = Fraction(24), Fraction(1, 2)
    R34 = Fraction(4 + 2)
    Rp = Fraction(12 * R34, 12 + R34)
    R_ext = Fraction(5, 2) + Rp + 1
    R_tot = r + R_ext
    I = E / R_tot
    Vp = I * Rp
    I2, I34 = Vp / 12, Vp / R34
    V3, V4 = I34 * 4, I34 * 2
    P_emf = E * I
    P_diss = I ** 2 * r + I ** 2 * Fraction(5, 2) + I2 ** 2 * 12 + I34 ** 2 * 4 + I34 ** 2 * 2 + I ** 2 * 1
    assert (Rp, R_ext, R_tot, I, Vp, I2, I34, V3, V4) == (4, Fraction(15, 2), 8, 3, 12, 1, 2, 8, 4)
    assert P_emf == P_diss == 72
    print("PASS SP5: R_tot=8 Ohm, I=3 A, Vp=12 V (I2=1 A, I34=2 A, V3=8 V, V4=4 V), P=72 W")

    # SP6: Reverse-engineering unknown Rx
    # E=24 V, r=1 Ohm, R1=3 Ohm, R2=12 Ohm || Rx, I=3 A
    R_tot = Fraction(24, 3)
    Rp = R_tot - 1 - 3
    # 1/Rp = 1/12 + 1/Rx -> 1/Rx = 1/4 - 1/12 = 1/6 -> Rx = 6
    Rx = Fraction(1, 1) / (Fraction(1, 1) / Rp - Fraction(1, 12))
    Vp = 3 * Rp
    I2, Ix = Vp / 12, Vp / Rx
    V_term = 24 - 3 * 1
    Px = Ix ** 2 * Rx
    assert (R_tot, Rp, Rx, Vp, I2, Ix, V_term, Px) == (8, 4, 6, 12, 1, 2, 21, 24)
    print("PASS SP6: R_tot=8 Ohm, Rp=4 Ohm, Rx=6 Ohm, Vp=12 V (I2=1 A, Ix=2 A), V_term=21 V, Px=24 W")


def main():
    print("=== 1. REVIEWER & HANDWRITTEN SAMPLES ===")
    verify_3branch_probA_arrows(
        "Reviewer Problem A", 28, 4, 2, 7, 1,
        expected={"I": (-5, -4, 1), "V_top": 8, "P_b1": 140, "P_b2": -7}
    )
    verify_series_parallel_single_group(
        "Reviewer Problem B", 20, 1, [4, 2], [6, 6],
        expected={"Rp": 3, "R_ext": 9, "R_tot": 10, "I": 2, "V_term": 18, "V_p": 6, "I_branches": [1, 1], "P_emf": 40}
    )
    verify_diamond(
        "Handwritten Sample #1 (Diamond)", 12, 0, 60, 90, 120, 180,
        expected={"I1": Fraction(2, 25), "I2": Fraction(1, 25), "I": Fraction(3, 25), "V_ad": 12,
                  "Vs": (Fraction(24, 5), Fraction(36, 5), Fraction(24, 5), Fraction(36, 5)), "P_emf": Fraction(36, 25)}
    )
    verify_4branch_ladder(
        "Handwritten Sample #2 (4-Branch Ladder)", 20, 2, 4, 16, 8, 8, pol2=1,
        expected={"I": (4, 3, 1, Fraction(1, 2), Fraction(3, 2), Fraction(3, 2)), "V_top": 12}
    )

    print("\n=== 2. QUANTITATIVE WORKED-EXAMPLE CLONES (W1-W8) ===")
    verify_quant_drills()

    print("\n=== 3. SERIES-PARALLEL DRILLS (SP1-SP6) ===")
    verify_series_parallel_single_group(
        "SP1", 18, 1, [3, 1], [8, 8],
        expected={"Rp": 4, "R_ext": 8, "R_tot": 9, "I": 2, "V_term": 16, "V_p": 8, "I_branches": [1, 1], "P_emf": 36}
    )
    verify_series_parallel_single_group(
        "SP2", 30, 1, [2, 3], [12, 6],
        expected={"Rp": 4, "R_ext": 9, "R_tot": 10, "I": 3, "V_term": 27, "V_p": 12, "I_branches": [1, 2], "P_emf": 90}
    )
    verify_series_parallel_single_group(
        "SP3", 24, Fraction(1, 2), [Fraction(7, 2), 2], [6, 4, 12],
        expected={"Rp": 2, "R_ext": Fraction(15, 2), "R_tot": 8, "I": 3, "V_term": Fraction(45, 2),
                  "V_p": 6, "I_branches": [1, Fraction(3, 2), Fraction(1, 2)], "P_emf": 72}
    )
    verify_special_sp()

    print("\n=== 4. KIRCHHOFF PATTERN DRILLS (K1-K4) ===")
    verify_diamond(
        "K1.1", 24, 0, 40, 80, 60, 180,
        expected={"I1": Fraction(1, 5), "I2": Fraction(1, 10), "I": Fraction(3, 10), "V_ad": 24,
                  "Vs": (8, 16, 6, 18), "P_emf": Fraction(36, 5)}
    )
    verify_diamond(
        "K1.2", 18, 4, 20, 40, 10, 20,
        expected={"I1": Fraction(1, 4), "I2": Fraction(1, 2), "I": Fraction(3, 4), "V_ad": 15,
                  "Vs": (5, 10, 5, 10), "P_emf": Fraction(27, 2)}
    )
    verify_3branch_standard(
        "K2.1", 18, 3, 4, 14, 2, pol1=1, pol2=1,
        expected={"I": (2, 3, 1), "V_top": 12}
    )
    verify_3branch_probA_arrows(
        "K2.2", 30, 3, 3, 8, 2,
        expected={"I": (-6, -4, 2), "V_top": 12, "P_b1": 180, "P_b2": -16}
    )
    verify_3branch_standard(
        "K2.3", 20, 2, 4, 10, 2, pol1=1, pol2=-1,
        expected={"I": (8, 1, -7), "V_top": 4}
    )
    verify_4branch_ladder(
        "K3.1", 18, 2, 6, 16, 4, 6, pol2=1,
        expected={"I": (3, 2, 1, 1, 2, 2), "V_top": 12}
    )
    verify_4branch_ladder(
        "K3.2", 22, 2, 4, 8, 4, 12, pol2=1,
        expected={"I": (5, 3, 2, -1, 1, 1), "V_top": 12}
    )
    verify_4branch_ladder(
        "K3.3", 24, 2, 3, 12, 3, 6, pol2=-1,
        expected={"I": (9, 2, 7, -6, 1, 1), "V_top": 6}
    )
    verify_3branch_standard(
        "K4.1", 24, 4, 3, 17, 5, pol1=1, pol2=1,
        expected={"I": (3, 4, 1), "V_top": 12}
    )

    print("\n=== 5. TIMED MINI-MOCK EXAM ===")
    verify_series_parallel_single_group(
        "Mock Problem 1", 36, 1, [5, 2], [12, 6],
        expected={"Rp": 4, "R_ext": 11, "R_tot": 12, "I": 3, "V_term": 33, "V_p": 12, "I_branches": [1, 2], "P_emf": 108}
    )
    verify_3branch_probA_arrows(
        "Mock Problem 2", 20, 2, 5, 4, 2,
        expected={"I": (-5, -2, 3), "V_top": 10, "P_b1": 100, "P_b2": -12}
    )
    verify_4branch_ladder(
        "Mock Problem 3", 24, 3, 4, 18, 6, 6, pol2=1,
        expected={"I": (4, 3, 1, 1, 2, 2), "V_top": 12}
    )

    # Extra quick sanity checks for Mock MCQs (any numerical questions):
    # Say Mock MCQ #3: 3 uC at (0,0) and -6 uC at x=0.90 m; potential 0.30 m from +3 uC (0.60 m from -6 uC) = k*(3/0.3 - 6/0.6)*1e-6 = 0 V!
    assert_close(3e-6 / 0.30 - 6e-6 / 0.60, 0.0, 1e-12, "Mock MCQ zero-V point")
    # Say Mock MCQ #4: 4 uF capacitor @ 50 V -> U = 0.5*4e-6*2500 = 5.0e-3 J = 5.0 mJ
    assert_close(0.5 * 4e-6 * 50 ** 2, 5.0e-3, 1e-12, "Mock MCQ cap energy")
    # Say Mock MCQ #6: 1200 W appliance on 120 V -> I = 10 A, R = 12 Ohm
    assert_close(1200 / 120, 10.0, 1e-12, "Mock MCQ current")
    # Say Mock MCQ #7: 24 V battery with r=2.0 Ohm connected to R=10.0 Ohm -> V_term = 24 - 2*2 = 20 V
    assert_close(24.0 - (24.0 / 12.0) * 2.0, 20.0, 1e-12, "Mock MCQ terminal V")

    verify_sp_extra()

    print("\nALL VERIFICATIONS PASSED!")


def par(*rs):
    return 1 / sum(1 / r for r in rs)


def verify_sp_extra():
    """SP7-SP12: the extra series-parallel drills."""
    print("\n=== 3b. EXTRA SERIES-PARALLEL DRILLS (SP7-SP12) ===")
    # SP7: two 6-ohm bulbs on an ideal 12 V battery, series vs parallel
    I_s = 12 / (6 + 6)
    assert_close(I_s, 1.0, label="SP7 series I")
    assert_close(I_s**2 * 6, 6.0, label="SP7 series P per bulb")
    assert_close(12 / par(6, 6), 4.0, label="SP7 parallel total I")
    assert_close(12**2 / 6, 24.0, label="SP7 parallel P per bulb")
    print("PASS SP7: series 1 A, 6 W/bulb; parallel 4 A total, 24 W/bulb (4x)")
    # SP8: 9 V divider 2k + 1k, then 1k load across the 1k
    assert_close(9 / 3000, 3.0e-3, label="SP8 I")
    assert_close(9 / 3000 * 1000, 3.0, label="SP8 V2")
    I8 = 9 / (2000 + par(1000, 1000))
    assert_close(I8, 3.6e-3, label="SP8 I loaded")
    assert_close(I8 * par(1000, 1000), 1.8, label="SP8 V2 loaded")
    print("PASS SP8: V2 = 3.0 V unloaded, 1.8 V loaded, I = 3.6 mA")
    # SP9: 12 V, r=1, R1=3, R2=12, then R3=12 added in parallel with R2
    assert_close(12 / 16, 0.75, label="SP9 I before")
    assert_close(12 - 0.75 * 1, 11.25, label="SP9 Vab before")
    assert_close(0.75 * 12, 9.0, label="SP9 V2 before")
    I9 = 12 / (1 + 3 + par(12, 12))
    assert_close(I9, 1.2, label="SP9 I after")
    assert_close(12 - I9 * 1, 10.8, label="SP9 Vab after")
    assert_close(I9 * 6, 7.2, label="SP9 V23 after")
    assert_close(7.2 / 12, 0.6, label="SP9 I2 after")
    print("PASS SP9: I 0.75 -> 1.2 A, Vab 11.25 -> 10.8 V, V2 9.0 -> 7.2 V")
    # SP10: ideal 12 V, R1=2 + [R2=6 || (R3=1 + (R4=4 || R5=4))]
    R45 = par(4, 4)
    R345 = 1 + R45
    R2345 = par(6, R345)
    RT10 = 2 + R2345
    assert_close(RT10, 4.0, label="SP10 RT")
    I10 = 12 / RT10
    assert_close(I10, 3.0, label="SP10 I")
    Vb = I10 * R2345
    assert_close(Vb, 6.0, label="SP10 V block")
    assert_close(Vb / 6, 1.0, label="SP10 I2")
    assert_close(Vb / R345, 2.0, label="SP10 I345")
    assert_close(2.0 * R45, 4.0, label="SP10 V45")
    assert_close(2**2 * 0 + 3**2 * 2 + 1**2 * 6 + 2**2 * 1 + 1**2 * 4 * 2, 36.0, label="SP10 power")
    print("PASS SP10: RT = 4 Ohm, I = 3 A, I2 = 1 A, I345 = 2 A, I4 = I5 = 1 A, P = 36 W")
    # SP11: voltmeter reads 8.0 V across R1 = 4.0; r = 0.5, R2 = R3 = 4.0 in parallel
    I11 = 8.0 / 4.0
    E11 = I11 * (0.5 + 4.0 + par(4.0, 4.0))
    assert_close(E11, 13.0, label="SP11 emf")
    assert_close(E11 - I11 * 0.5, 12.0, label="SP11 Vab")
    assert_close(E11 * I11, 26.0, label="SP11 P")
    print("PASS SP11: I = 2.0 A, emf = 13.0 V, Vab = 12.0 V, P = 26 W")
    # SP12: 12 V, r=1, R1=2, R2=3; switch shorts R2
    assert_close(12 / 6, 2.0, label="SP12 I open")
    assert_close(2.0 * 3, 6.0, label="SP12 V2 open")
    assert_close(2.0**2 * 2, 8.0, label="SP12 P1 open")
    assert_close(12 / 3, 4.0, label="SP12 I closed")
    assert_close(4.0**2 * 2, 32.0, label="SP12 P1 closed")
    assert_close(12 - 4.0 * 1, 8.0, label="SP12 Vab closed")
    print("PASS SP12: open I = 2 A (V2 = 6 V); closed I = 4 A, V2 = 0, P1 8 -> 32 W")


if __name__ == "__main__":
    main()
