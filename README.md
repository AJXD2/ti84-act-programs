# TI-84 ACT Math Programs

Seven TI-BASIC programs for the TI-84 Plus covering the math topics that show up most on the ACT. Programs are source-controlled here and compiled to `.8xp` files for transfer.

> [!NOTE]
> Programs here were made with the help of [Claude Code](claude.ai). I however did the troubleshooting (Claude isnt very good at TI-Basic)

## Programs

| Name | What it does |
|------|-------------|
| `QUADFORM` | Quadratic formula - two real roots, double root, or complex |
| `DISTMID` | Distance and midpoint between two points |
| `LINEQ` | Slope and y-intercept from two points, catches vertical lines |
| `CIRCFORM` | Area/circumference, arc length, sector area (menu-driven) |
| `TRIANGLE` | SAS area, Heron's, Law of Cosines, Law of Sines (menu-driven) |
| `SYSTEMEQ` | 2-variable linear system via Cramer's Rule |
| `PERCENT` | Find percent, part, or whole (menu-driven) |

Full formula reference and key locations are in `SPEC.md`.

## Setup

Requires Python 3.10+ and `tivars`:

```bash
python3 -m venv .venv
.venv/bin/pip install tivars
```

## Compiling

```bash
.venv/bin/python3 compile.py
```

Outputs `.8xp` files to `programs/`.

## Transferring to Calculator

Uses `tilp`. Make sure the calculator is on and connected via USB.

```bash
tilp --no-gui --silent --calc=TI84+ --cable=USB programs/*.8xp
```

If you get a permissions error on Linux, add a udev rule:

```bash
echo 'SUBSYSTEM=="usb", ATTRS{idVendor}=="0451", ATTRS{idProduct}=="e003", MODE="0664", GROUP="users"' \
  | sudo tee /etc/udev/rules.d/99-ti84.rules
sudo udevadm control --reload-rules && sudo udevadm trigger
```

## Testing

Open `test.html` in a browser. All test cases are pre-filled, run each program on the calc, mark pass/fail, export results as JSON when done.

## Notes on tokenization

A few things that tripped up the `tivars` encoder and are already handled in `compile.py`:

- Source lines must not have a leading `:` - tivars encodes it as a literal colon token, not a line separator
- Negation (`-B`) needs `~B` in source (`0xB0`), not the subtraction operator (`0x71`)
- `Pause`, `Disp`, `Input`, `Lbl`, `Goto` all need a trailing space to match the keyword token

## Calculator settings

Set to **Degree mode** before running anything that uses trig (`TRIANGLE` options 3/4, `CIRCFORM` options 2/3).

`[MODE]` → highlight **Degree** → `[ENTER]`
