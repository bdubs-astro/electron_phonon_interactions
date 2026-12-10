"""
Indirect band gap of silicon vs. temperature: two models compared.

1) Cardona
   M. Cardona, "Electron–phonon interaction in tetrahedral semiconductors,"
   Solid State Commun. 133, 3–18 (2005), Eq. (17):

       E(T) = E(0) - (zeta*T_D/2) * { [1 + (2T/T_D)^p]^(1/p) - 1 }

   Si: E(0) = 1.170 eV, zeta = 0.318 meV/K, p = 2.33.
   T_D is not stated directly; it follows from the quoted zero-point
   renormalization  zeta*T_D/2 = 64 meV  ->  T_D = 2*64/0.318 ≈ 402.5 K.

2) Pässler
   R. Pässler, "Dispersion-related description of temperature dependencies of
   band gaps in semiconductors," Phys. Rev. B 66, 085201 (2002), Eq. (23):

       E(T) = E(0) - alpha*Theta * { (1 - 3D^2) / (exp(Theta/T) - 1)
              + (3D^2/2) * [ (1 + c2 x^2 + c3 x^3 + c4 x^4 + x^6)^(1/6) - 1 ] }

   with x = 2T/Theta, c2 = pi^2 / (3(1 + D^2)), c3 = (3D^2 - 1)/4, c4 = 8/3
   (Eqs. 21-22). D is the dispersion coefficient.
   Si (Table I): alpha = 3.23e-4 eV/K, Theta = 446 K, D = 0.51,
   alpha*Theta/2 = 72 meV, fitted to data from 2 to 415 K.
   Table I does not list E(0); the paper says it matches the earlier models,
   so the same 1.170 eV as Cardona is used here. The two curves then differ
   only in their temperature dependence.

Both models share the same high-T asymptote form (zeta <-> alpha, T_D <-> Theta):
    E(T) ≈ E(0) + alpha*Theta/2 - alpha*T
Extrapolated to T = 0 it gives the unrenormalized ("bare") gap
E(0) + alpha*Theta/2, so alpha*Theta/2 is the zero-point renormalization (ZPR).
"""

from dataclasses import dataclass
from typing import Callable

import numpy as np

from aux_functions.add_plot_tab import TabbedPlotWindow
import addcopyfighandler  # noqa: F401  allows ctrl+c to copy the current figure

HC_EV_NM = 1239.84198  # hc in eV*nm
E0_SI = 1.170          # eV, Si indirect gap at T = 0 (used by both models)


@dataclass(frozen=True)
class GapModel:
    name: str        # short name used in tab titles, legends and file names
    reference: str   # citation shown in plot titles
    color: str
    E0: float        # eV, gap at T = 0
    alpha: float     # eV/K, high-T slope (zeta for Cardona)
    theta: float     # K, characteristic temperature (T_D for Cardona)
    params: str      # parameter summary for the plot title (mathtext)
    gap_fn: Callable[[np.ndarray], np.ndarray]

    @property
    def zpr(self):
        """Zero-point renormalization magnitude alpha*Theta/2 (eV)."""
        return self.alpha * self.theta / 2

    def gap(self, T):
        return self.gap_fn(np.asarray(T, dtype=float))

    def asymptote(self, T):
        """High-T linear asymptote, extrapolated to T = 0."""
        return self.E0 + self.zpr - self.alpha * np.asarray(T, dtype=float)


# --- Cardona, Eq. (17) ---
C_ZETA = 0.318e-3          # eV/K
C_P = 2.33
C_ZPR = 64e-3              # eV
C_TD = 2 * C_ZPR / C_ZETA  # K (~402.5 K)


def cardona_gap(T):
    return E0_SI - (C_ZETA * C_TD / 2) * ((1 + (2 * T / C_TD) ** C_P) ** (1 / C_P) - 1)


# --- Pässler, Eq. (23), Si parameters from Table I ---
P_ALPHA = 3.23e-4  # eV/K
P_THETA = 446.0    # K
P_DELTA = 0.51
P_TMAX_FIT = 415   # K, upper end of the Si data Pässler fitted


def paessler_gap(T):
    D2 = P_DELTA ** 2
    x = 2 * T / P_THETA
    c2 = np.pi ** 2 / (3 * (1 + D2))
    c3 = (3 * D2 - 1) / 4
    c4 = 8 / 3
    with np.errstate(divide="ignore", over="ignore"):
        bose = 1 / np.expm1(P_THETA / T)  # -> 0 as T -> 0
    root = (1 + c2 * x**2 + c3 * x**3 + c4 * x**4 + x**6) ** (1 / 6) - 1
    return E0_SI - P_ALPHA * P_THETA * ((1 - 3 * D2) * bose + 1.5 * D2 * root)


CARDONA = GapModel(
    name="Cardona",
    reference="Cardona (2005), Eq. 17",
    color="#2a6fdb",
    E0=E0_SI, alpha=C_ZETA, theta=C_TD,
    params=rf"$T_D$ = {C_TD:.1f} K, p = {C_P}",
    gap_fn=cardona_gap,
)

PAESSLER = GapModel(
    name="Pässler",
    reference="Pässler (2002), Eq. 23",
    color="#d9480f",
    E0=E0_SI, alpha=P_ALPHA, theta=P_THETA,
    params=rf"$\Theta$ = {P_THETA:.0f} K, $\Delta$ = {P_DELTA}",
    gap_fn=paessler_gap,
)


def ev_to_nm(E):
    """Photon energy (eV) <-> wavelength (nm). Self-inverse: lambda = hc / E."""
    with np.errstate(divide="ignore"):
        return HC_EV_NM / np.asarray(E, dtype=float)


