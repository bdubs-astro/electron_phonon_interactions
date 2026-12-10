<!--
Create a stand-alone html file. 

Note that this requires pandoc, which is installed separately (i.e., not a Python package): https://pandoc.org/installing.html

pandoc README.md -o README.html --embed-resources --standalone --math-method=mathjax:"https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js" -c style.css --metadata title="Si Band Gap README"

-->

# Temperature dependence of the Si indirect band gap

`si_indirect_gap.py` plots the indirect band gap of silicon vs. temperature, using the empirical fit from

> M. Cardona, "Electron–phonon interaction in tetrahedral semiconductors," *Solid State Commun.* **133**, 3–18 (2005), Eq. (17).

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

## Indirect Band Gap vs. T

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

## High-temperature asymptote

For $T \gg T_D$ the gap falls linearly:

$$
\hbar\omega_{\mathrm{ind}}(T) \approx \hbar\omega_{\mathrm{ind}}(0) + \frac{\zeta T_D}{2} - \zeta T
$$

Extrapolated back to $T = 0$, this line sits $\zeta T_D/2 = 64$ meV above $\hbar\omega_{\mathrm{ind}}(0)$. That difference is the magnitude of the zero-point renormalization. The plot shows this line as dashed.

## Band-edge wavelength

The right-hand axis of the gap vs. temperature plot converts the gap to wavelength. The second plot uses the same conversion and puts wavelength on the x-axis, so you can read off the temperature at which Si's band edge reaches a given wavelength:

$$
\lambda\ (\mathrm{nm}) = \frac{hc}{E} = \frac{1239.84}{E\ (\mathrm{eV})}
$$

## Pässler model

Cardona's Eq. (17) is not new in his paper. It is an empirical expression from earlier work, including a 1999 paper in which Pässler used it to fit the band gaps of 22 semiconductors. In 2002, three years before Cardona's paper, Pässler derived a more general expression from a model of the phonon spectrum:

> R. Pässler, "Dispersion-related description of temperature dependencies of band gaps in semiconductors," *Phys. Rev. B* **66**, 085201 (2002), Eq. (23).

![Si band gap vs. temperature, Pässler (2002)](files_for_docs/si_indirect_gap_paessler.png)

![Si temperature vs. band-edge wavelength, Pässler (2002)](files_for_docs/si_T_vs_bew_paessler.png)


In this model, the band-gap shift is a weighted sum over the phonon energy spectrum. Pässler describes that spectrum by its first two moments:

$$
\Theta = \frac{\langle\varepsilon\rangle}{k_B} \qquad\qquad \Delta = \frac{\sqrt{\langle\varepsilon^2\rangle - \langle\varepsilon\rangle^2}}{\langle\varepsilon\rangle}
$$

- $\Theta$ is the **average phonon temperature**: the centre of gravity of the phonon spectrum, expressed as a temperature (Eq. 11).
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

## Usage

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python si_indirect_gap.py
```

The script opens a window with five tabs and saves each plot as a PNG:

| Tab | Plot | Saved as |
| --- | --- | --- |
| Cardona: gap vs. T | Indirect gap vs. temperature (Cardona Eq. 17), with band-edge wavelength on the right axis | `si_indirect_gap_cardona.png` |
| Cardona: T vs. wavelength | Temperature vs. band-edge wavelength (Cardona Eq. 17), with gap energy on the top axis | `si_T_vs_bew_cardona.png` |
| Pässler: gap vs. T | Same as above, using Pässler Eq. 23 | `si_indirect_gap_paessler.png` |
| Pässler: T vs. wavelength | Same as above, using Pässler Eq. 23 | `si_T_vs_bew_paessler.png` |
| Comparison | Both models overlaid, with their difference in meV below | `si_gap_comparison.png` |
