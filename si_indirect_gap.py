"""
M. Cardona, "Electron–phonon interaction in tetrahedral semiconductors," Solid State Commun. 133, 3–18 (2005).

Indirect band gap of silicon vs. temperature using the empirical expression (Eq. 17):

    w_ind(T) = w_ind(0) - (zeta*T_D/2) * { [1 + (2T/T_D)^p]^(1/p) - 1 }

Parameters (Si): w_ind(0) = 1.170 eV, zeta = 0.318 meV/K, p = 2.33.
T_D is not stated directly; it follows from the quoted zero-point
renormalization  -zeta*T_D/2 = -64 meV  ->  T_D = 2*64/0.318 ≈ 402.5 K.

High-T asymptote (T >> T_D):
    w_ind(T) ≈ w_ind(0) + zeta*T_D/2 - zeta*T
Extrapolating it to T = 0 gives the unrenormalized gap w_ind(0) + zeta*T_D/2,
which is the dashed line in the figure.
"""

import numpy as np

from aux_functions.add_plot_tab import TabbedPlotWindow
import addcopyfighandler  # noqa: F401  allows ctrl+c to copy the current figure

# --- Parameters ---
W0 = 1.170            # eV, gap at T = 0
ZETA = 0.318e-3       # eV/K
P = 2.33
ZPR = 64e-3           # eV, zero-point renormalization magnitude (zeta*T_D/2)
T_D = 2 * ZPR / ZETA  # K  (~402.5 K)
HC_EV_NM = 1239.84198  # hc in eV*nm


def gap(T):
    """Indirect gap (eV) from Eq. (17)."""
    T = np.asarray(T, dtype=float)
    return W0 - (ZETA * T_D / 2) * ((1 + (2 * T / T_D) ** P) ** (1 / P) - 1)


def asymptote(T):
    """High-temperature linear asymptote of Eq. (17), extrapolated to T = 0."""
    return W0 + ZETA * T_D / 2 - ZETA * np.asarray(T, dtype=float)


def ev_to_nm(E):
    """Photon energy (eV) <-> wavelength (nm). Self-inverse: lambda = hc / E."""
    with np.errstate(divide="ignore"):
        return HC_EV_NM / np.asarray(E, dtype=float)


def _style(ax):
    ax.grid(True, color="#e3e3e3", lw=0.8)
    ax.spines[["top", "right"]].set_visible(False)


def plot_gap_vs_T(fig, T):
    """Tab 1: gap (eV) vs. T, with band-edge wavelength on the right axis."""
    ax = fig.add_subplot()
    ax.plot(T, gap(T), color="#2a6fdb", lw=2, label="model fit")
    ax.plot(T, asymptote(T), color="#6b6b6b", lw=1.5, ls="--",
            label=r"High-$T$ asymptote")

    # Mark the zero-point renormalization at T = 0
    ax.annotate("", xy=(0, W0), xytext=(0, W0 + ZPR),
                arrowprops=dict(arrowstyle="<->", color="#333333", lw=1))
    # Label sits up and right of the arrow, above the dashed line.
    ax.text(110, W0 + 0.8 * ZPR, f"ZPR = {ZPR*1e3:.0f} meV",
            va="center", fontsize=10, color="#333333")

    ax.set_xlabel("Temperature (K)")
    ax.set_ylabel(r"Indirect gap $\hbar\omega_{ind}$ (eV)")
    ax.set_title(rf"Si indirect gap vs. $T$  ($T_D$ = {T_D:.1f} K, p = {P})")
    ax.set_xlim(0, T.max())
    _style(ax)

    secax = ax.secondary_yaxis("right", functions=(ev_to_nm, ev_to_nm))
    secax.set_ylabel("Band-edge wavelength (nm)")
    ax.legend(frameon=False)
    fig.set_layout_engine("tight")  # re-applied whenever the window resizes


def plot_T_vs_bew(fig, T):
    """Tab 2: T vs. band-edge wavelength (nm), with gap energy on the top axis."""
    ax = fig.add_subplot()
    ax.plot(ev_to_nm(gap(T)), T, color="#2a6fdb", lw=2, label="model fit")
    ax.plot(ev_to_nm(asymptote(T)), T, color="#6b6b6b", lw=1.5, ls="--",
            label=r"High-$T$ asymptote")

    ax.set_xlabel("Band-edge wavelength (nm)")
    ax.set_ylabel("Temperature (K)")
    fig.suptitle("Si temperature vs. band-edge wavelength")
    ax.set_ylim(0, T.max())
    _style(ax)

    secax = ax.secondary_xaxis("top", functions=(ev_to_nm, ev_to_nm))
    secax.set_xlabel(r"Indirect gap $\hbar\omega_{ind}$ (eV)")
    ax.legend(frameon=False, loc="upper left")
    fig.set_layout_engine("tight")  # re-applied whenever the window resizes


def main():
    T = np.linspace(0, 1000, 1001)

    win = TabbedPlotWindow("Si Indirect Gap")

    fig = win.add_tab("Gap vs. T")
    plot_gap_vs_T(fig, T)
    fig.savefig("si_indirect_gap.png", dpi=150)  # saved at 7x5 in, before the window resizes it

    fig = win.add_tab("T vs. wavelength")
    plot_T_vs_bew(fig, T)
    fig.savefig("si_T_vs_bew.png", dpi=150)

    win.tabs.setCurrentIndex(0)
    win.show()
    win.raise_to_front()
    win.exec()


if __name__ == "__main__":
    main()
