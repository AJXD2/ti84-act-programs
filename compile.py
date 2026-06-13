"""Compile TI-84 Plus programs from SPEC.md into .8xp files."""

from tivars.types import TIProgram
from tivars.models import TI_84P
import os

PROGRAMS = {
    "QUADFORM": """\
:ClrHome
:Disp "AX^2+BX+C=0"
:Input "A=",A
:Input "B=",B
:Input "C=",C
:B^2-4*A*C→D
:If D>0
:Then
:Disp "2 REAL ROOTS"
:Disp "X1=",(~B+√(D))/(2*A)
:Disp "X2=",(~B-√(D))/(2*A)
:End
:If D=0
:Then
:Disp "1 ROOT (DOUBLE)"
:Disp "X=",~B/(2*A)
:End
:If D<0
:Then
:Disp "COMPLEX ROOTS"
:Disp "REAL PART:",~B/(2*A)
:Disp "IMAG PART:",√(~D)/(2*A)
:End
:Pause""",

    "DISTMID": """\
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
:Pause""",

    "LINEQ": """\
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
:Pause""",

    "CIRCFORM": """\
:ClrHome
:Menu("CIRCLE SOLVER","AREA+CIRC",1,"ARC LENGTH",2,"SECTOR AREA",3)
:Lbl 1
:ClrHome
:Input "RADIUS=",R
:Disp "AREA:",pi*R^2
:Disp "CIRCUMF:",2*pi*R
:Pause
:Stop
:Lbl 2
:ClrHome
:Disp "USE DEGREES"
:Input "RADIUS=",R
:Input "CENTRAL ANG=",T
:Disp "ARC LEN:",2*pi*R*(T/360)
:Pause
:Stop
:Lbl 3
:ClrHome
:Input "RADIUS=",R
:Input "CENTRAL ANG=",T
:Disp "SECTOR AREA:",pi*R^2*(T/360)
:Pause""",

    "TRIANGLE": """\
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
:Pause""",

    "SYSTEMEQ": """\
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
:Pause""",

    "PERCENT": """\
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
:Pause""",
}

os.makedirs("programs", exist_ok=True)

for name, code in PROGRAMS.items():
    # Strip leading ':' — tivars encodes them as literal colon tokens
    # 'Pause' at end-of-line has no trailing space; tivars needs 'Pause ' to
    # match the keyword token rather than spelling it out character by character
    stripped = "\n".join(line.lstrip(":") for line in code.splitlines())
    stripped = stripped.replace("Pause\n", "Pause \n").replace("Pause", "Pause ")
    prog = TIProgram(name=name)
    prog.load_string(stripped, model=TI_84P)
    path = f"programs/{name}.8xp"
    prog.save(path)
    size = os.path.getsize(path)
    print(f"  {name}.8xp  ({size} bytes)")

print(f"\nDone — {len(PROGRAMS)} programs written to programs/")
