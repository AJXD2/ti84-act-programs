# TI-84 Plus — ACT Math Programs

> Programs written in TI-BASIC (official TI-84 Plus/Silver Edition language).
> All syntax verified against TI's official programming guide.

---

## How to Enter a Program

1. Press **`[PRGM]`** → scroll right to **`NEW`** → press **`[ENTER]`**
2. Type the program name (up to 8 chars, first char must be a letter)
3. Press **`[ENTER]`** — you're now in the editor
4. Enter commands line by line. Each line starts with a colon `:` automatically.
5. Press **`[2nd]`** + **`[QUIT]`** to exit the editor when done

### Key Locations

| Symbol | Key |
|--------|-----|
| `→` (store) | `[STO►]` key (left of arrow keys) |
| `√(` | `[2nd]` + `[x²]` |
| `π` | `[2nd]` + `[^]` |
| `^` | The caret key above `[÷]` |
| `If`, `Then`, `Else`, `End`, `Menu(`, `Lbl`, `Goto`, `Pause`, `Stop` | `[PRGM]` → **CTL** menu |
| `Input`, `Disp`, `ClrHome` | `[PRGM]` → **I/O** menu |
| `cos(`, `sin(`, `tan(` | `[COS]`, `[SIN]`, `[TAN]` keys |

> **IMPORTANT:** Set your calculator to **Degree mode** before the test.
> Press `[MODE]` → highlight **Degree** → `[ENTER]`

---

## Program 1: QUADFORM — Quadratic Formula

**Solves:** `AX² + BX + C = 0`
Handles two real roots, one double root, and complex roots.

**Name:** `QUADFORM`

```
:ClrHome
:Disp "AX^2+BX+C=0"
:Input "A=",A
:Input "B=",B
:Input "C=",C
:B^2-4*A*C→D
:If D>0
:Then
:Disp "2 REAL ROOTS"
:Disp "X1=",(-B+√(D))/(2*A)
:Disp "X2=",(-B-√(D))/(2*A)
:End
:If D=0
:Then
:Disp "1 ROOT (DOUBLE)"
:Disp "X=",-B/(2*A)
:End
:If D<0
:Then
:Disp "COMPLEX ROOTS"
:Disp "REAL PART:",-B/(2*A)
:Disp "IMAG PART:",√(-D)/(2*A)
:End
:Pause
```

**Example:** `2X² - 4X - 6 = 0` → Enter A=2, B=-4, C=-6 → X1=3, X2=-1

---

## Program 2: DISTMID — Distance & Midpoint

**Solves:** Distance between two points and their midpoint.

**Name:** `DISTMID`

```
:ClrHome
:Disp "DISTANCE/MIDPT"
:Input "X1=",A
:Input "Y1=",B
:Input "X2=",C
:Input "Y2=",D
:√((C-A)^2+(D-B)^2)→E
:Disp "DISTANCE:",E
:Disp "MID X:",(A+C)/2
:Disp "MID Y:",(B+D)/2
:Pause
```

**Example:** Points (1,2) and (4,6) → Distance=5, Midpoint=(2.5, 4)

---

## Program 3: LINEQ — Line Equation from Two Points

**Solves:** Slope, Y-intercept, and equation `Y = MX + B` from two points.
Also catches vertical lines.

**Name:** `LINEQ`

```
:ClrHome
:Disp "Y=MX+B SOLVER"
:Input "X1=",A
:Input "Y1=",B
:Input "X2=",C
:Input "Y2=",D
:If C=A
:Then
:Disp "VERTICAL LINE"
:Disp "X=",A
:Else
:(D-B)/(C-A)→M
:B-M*A→K
:Disp "SLOPE M=",M
:Disp "Y-INT B=",K
:End
:Pause
```

**Example:** Points (2,3) and (6,7) → Slope=1, Y-Int=1 → Y = X + 1

---

## Program 4: CIRCFORM — Circle Formulas

**Solves:** Area, circumference, arc length, and sector area.

**Name:** `CIRCFORM`

```
:ClrHome
:Menu("CIRCLE SOLVER","AREA+CIRC",1,"ARC LENGTH",2,"SECTOR AREA",3)
:Lbl 1
:ClrHome
:Input "RADIUS=",R
:Disp "AREA:",π*R^2
:Disp "CIRCUMF:",2*π*R
:Pause
:Stop
:Lbl 2
:ClrHome
:Disp "USE DEGREES"
:Input "RADIUS=",R
:Input "CENTRAL ANG=",T
:Disp "ARC LEN:",2*π*R*(T/360)
:Pause
:Stop
:Lbl 3
:ClrHome
:Input "RADIUS=",R
:Input "CENTRAL ANG=",T
:Disp "SECTOR AREA:",π*R^2*(T/360)
:Pause
```

**Notes:**
- Arc Length formula: `(θ/360) × 2πr`
- Sector Area formula: `(θ/360) × πr²`

---

## Program 5: TRIANGLE — Triangle Solver

