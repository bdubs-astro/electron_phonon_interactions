"""
Compare band gap temperature dependencies of several semiconductors using
Pässler's dispersion-related model with the parameters from Table I of

    R. Pässler, Phys. Rev. B 66, 085201 (2002).

Table I does not list E(0), so this script works with the gap shift
E(T) - E(0), which needs only alpha, Theta and Delta.

Outputs (written to the current folder):
    paessler_parameters.csv   one row per selected material (Table I values)
    paessler_gap_shift.csv    E(T) - E(0) in meV, one column per material
    paessler_gap_shift.png    gap shift vs. T
    paessler_slope.png        -dE/dT vs. T, approaching the limiting slope alpha
    paessler_zpr.png          zero-point renormalization alpha*Theta/2 per material

To compare other materials, edit SELECTED below. Any name from TABLE_I works.
"""

import csv
from dataclasses import dataclass

import matplotlib as mpl
import numpy as np

from aux_functions.add_plot_tab import TabbedPlotWindow
from aux_functions.paessler import paessler_shift
import addcopyfighandler  # noqa: F401  allows ctrl+c to copy the current figure


@dataclass(frozen=True)
class Material:
    name: str
    refs: str          # reference numbers in Pässler's paper
    t_min: float       # K, temperature range of the fitted data
    t_max: float       # K
    alpha: float       # eV/K, limiting high-T slope
    theta: float       # K, average phonon temperature
    delta: float       # dispersion coefficient
    zpr_table: float   # meV, alpha*Theta/2 as printed in Table I
    uncertain: str = ""  # "all" or "delta": values in parentheses in Table I

    @property
    def zpr(self):
        """Zero-point renormalization alpha*Theta/2 in meV, computed."""
        return self.alpha * self.theta / 2 * 1e3

    def shift_meV(self, T):
        return paessler_shift(T, self.alpha, self.theta, self.delta) * 1e3

    def slope_meV_per_K(self, T):
        """-dE/dT in meV/K on the grid T (numerical derivative), positive for a shrinking gap."""
        return -np.gradient(self.shift_meV(T), T)

    @property
    def label(self):
        return f"{self.name} (uncertain)" if self.uncertain else self.name


# Table I of Pässler (2002). Values in parentheses in the paper are marked
# uncertain: "all" = whole row in parentheses, "delta" = only Delta.
TABLE_I = {m.name: m for m in [
    Material("Diamond", "30", 103, 660, 5.0e-4, 1335, 0.11, 334, "all"),
    Material("SiC (15R)", "31", 6, 645, 4.67e-4, 919, 0.32, 215),
    Material("Si", "32,33", 2, 415, 3.23e-4, 446, 0.51, 72),
    Material("Ge", "34", 4, 416, 4.13e-4, 253, 0.49, 52),
    Material("AlN", "35", 4, 298, 9.1e-4, 770, 0.34, 350, "all"),
    Material("AlAs", "36", 4, 287, 3.90e-4, 256, 0.48, 50),
    Material("AlSb", "37", 4, 298, 3.45e-4, 205, 0.76, 35),
    Material("GaN", "38", 2, 1067, 6.14e-4, 586, 0.40, 180),
    Material("GaP", "39,40", 4, 680, 4.77e-4, 355, 0.60, 85),
    Material("GaAs", "41,42", 2, 673, 4.77e-4, 252, 0.43, 60),
    Material("GaSb", "43,44", 9, 300, 3.87e-4, 205, 0.44, 40),
    Material("InN", "45", 4, 300, 2.3e-4, 590, 0.35, 68, "all"),
    Material("InP", "46,47", 4, 873, 3.96e-4, 274, 0.48, 54),
    Material("InAs", "48", 10, 300, 2.82e-4, 147, 0.68, 21, "delta"),
    Material("InSb", "48,49", 10, 550, 2.54e-4, 155, 0.36, 20, "delta"),
    Material("ZnS", "50", 2, 541, 5.49e-4, 285, 0.37, 78),
    Material("ZnSe", "50", 4, 500, 5.00e-4, 218, 0.36, 55),
    Material("ZnTe", "50", 2, 291, 4.68e-4, 170, 0.37, 40),
    Material("CdS", "51/54", 2, 289, 4.10e-4, 166, 0.47, 34),
    Material("CdSe", "55", 15, 550, 4.08e-4, 187, 0.20, 38, "delta"),
    Material("CdTe", "56", 2, 300, 3.08e-4, 104, 0.69, 16),
]}

SELECTED = ["InSb", "CdTe", "Si", "GaSb", "InP", "Ge", "ZnTe", "GaP", "GaAs", "GaN", "AlN"]

T_RANGE = np.linspace(0, 1000, 1001)  # K


def _style(ax):
    ax.grid(True, color="#e3e3e3", lw=0.8)
    ax.spines[["top", "right"]].set_visible(False)


def _colors(n):
    """n distinct colors from a qualitative colormap (integer index = i-th color)."""
    cmap = mpl.colormaps["tab10" if n <= 10 else "tab20"]
    return [cmap(i % cmap.N) for i in range(n)]


def plot_gap_shift(fig, T, materials):
    """E(T) - E(0) vs. T. Solid inside each material's fitted range, dashed beyond it."""
    ax = fig.add_subplot()
    for m, c in zip(materials, _colors(len(materials))):
        dE = m.shift_meV(T)
        fit = T <= m.t_max
        ax.plot(T[fit], dE[fit], color=c, lw=1.8, label=m.label)
        ax.plot(T[~fit], dE[~fit], color=c, lw=1.2, ls="--")

    ax.plot([], [], color="#777777", lw=1.2, ls="--", label="beyond fitted data")
    ax.set_xlabel("Temperature (K)")
    ax.set_ylabel(r"Band-gap shift $E(T) - E(0)$ (meV)")
    fig.suptitle("Band-gap shift vs. T: Pässler (2002), Eq. 23, Table I")
    ax.set_xlim(0, T.max())
    _style(ax)
    ax.legend(frameon=False, fontsize=8.5, loc="lower left")
    fig.set_layout_engine("tight")


