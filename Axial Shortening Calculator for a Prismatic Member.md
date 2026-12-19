# Axial Shortening Calculator for a Prismatic Member

A small Python engineering project that calculates the axial shortening of a straight bar or short column under a concentric axial compressive force. It includes a simple graphical user interface built with Tkinter and can also be run from the command line.

> **Educational notice:** This is a basic educational calculator, not a substitute for an approved engineering design or review. Do not rely on its results alone to make structural safety decisions.

## Engineering Problem

Estimate the axial shortening of a straight member with a constant cross-section subjected to an axial compressive force. Under linear-elastic assumptions, with uniformly distributed stress and strain, the change in length is calculated as:

```text
δ = P L / (A E)
```

where:

- `δ` is the axial shortening in metres (m).
- `P` is the magnitude of the axial compressive force in newtons (N). Enter it as a positive magnitude; zero force is also allowed.
- `L` is the member length in metres (m).
- `A` is the cross-sectional area in square metres (m²).
- `E` is Young's modulus in pascals (Pa = N/m²).

The program displays the result in metres and millimetres, using `1 m = 1000 mm`.

## Project Contents

```text
column-shortening/
├── main.py      # Calculator with a GUI and command-line mode
└── README.md    # Problem, formula, usage, example, and model assumptions
```

## Requirements

- Python 3.9 or newer.
- No third-party Python packages are required.
- The graphical interface uses `tkinter`. It is commonly included with Python on Windows and macOS. Some Linux distributions require installing the Tkinter package separately. If Tkinter is unavailable, use the command-line mode.

## How to Run

Keep `main.py` and `README.md` in the same directory, then open a terminal in that directory.

### Graphical Interface (default)

```bash
python main.py
```

On Linux or macOS, you may need to use `python3 main.py`. Enter values in SI units and click **Calculate**. Pressing Enter also calculates the result. The interface starts with the example values below; replace them with the values for your problem.

### Command-Line Mode

```bash
python main.py --cli
```

Enter the requested values in this order: force in newtons, length in metres, Young's modulus in pascals, and area in square metres. Decimal points and decimal commas are accepted.

## Worked Verification Example

Use these values:

```text
P = 10000 N
L = 2 m
E = 200000000000 Pa
A = 0.01 m²
```

Calculation:

```text
δ = (10000 × 2) / (0.01 × 200000000000)
  = 0.00001 m
  = 0.01 mm
```

The program should display `1e-05 m` (equivalent to `0.00001 m`) and `0.01 mm`.

### Example Command-Line Run

Run the program in command-line mode and enter the following values. The transcript shows the expected output:

```text
$ python main.py --cli
Axial Shortening Calculator (SI units)
Enter force in N, length in m, Young's modulus in Pa, area in m^2.

Axial force P (N): 10000
Length L (m): 2
Young's modulus E (Pa): 200000000000
Cross-sectional area A (m^2): 0.01

Axial shortening: 1e-05 m
                  0.01 mm
```

## Input Validation

- Force must be zero or greater and is entered as the magnitude of the compressive force.
- Length, Young's modulus, and cross-sectional area must be greater than zero.
- Inputs must be finite numbers, not text or infinite values.
- Invalid input produces an error message in the GUI; command-line mode prints the reason for the error.

## Model Assumptions and Limitations

The calculation assumes a straight prismatic member with a constant cross-section, a concentric axial load, a homogeneous and isotropic material with linear-elastic behaviour, a constant Young's modulus, small deformation, and no thermal effects, geometric imperfections, or stress concentrations.

The program does not check buckling, material strength, safety factors, self-weight, shear, or bending, and it does not determine whether a design is structurally adequate. This model may therefore be insufficient for slender columns, eccentric loading, or materials stressed beyond their elastic range.

## Graphical Interface

The interface is built with `tkinter` and `ttk`, which are part of Python's standard library. It provides four input fields, a Calculate button, and a result display. The `calculate_shortening` function is separate from the GUI logic, so the calculation can be tested or reused without opening a graphical window. See `main.py` for the implementation.