**Solves:** Area (base×height or Heron's), Law of Cosines, Law of Sines.

**Name:** `TRIANGLE`

```
:ClrHome
:Menu("TRIANGLE","SAS AREA",1,"HERON SSS",2,"LAW COS",3,"LAW SIN",4)
:Lbl 1
:ClrHome
:Disp "AREA=.5*B*H"
:Input "BASE=",B
:Input "HEIGHT=",H
:Disp "AREA:",.5*B*H
:Pause
:Stop
:Lbl 2
:ClrHome
:Disp "HERON FORMULA"
:Input "SIDE A=",A
:Input "SIDE B=",B
:Input "SIDE C=",C
:(A+B+C)/2→S
:Disp "AREA:",√(S*(S-A)*(S-B)*(S-C))
:Pause
:Stop
:Lbl 3
:ClrHome
:Disp "LAW OF COSINES"
:Disp "FIND SIDE C"
:Input "SIDE A=",A
:Input "SIDE B=",B
:Input "ANGLE C DEG=",C
:Disp "SIDE C:",√(A^2+B^2-2*A*B*cos(C))
:Pause
:Stop
:Lbl 4
:ClrHome
:Disp "LAW OF SINES"
:Disp "a/sinA=b/sinB"
:Input "SIDE A=",A
:Input "ANGLE A DEG=",E
:Input "ANGLE B DEG=",F
:Disp "SIDE B:",A*sin(F)/sin(E)
:Pause
```

**Notes:**
- Heron's: `s = (a+b+c)/2`, then `Area = √(s(s-a)(s-b)(s-c))`
- Law of Cosines: `c² = a² + b² - 2ab·cos(C)`
- Law of Sines: `a/sin(A) = b/sin(B)`
- **Make sure calculator is in Degree mode for options 3 and 4**

---

## Program 6: SYSTEMEQ — 2-Variable System of Equations

**Solves:** Two-equation linear system using Cramer's Rule:
```
AX + BY = E
CX + DY = F
```

**Name:** `SYSTEMEQ`

```
:ClrHome
:Disp "AX+BY=E"
:Disp "CX+DY=F"
:Input "A=",A
:Input "B=",B
:Input "C=",C
:Input "D=",D
:Input "E=",E
:Input "F=",F
:A*D-B*C→G
:If G=0
:Then
:Disp "NO UNIQUE SOLN"
:Else
:(E*D-B*F)/G→X
:(A*F-E*C)/G→Y
:Disp "X=",X
:Disp "Y=",Y
:End
:Pause
```

**Example:** `2X + 3Y = 12` and `X - Y = 1` → X=3, Y=2

---

## Program 7: PERCENT — Percentage Solver

**Solves:** Find %, find the part, or find the whole.

**Name:** `PERCENT`

```
:ClrHome
:Menu("PERCENT","FIND %",1,"FIND PART",2,"FIND WHOLE",3)
:Lbl 1
:ClrHome
:Disp "PART/WHOLE*100"
:Input "PART=",A
:Input "WHOLE=",B
:Disp "PERCENT:",100*A/B
:Pause
:Stop
:Lbl 2
:ClrHome
:Disp "WHOLE*(PCT/100)"
:Input "WHOLE=",A
:Input "PERCENT=",B
:Disp "PART:",A*B/100
:Pause
:Stop
:Lbl 3
:ClrHome
:Disp "PART/(PCT/100)"
:Input "PART=",A
:Input "PERCENT=",B
:Disp "WHOLE:",A/(B/100)
:Pause
```

---

## Cheat Sheet — Built-In ACT Useful Functions

These are already on the calculator — no programs needed:

| Function | Access | What It Does |
|----------|--------|-------------|
| `nCr` | `[MATH]` → PRB → 3 | Combinations: C(n,r) |
| `nPr` | `[MATH]` → PRB → 2 | Permutations: P(n,r) |
| `!` | `[MATH]` → PRB → 4 | Factorial |
| `abs(` | `[MATH]` → NUM → 1 | Absolute value |
| `gcd(` | `[MATH]` → NUM → 9 | Greatest common divisor |
| `lcm(` | `[MATH]` → NUM → 8 | Least common multiple |
| 1-Var Stats | `[STAT]` → CALC → 1 | Mean, median, std dev (enter data in L1 first) |
| `^(1/n)` | `[^]` then `(1/n)` | nth root (e.g., `8^(1/3)` = cube root of 8) |

### Quick Stat Setup for 1-Var Stats:
1. `[STAT]` → **EDIT** → enter numbers in L1
2. `[STAT]` → **CALC** → `1:1-Var Stats` → `[ENTER]`
3. Read: `x̄` = mean, `Med` = median, `Sx` = sample std dev

---

## ACT Formula Quick Reference

| Shape | Formula |
|-------|---------|
| Circle Area | `πr²` |
| Circle Circumference | `2πr` |
| Triangle Area | `½bh` |
| Trapezoid Area | `½(b₁+b₂)h` |
| Cylinder Volume | `πr²h` |
| Cone Volume | `⅓πr²h` |
| Sphere Volume | `(4/3)πr³` |
| Distance Formula | `√((x₂-x₁)²+(y₂-y₁)²)` |
| Slope | `(y₂-y₁)/(x₂-x₁)` |
| Pythagorean | `a²+b²=c²` |

### Special Right Triangles:
- **30-60-90:** sides `x`, `x√3`, `2x`
- **45-45-90:** sides `x`, `x`, `x√2`

---

*Good luck on the ACT. You've got this.*