def plot_slope(fig, T, materials):
    """-dE/dT vs. T. Each curve rises toward its limiting slope alpha, marked at the right edge."""
    ax = fig.add_subplot()
    for m, c in zip(materials, _colors(len(materials))):
        s = m.slope_meV_per_K(T)
        fit = T <= m.t_max
        ax.plot(T[fit], s[fit], color=c, lw=1.8, label=m.label)
        ax.plot(T[~fit], s[~fit], color=c, lw=1.2, ls="--")
        # alpha, the T -> infinity limit, as a marker just past the right edge
        ax.plot(T.max(), m.alpha * 1e3, marker="<", ms=7, color=c, clip_on=False)

    ax.plot([], [], color="#777777", lw=1.2, ls="--", label="beyond fitted data")
    ax.plot([], [], color="#777777", marker="<", ls="none", label=r"$\alpha$ (limit as $T \to \infty$)")
    ax.set_xlabel("Temperature (K)")
    ax.set_ylabel(r"$-dE/dT$ (meV/K)")
    fig.suptitle("Band-gap temperature coefficient vs. T: Pässler (2002), Eq. 23")
    ax.set_xlim(0, T.max())
    # Extra headroom above the highest curve so the legend sits clear of the data
    top = max(m.alpha for m in materials) * 1e3
    ax.set_ylim(0, 1.45 * top)
    _style(ax)
    ax.legend(frameon=False, fontsize=8.5, loc="upper left", ncols=3)
    fig.set_layout_engine("tight")


def plot_zpr(fig, materials):
    """Zero-point renormalization alpha*Theta/2 per material, largest at the top."""
    ax = fig.add_subplot()
    colors = dict(zip((m.name for m in materials), _colors(len(materials))))
    ordered = sorted(materials, key=lambda m: m.zpr)
    y = np.arange(len(ordered))
    bars = ax.barh(y, [m.zpr for m in ordered], color=[colors[m.name] for m in ordered],
                   hatch=["//" if m.uncertain == "all" else "" for m in ordered],
                   edgecolor="white", height=0.7)
    ax.bar_label(bars, fmt="%.0f", padding=3, fontsize=9)
    ax.set_yticks(y, [m.label for m in ordered])
    ax.set_xlabel(r"Zero-point renormalization $\alpha\Theta/2$ (meV)")
    fig.suptitle("Zero-point renormalization: Pässler (2002), Table I")
    ax.grid(True, axis="x", color="#e3e3e3", lw=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    fig.set_layout_engine("tight")


def parameter_table(materials):
    """Plain-text table of the selected materials, for the Parameters tab."""
    head = f"{'Material':<10}{'Refs':>7}{'T range (K)':>14}{'alpha (meV/K)':>15}" \
           f"{'Theta (K)':>11}{'Delta':>7}{'ZPR (meV)':>11}  Notes"
    lines = [head, "-" * len(head)]
    for m in materials:
        note = {"all": "all values uncertain", "delta": "Delta uncertain"}.get(m.uncertain, "")
        if m.delta > 0.75:
            note = (note + "; " if note else "") + "Delta above Eq. 23 range"
        lines.append(f"{m.name:<10}{m.refs:>7}{f'{m.t_min:g}-{m.t_max:g}':>14}"
                     f"{m.alpha*1e3:>15.3f}{m.theta:>11.0f}{m.delta:>7.2f}{m.zpr:>11.1f}  {note}")
    lines += ["", "ZPR = alpha*Theta/2, the zero-point renormalization.",
              "Values marked uncertain are in parentheses in Pässler's Table I."]
    return "\n".join(lines)


def write_parameters_csv(path, materials):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["material", "refs", "T_min_K", "T_max_K", "alpha_meV_per_K",
                    "theta_K", "delta", "zpr_meV", "uncertain"])
        for m in materials:
            w.writerow([m.name, m.refs, m.t_min, m.t_max, round(m.alpha * 1e3, 4),
                        m.theta, m.delta, round(m.zpr, 2), m.uncertain])


def write_shift_csv(path, T, materials):
    """Gap shift in meV on the T grid, one column per material."""
    data = np.column_stack([T] + [m.shift_meV(T) for m in materials])
    header = ["T_K"] + [f"{m.name}_dE_meV" for m in materials]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        for row in data:
            w.writerow([f"{row[0]:g}"] + [f"{v + 0.0:.4f}" for v in row[1:]])  # + 0.0 turns -0.0 into 0.0


def main():
    materials = [TABLE_I[name] for name in SELECTED]
    T = T_RANGE

    write_parameters_csv("paessler_parameters.csv", materials)
    write_shift_csv("paessler_gap_shift.csv", T, materials)

    win = TabbedPlotWindow("Band gap shift: Pässler model, Table I")

    fig = win.add_tab("Band gap shift vs. T")
    plot_gap_shift(fig, T, materials)
    fig.savefig("paessler_gap_shift.png", dpi=150)

    fig = win.add_tab("Slope vs. T")
    plot_slope(fig, T, materials)
    fig.savefig("paessler_slope.png", dpi=150)

    fig = win.add_tab("Zero-point renormalization")
    plot_zpr(fig, materials)
    fig.savefig("paessler_zpr.png", dpi=150)

    win.add_log_tab("Parameters")
    win.log(parameter_table(materials))

    win.tabs.setCurrentIndex(0)
    win.show()
    win.raise_to_front()
    win.exec()


if __name__ == "__main__":
    main()