def _style(ax):
    ax.grid(True, color="#e3e3e3", lw=0.8)
    ax.spines[["top", "right"]].set_visible(False)


def plot_gap_vs_T(fig, T, m):
    """Gap (eV) vs. T for one model, with band-edge wavelength on the right axis."""
    ax = fig.add_subplot()
    ax.plot(T, m.gap(T), color=m.color, lw=2, label=f"{m.name} model")
    ax.plot(T, m.asymptote(T), color="#6b6b6b", lw=1.5, ls="--",
            label=r"High-$T$ asymptote")

    # Mark the zero-point renormalization at T = 0
    ax.annotate("", xy=(0, m.E0), xytext=(0, m.E0 + m.zpr),
                arrowprops=dict(arrowstyle="<->", color="#333333", lw=1))
    # Label sits up and right of the arrow, above the dashed line.
    ax.text(110, m.E0 + 0.8 * m.zpr, f"ZPR = {m.zpr*1e3:.0f} meV",
            va="center", fontsize=10, color="#333333")

    ax.set_xlabel("Temperature (K)")
    ax.set_ylabel(r"Indirect band gap $E_g$ (eV)")
    fig.suptitle(f"Si indirect band gap vs. T: {m.reference}")
    ax.set_title(m.params, fontsize=10, color="#555555")
    ax.set_xlim(0, T.max())
    _style(ax)

    secax = ax.secondary_yaxis("right", functions=(ev_to_nm, ev_to_nm))
    secax.set_ylabel("Band-edge wavelength (nm)")
    ax.legend(frameon=False)
    fig.set_layout_engine("tight")  # re-applied whenever the window resizes


def plot_T_vs_bew(fig, T, m):
    """T vs. band-edge wavelength (nm) for one model, with gap energy on the top axis."""
    ax = fig.add_subplot()
    ax.plot(ev_to_nm(m.gap(T)), T, color=m.color, lw=2, label=f"{m.name} model")
    ax.plot(ev_to_nm(m.asymptote(T)), T, color="#6b6b6b", lw=1.5, ls="--",
            label=r"High-$T$ asymptote")

    ax.set_xlabel("Band-edge wavelength (nm)")
    ax.set_ylabel("Temperature (K)")
    fig.suptitle(f"Si temperature vs. band-edge wavelength: {m.reference}")
    ax.set_ylim(0, T.max())
    _style(ax)

    secax = ax.secondary_xaxis("top", functions=(ev_to_nm, ev_to_nm))
    secax.set_xlabel(r"Indirect band gap $E_g$ (eV)")
    ax.legend(frameon=False, loc="upper left")
    fig.set_layout_engine("tight")  # re-applied whenever the window resizes


def plot_comparison(fig, T, models):
    """Both models overlaid (top) and their difference in meV (bottom)."""
    ax, ax_diff = fig.subplots(2, 1, sharex=True, height_ratios=[3, 1.3])

    # The curves nearly coincide, so the first is drawn wide and the second
    # thin on top of it, keeping both visible.
    for m, lw in zip(models, (4, 1.5)):
        ax.plot(T, m.gap(T), color=m.color, lw=lw, label=m.reference)
        ax.plot(T, m.asymptote(T), color=m.color, lw=1, ls="--", alpha=0.7,
                label=f"{m.name} high-$T$ asymptote (ZPR = {m.zpr*1e3:.0f} meV)")
    ax.set_ylabel(r"Indirect band gap $E_g$ (eV)")
    ax.legend(frameon=False, fontsize=8.5, loc="lower left")
    _style(ax)

    a, b = models
    ax_diff.plot(T, (b.gap(T) - a.gap(T)) * 1e3, color="#333333", lw=1.5)
    ax_diff.axhline(0, color="#999999", lw=0.8)
    ax_diff.set_ylabel(f"{b.name} − {a.name}\n(meV)", fontsize=9)
    ax_diff.set_xlabel("Temperature (K)")
    ax_diff.set_xlim(0, T.max())
    _style(ax_diff)

    # Beyond this temperature Pässler's Si curve is an extrapolation.
    for axis in (ax, ax_diff):
        axis.axvline(P_TMAX_FIT, color="#999999", lw=0.8, ls=":")
    ax.text(P_TMAX_FIT + 10, ax.get_ylim()[1], f"Pässler Si data end at {P_TMAX_FIT} K",
            va="top", fontsize=8, color="#777777")

    fig.suptitle("Si indirect band gap vs. T: Cardona vs. Pässler")
    fig.set_layout_engine("tight")


def main():
    T = np.linspace(0, 1000, 1001)
    models = (CARDONA, PAESSLER)

    win = TabbedPlotWindow("Si Indirect Band Gap: Cardona vs. Pässler")

    for m in models:
        tag = m.name.lower().replace("ä", "ae")

        fig = win.add_tab(f"{m.name}: gap vs. T")
        plot_gap_vs_T(fig, T, m)
        fig.savefig(f"si_indirect_gap_{tag}.png", dpi=150)  # saved at 7x5 in, before the window resizes it

        fig = win.add_tab(f"{m.name}: T vs. wavelength")
        plot_T_vs_bew(fig, T, m)
        fig.savefig(f"si_T_vs_bew_{tag}.png", dpi=150)

    fig = win.add_tab("Comparison", figsize=(7, 6))
    plot_comparison(fig, T, models)
    fig.savefig("si_gap_comparison.png", dpi=150)

    win.tabs.setCurrentIndex(0)
    win.show()
    win.raise_to_front()
    win.exec()


if __name__ == "__main__":
    main()
