#!/usr/bin/env python3
"""Axial shortening calculator for a prismatic bar/short column.

Inputs use SI units: force in N, length in m, Young's modulus in Pa,
and cross-sectional area in m^2. Run with --cli for terminal mode.
"""

from __future__ import annotations

import argparse
import math
import sys


def calculate_shortening(force_n: float, length_m: float,
                         young_modulus_pa: float, area_m2: float) -> float:
    """Return axial shortening in metres using delta = P*L/(A*E).

    Zero force is allowed and gives zero shortening. The other values must
    be finite and strictly positive. This is a linear-elastic calculation.
    """
    values = {
        "force": force_n,
        "length": length_m,
        "Young's modulus": young_modulus_pa,
        "area": area_m2,
    }
    for name, value in values.items():
        if not math.isfinite(value):
            raise ValueError(f"{name} must be a finite number.")

    if force_n < 0:
        raise ValueError("Force must be zero or greater (compression magnitude).")
    for name, value in (("Length", length_m),
                        ("Young's modulus", young_modulus_pa),
                        ("Area", area_m2)):
        if value <= 0:
            raise ValueError(f"{name} must be greater than zero.")

    return force_n * length_m / (area_m2 * young_modulus_pa)


def parse_number(text: str, label: str) -> float:
    """Parse a numeric input, accepting either decimal point or comma."""
    try:
        value = float(text.strip().replace(",", "."))
    except ValueError as exc:
        raise ValueError(f"{label}: enter a valid number.") from exc
    if not math.isfinite(value):
        raise ValueError(f"{label}: enter a finite number.")
    return value


def run_cli() -> int:
    print("Axial Shortening Calculator (SI units)")
    print("Enter force in N, length in m, Young's modulus in Pa, area in m^2.\n")
    try:
        force = parse_number(input("Axial force P (N): "), "Force")
        length = parse_number(input("Length L (m): "), "Length")
        modulus = parse_number(input("Young's modulus E (Pa): "), "Young's modulus")
        area = parse_number(input("Cross-sectional area A (m^2): "), "Area")
        shortening = calculate_shortening(force, length, modulus, area)
    except (ValueError, EOFError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    print(f"\nAxial shortening: {shortening:.8g} m")
    print(f"                  {shortening * 1000:.8g} mm")
    return 0


class ShorteningApp:
    """Small desktop GUI built with Python's standard-library Tkinter."""

    def __init__(self, root) -> None:
        import tkinter as tk
        from tkinter import messagebox, ttk

        self.root = root
        self.messagebox = messagebox
        root.title("Axial Shortening Calculator")
        root.resizable(False, False)

        frame = ttk.Frame(root, padding=18)
        frame.grid(row=0, column=0, sticky="nsew")

        ttk.Label(frame, text="Axial Shortening Calculator",
                  font=("TkDefaultFont", 15, "bold")).grid(
                      row=0, column=0, columnspan=2, pady=(0, 8))
        ttk.Label(frame, text="Enter values in SI units. Compression force is entered as a positive magnitude.",
                  wraplength=420).grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, 14))

        self.entries: dict[str, ttk.Entry] = {}
        fields = [
            ("force", "Axial force P (N)"),
            ("length", "Length L (m)"),
            ("modulus", "Young's modulus E (Pa)"),
            ("area", "Cross-sectional area A (m²)"),
        ]
        for row, (key, label) in enumerate(fields, start=2):
            ttk.Label(frame, text=label).grid(row=row, column=0, sticky="w", padx=(0, 16), pady=5)
            entry = ttk.Entry(frame, width=25)
            entry.grid(row=row, column=1, sticky="ew", pady=5)
            self.entries[key] = entry

        # Worked example values: result is 0.00001 m = 0.01 mm.
        defaults = {"force": "10000", "length": "2",
                    "modulus": "200000000000", "area": "0.01"}
        for key, value in defaults.items():
            self.entries[key].insert(0, value)

        ttk.Button(frame, text="Calculate", command=self.calculate).grid(
            row=6, column=0, columnspan=2, sticky="ew", pady=(14, 8))
        self.result = ttk.Label(frame, text="Result will appear here.",
                                font=("TkDefaultFont", 11, "bold"))
        self.result.grid(row=7, column=0, columnspan=2, sticky="w", pady=(4, 0))
        ttk.Label(frame, text="Model: δ = PL/(AE). Buckling and material limits are not checked.",
                  wraplength=420).grid(row=8, column=0, columnspan=2,
                                      sticky="w", pady=(12, 0))
        self.entries["force"].focus_set()
        root.bind("<Return>", lambda _event: self.calculate())

    def calculate(self) -> None:
        labels = {
            "force": "Force P (N)", "length": "Length L (m)",
            "modulus": "Young's modulus E (Pa)", "area": "Area A (m²)",
        }
        try:
            values = {key: parse_number(entry.get(), labels[key])
                      for key, entry in self.entries.items()}
            shortening = calculate_shortening(
                values["force"], values["length"], values["modulus"], values["area"]
            )
        except ValueError as exc:
            self.messagebox.showerror("Invalid input", str(exc), parent=self.root)
            return

        self.result.configure(
            text=f"Shortening: {shortening:.8g} m  |  {shortening * 1000:.8g} mm"
        )


def run_gui() -> int:
    try:
        import tkinter as tk
        root = tk.Tk()
    except (ImportError, tk.TclError) as exc:
        print(f"Could not start the graphical interface: {exc}\n"
              "Try running with --cli in a terminal.", file=sys.stderr)
        return 1
    ShorteningApp(root)
    root.mainloop()
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Calculate axial shortening of a prismatic member.")
    parser.add_argument("--cli", action="store_true", help="run in terminal instead of opening the GUI")
    args = parser.parse_args()
    return run_cli() if args.cli else run_gui()


if __name__ == "__main__":
    raise SystemExit(main())
