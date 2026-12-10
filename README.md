<!--
Create a stand-alone html file. 

Note that this requires pandoc, which is installed separately (i.e., not a Python package): https://pandoc.org/installing.html

pandoc README.md -o README.html --embed-resources --standalone --math-method=mathjax:"https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js" -c style.css --metadata title="Semiconductor Band Gaps vs. Temperature"

-->

# Temperature dependence of semiconductor band gaps: Cardona and Pässler models

Band gaps in most semiconductors shrink as temperature rises, mainly because of the electron–phonon interaction. This repository models that temperature dependence from 0 to 1000 K in three parts:

1. [**Si, Cardona model**](#cardona-model): the indirect band gap of silicon from Cardona's empirical fit, with the zero-point renormalization and band-edge wavelength.
2. [**Si, Pässler model**](#pässler-model): the same gap from Pässler's dispersion-related model, compared with Cardona's.
3. [**Other materials**](#other-materials): Pässler's model applied to 11 semiconductors, comparing their band-gap shifts, slopes and zero-point renormalizations.

Parts 1 and 2 come from `si_indirect_gap.py`, and part 3 from `paessler_materials.py`. See [Usage](#usage) to run them.

## Cardona model

`si_indirect_gap.py` first plots the indirect band gap of silicon vs. temperature, using the empirical fit from

> M. Cardona, "Electron–phonon interaction in tetrahedral semiconductors," *Solid State Commun.* **133**, 3–18 (2005), Eq. (17). [Ref. 1](#references)

![Si band gap vs. temperature, Cardona (2005)](files_for_docs/si_indirect_gap_cardona.png)

![Si temperature vs. band-edge wavelength, Cardona (2005)](files_for_docs/si_T_vs_bew_cardona.png)

In the graph of band gap vs. temperature, the dashed line represents the high-temperature asymptote which corresponds to the classical limit of lattice vibrations. Classical equipartition theory predicts that the mean-square atomic displacement is proportional to temperature. Extrapolating this behavior to absolute zero yields a hypothetical stationary lattice. The corresponding band gap is identified in this model as the bare band gap.

Through the **electron–phonon interaction**, lattice vibrations modify the energies of the conduction and valence bands and consequently the band gap. This modification is called band-gap renormalization. Quantum mechanics predicts a finite mean-square atomic displacement even at absolute zero, *a.k.a.*, **zero-point motion**. The resulting modification of the band gap at absolute zero is called **zero-point renormalization (ZPR)**. 

*Note that the electron–phonon interaction is also the primary reason the band gap decreases with increasing temperature in most semiconductors, with a generally smaller contribution from thermal expansion.*

At $T=0$

$$E_g(0)=E_g^{\mathrm{bare}}+\Delta E_g(0)$$

For Si, the zero-point renormalization $\Delta E_g(0)$ is −64 meV, corresponding to a reduction in the bare band gap of about 5%.

![Si band-gap renormalization](<files_for_docs/band gap renormalization.png>)

Curiously, this effect is not universally negative. In some semiconductors, such as PbS and PbSe, electron–phonon interactions can produce a positive zero-point band-gap renormalization.

At sufficiently high temperatures, the dashed line and the model curve converge because the quantum mechanical description approaches the classical limit.

<br>

### Indirect Band Gap vs. T

$$
\hbar\omega_{\mathrm{ind}}(T) = \hbar\omega_{\mathrm{ind}}(0) - \frac{\zeta T_D}{2}\left[\left\lbrace 1 + \left(\frac{2T}{T_D}\right)^{p}\right\rbrace ^{1/p} - 1\right]
$$



| Parameter | Value |
|---|---|
| $\hbar\omega_{\mathrm{ind}}(0)$ | 1.170 eV |
| $\zeta$ | 0.318 meV K $^{-1}$ |
| $p$ | 2.33 |
| $T_D$ | ≈ 402.5 K (derived, see below) |

The paper doesn't give $T_D$ directly. It comes from the quoted zero-point renormalization:

$$
-\frac{\zeta T_D}{2} = -64\ \mathrm{meV} \quad\Rightarrow\quad T_D = \frac{2 \times 64\ \mathrm{meV}}{0.318\ \mathrm{meV\ K^{-1}}} \approx 402.5\ \mathrm{K}
$$

Note that the derived value of $T_D$ (402.5 K) differs from the handbook Debye temperature for Si (645 K) because phonon modes contribute differently to band-gap renormalization than to heat capacity. It is therefore an effective characteristic temperature rather than the conventional Debye temperature.

### High-temperature asymptote

For $T \gg T_D$ the gap falls linearly:

$$
\hbar\omega_{\mathrm{ind}}(T) \approx \hbar\omega_{\mathrm{ind}}(0) + \frac{\zeta T_D}{2} - \zeta T
$$

Extrapolated back to $T = 0$, this line sits $\zeta T_D/2 = 64$ meV above $\hbar\omega_{\mathrm{ind}}(0)$. That difference is the magnitude of the zero-point renormalization. The plot shows this line as dashed.

### Band-edge wavelength

The right-hand axis of the gap vs. temperature plot converts the gap to wavelength. The second plot uses the same conversion and puts wavelength on the x-axis, so you can read off the temperature at which Si's band edge reaches a given wavelength:

$$
\lambda\ (\mathrm{nm}) = \frac{hc}{E} = \frac{1239.84}{E\ (\mathrm{eV})}
$$

## Pässler model

Cardona's Eq. (17) is not new in his paper. It is an empirical expression from earlier work, including a 1999 paper ([Ref. 3](#references)) in which Pässler used it to fit the band gaps of 22 semiconductors. In 2002, three years before Cardona's paper, Pässler derived a more general expression from a model of the phonon spectrum:

> R. Pässler, "Dispersion-related description of temperature dependencies of band gaps in semiconductors," *Phys. Rev. B* **66**, 085201 (2002), Eq. (23). [Ref. 2](#references)

![Si band gap vs. temperature, Pässler (2002)](files_for_docs/si_indirect_gap_paessler.png)

![Si temperature vs. band-edge wavelength, Pässler (2002)](files_for_docs/si_T_vs_bew_paessler.png)


In this model, the band-gap shift is a weighted sum over the phonon energy spectrum. Pässler describes that spectrum by its first two moments:

$$
\Theta = \frac{\langle\varepsilon\rangle}{k_B} \qquad\qquad \Delta = \frac{\sqrt{\langle\varepsilon^2\rangle - \langle\varepsilon\rangle^2}}{\langle\varepsilon\rangle}
$$

- $\Theta$ is the **average phonon temperature**: the center of gravity of the phonon spectrum, expressed as a temperature (Eq. 11).
- $\Delta$ is the **dispersion coefficient**: the relative width of the spectrum (Eq. 12). $\Delta = 0$ means all phonons have the same energy (a single Bose–Einstein oscillator); larger $\Delta$ means a broader spectrum.

The third parameter, $\alpha$, is the limiting slope $-dE/dT$ as $T \to \infty$ (Eq. 3), the counterpart of Cardona's $\zeta$.

### Band gap vs. T

$$
E(T) = E(0) - \alpha\Theta\left\lbrace\frac{1 - 3\Delta^2}{\exp(\Theta/T) - 1} + \frac{3\Delta^2}{2}\left[\left(1 + c_2 x^2 + c_3 x^3 + c_4 x^4 + x^6\right)^{1/6} - 1\right]\right\rbrace, \qquad x = \frac{2T}{\Theta}
$$

with coefficients (Eqs. 21–22)

$$
c_2 = \frac{\pi^2}{3(1 + \Delta^2)}, \qquad c_3 = \frac{3\Delta^2 - 1}{4}, \qquad c_4 = \frac{8}{3}
$$

The first term is a Bose–Einstein term and the second is a root term similar in form to Cardona's expression. Their weights depend on $\Delta$. When $\Delta \to 0$ the expression reduces to the Bose–Einstein model. Pässler shows that it is a good approximation for $0 \le \Delta \lesssim 3/4$, which covers every material he fitted.

| Parameter | Value (Si, Table I) |
|---|---|
| $E(0)$ | 1.170 eV (assumed, see below) |
| $\alpha$ | 0.323 meV K $^{-1}$ |
| $\Theta$ | 446 K |
| $\Delta$ | 0.51 |
| $\alpha\Theta/2$ | 72 meV |

Table I doesn't list $E(0)$. The paper says the fitted values match those of the earlier models to within about 0.1 meV, so the script uses Cardona's 1.170 eV. The two curves then differ only in their temperature dependence.

Pässler's Si fit uses data from 2 to 415 K, so above 415 K the curve is an extrapolation. Cardona's fit is likewise an extrapolation above about 300 K, where the Si data he shows end.

### High-temperature asymptote and wavelength

For $T \gg \Theta$, the expression approaches the same linear form as Cardona's, with $\zeta \to \alpha$ and $T_D \to \Theta$:

$$
E(T) \approx E(0) + \frac{\alpha\Theta}{2} - \alpha T
$$

So the zero-point renormalization in this model is $\alpha\Theta/2 = 72$ meV. The band-edge wavelength is calculated the same way as above.

As with Cardona's $T_D$, $\Theta$ (446 K) is an effective temperature for the band-gap shift, not the Debye temperature from heat capacity (645 K).

### Comparison

![Si band gap vs. T: Cardona vs. Pässler, with their difference in meV](files_for_docs/si_gap_comparison.png)

Over 0 to 1000 K, the two models agree to within 0.4 meV, even though their zero-point renormalizations differ by 8 meV (64 vs. 72 meV). The difference shows up only in where the dashed high-temperature asymptotes meet the $T = 0$ axis. Both fits match the measured $E(T)$, but they give different values for the zero-point renormalization, so $E(T)$ data by themselves pin it down only to within several meV. Cardona notes the underlying reason: the data stop well below $T_D$, so the high-temperature asymptote comes from the fitted expression, not from the measurements. An independent estimate from the isotope effect (how the gap shifts with isotopic mass) gives 60 ± 1 meV for Si, closer to Cardona's value.

## Other materials

`paessler_materials.py` applies Pässler's Eq. 23 to other semiconductors, using the parameters in his Table I. The table covers 21 group IV, III–V and II–VI materials. The script currently compares 11 of them: InSb, CdTe, Si, GaSb, InP, Ge, ZnTe, GaP, GaAs, GaN and AlN.

One limitation: Table I doesn't give $E(0)$, the band gap at 0 K, for any material. So the script can't plot absolute band gaps or band-edge wavelengths for the other materials. Instead it plots and saves the band-gap shift $E(T) - E(0)$ in meV, which needs only $\alpha$, $\Theta$ and $\Delta$, and puts every material on the same scale.

![Pässler materials comparison: band-gap shift vs. T](files_for_docs/paessler_gap_shift.png)

Each curve is solid over the temperature range of the data Pässler fitted for that material and dashed beyond it, where it is an extrapolation. These ranges vary widely, from 291 K for ZnTe to 1067 K for GaN.

### High-temperature slope

The slope of each curve, $-dE/dT$, rises from zero at $T = 0$ toward a limiting value at high temperature. That limit is $\alpha$: Pässler defines it as the slope as $T \to \infty$ (Eq. 3). It is the slope of the dashed high-temperature asymptote in the Si plots above, and the counterpart of Cardona's $\zeta$.

![Pässler materials comparison: band-gap slope vs. T](files_for_docs/paessler_slope.png)

The markers at the right edge show each material's $\alpha$. The curves approach them at very different rates, because the band-gap shift becomes a straight line only once $T$ is well above $\Theta$. For every material here, the slope reaches 90% of $\alpha$ at $T \approx \Theta$ and 95% at $T \approx 1.4\Theta$. So $\Theta$ sets the temperature scale: materials with a low $\Theta$ level off early, while those with a high $\Theta$ are still steepening at 1000 K.

| Material | $\Theta$ (K) | $\alpha$ (meV/K) | $-dE/dT$ at 300 K (meV/K) | Fraction of $\alpha$ at 300 K |
|---|---|---|---|---|
| CdTe | 104 | 0.308 | 0.304 | 99% |
| InSb | 155 | 0.254 | 0.248 | 98% |
| ZnTe | 170 | 0.468 | 0.454 | 97% |
| GaSb | 205 | 0.387 | 0.370 | 96% |
| GaAs | 252 | 0.477 | 0.446 | 93% |
| Ge | 253 | 0.413 | 0.385 | 93% |
| InP | 274 | 0.396 | 0.365 | 92% |
| GaP | 355 | 0.477 | 0.413 | 87% |
| Si | 446 | 0.323 | 0.262 | 81% |
| GaN | 586 | 0.614 | 0.441 | 72% |
| AlN | 770 | 0.910 | 0.539 | 59% |

Some consequences:

- **$\alpha$ is a poor guide to the slope at room temperature for materials with a high $\Theta$.** AlN's slope at 300 K is only 59% of its $\alpha$, and the ranking can change: GaN has a much larger $\alpha$ than GaAs (0.614 vs. 0.477 meV/K), yet GaAs has the slightly steeper slope at 300 K (0.446 vs. 0.441 meV/K).
- **The curves cross.** CdTe has the steepest slope of these materials below about 50 K, although its $\alpha$ is one of the smallest. AlN, with by far the largest $\alpha$, has the shallowest slope below 100 K.
- **A high $\Theta$ also means a large zero-point renormalization**, since $\alpha\Theta/2$ grows with both parameters: 180 meV for GaN and 350 meV for AlN, against 16 meV for CdTe. The script's "Zero-point renormalization" tab compares these values.

Pässler marks some Table I values as uncertain by putting them in parentheses. Of the materials here, all of AlN's values and InSb's $\Delta$ are uncertain, and the script labels both "(uncertain)". AlN's data also stop at 298 K, so most of its curve, including its large $\alpha$, is an extrapolation.

## Repository contents

| Path | Contents |
| --- | --- |
| `si_indirect_gap.py` | Si band gap vs. T: Cardona and Pässler models, and their comparison |
| `paessler_materials.py` | Pässler model for other materials from his Table I: plots and CSV output |
| `aux_functions/add_plot_tab.py` | `TabbedPlotWindow`, the Qt window that shows each plot in its own tab |
| `aux_functions/paessler.py` | Pässler's Eq. 23 as a function, shared by both scripts |
| `files_for_docs/` | Fixed copies of the figures shown in this README. The scripts don't overwrite them. |
| `requirements.txt` | Python packages needed to run the scripts |
| `style.css` | Stylesheet for the HTML version of this README |
| `README.html` | Stand-alone HTML version of this README, built with pandoc (see below) |

## Usage

### Requirements

- Python 3.10 or later. The scripts were developed with Python 3.14; the package versions in `requirements.txt` need at least 3.10.
- The packages in `requirements.txt`: numpy, matplotlib, PySide6 (for the plot window) and addcopyfighandler (copies the current figure to the clipboard with Ctrl+C).
- [pandoc](https://pandoc.org/installing.html), only if you want to rebuild `README.html`. It is installed separately, not with pip, and the scripts don't need it.

### Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

There are two scripts. Each opens a window with one tab per plot and saves its outputs to the folder it is run from.

### Si: Cardona vs. Pässler

```powershell
python si_indirect_gap.py
```

| Tab | Plot | Saved as |
| --- | --- | --- |
| Cardona: gap vs. T | Indirect gap vs. temperature (Cardona Eq. 17), with band-edge wavelength on the right axis | `si_indirect_gap_cardona.png` |
| Cardona: T vs. wavelength | Temperature vs. band-edge wavelength (Cardona Eq. 17), with gap energy on the top axis | `si_T_vs_bew_cardona.png` |
| Pässler: gap vs. T | Same as above, using Pässler Eq. 23 | `si_indirect_gap_paessler.png` |
| Pässler: T vs. wavelength | Same as above, using Pässler Eq. 23 | `si_T_vs_bew_paessler.png` |
| Comparison | Both models overlaid, with their difference in meV below | `si_gap_comparison.png` |

### Other materials: Pässler model

```powershell
python paessler_materials.py
```

| Tab | Contents | Saved as |
| --- | --- | --- |
| Band gap shift vs. T | $E(T) - E(0)$ for each material, solid over the fitted data range and dashed beyond it | `paessler_gap_shift.png` |
| Slope vs. T | $-dE/dT$ for each material, with $\alpha$ marked at the right edge | `paessler_slope.png` |
| Zero-point renormalization | Bar chart of $\alpha\Theta/2$ for each material, largest first | `paessler_zpr.png` |
| Parameters | Text table of the Table I values for each material, with notes on uncertain values | (not saved) |

It also writes two CSV files for further analysis, for example in Excel or with pandas:

| File | Contents |
| --- | --- |
| `paessler_parameters.csv` | One row per material: references, fitted temperature range, $\alpha$, $\Theta$, $\Delta$, zero-point renormalization, and whether Pässler marks the values as uncertain |
| `paessler_gap_shift.csv` | `T_K` from 0 to 1000 K in 1 K steps, then one column of $E(T) - E(0)$ in meV per material, e.g. `Si_dE_meV` |

To compare different materials, edit the `SELECTED` list near the top of the script. Any material in Table I works. Colors are assigned in list order, so add new materials at the end to keep the existing colors. With more than 10 materials, the script switches to a 20-color palette and every color changes.

### Building README.html

`README.html` is a stand-alone copy of this README, with the figures embedded and the equations rendered by MathJax. It doesn't update itself: rebuild it with pandoc after editing `README.md`.

```powershell
pandoc README.md -o README.html --embed-resources --standalone --math-method=mathjax:"https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js" -c style.css --metadata title="Semiconductor Band Gaps vs. Temperature"
```

## References

1. M. Cardona, "Electron–phonon interaction in tetrahedral semiconductors," *Solid State Commun.* **133**, 3–18 (2005). [doi:10.1016/j.ssc.2004.10.028](https://doi.org/10.1016/j.ssc.2004.10.028). Free preprint: [arXiv:cond-mat/0410194](https://arxiv.org/abs/cond-mat/0410194).
2. R. Pässler, "Dispersion-related description of temperature dependencies of band gaps in semiconductors," *Phys. Rev. B* **66**, 085201 (2002). [doi:10.1103/PhysRevB.66.085201](https://doi.org/10.1103/PhysRevB.66.085201).
3. R. Pässler, *Phys. Status Solidi B* **216**, 975 (1999). The empirical expression used as Cardona's Eq. (17), fitted to 22 semiconductors; cited as Ref. 70 in [1].

The papers themselves are not included in this repository because they are copyrighted. Use the links above to get them.

## License

The code in this repository is released under the MIT License. See [LICENSE](LICENSE).
