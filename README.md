<!--
Create a stand-alone html file. 

Note that this requires pandoc, which is installed separately (i.e., not a Python package): https://pandoc.org/installing.html

pandoc README.md -o README.html --embed-resources --standalone --math-method=mathjax:"https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js" -c style.css --metadata title="Si Band Gap README"

-->

# Temperature dependence of the Si indirect band gap

`si_indirect_gap.py` plots the indirect band gap of silicon vs. temperature, using the empirical fit from

> M. Cardona, "Electron–phonon interaction in tetrahedral semiconductors," *Solid State Commun.* **133**, 3–18 (2005), Eq. (17).

![Si indirect gap vs. temperature, with the high-T asymptote and band-edge wavelength axis](files_for_docs/si_indirect_gap.png)

![Si temperature vs. indirect band-edge wavelength](files_for_docs/si_T_vs_bew.png)

In the graph of band gap vs. temperature, the dashed line represents the high-temperature asymptote which corresponds to the classical limit of lattice vibrations. Classical equipartition theory predicts that the mean-square atomic displacement is proportional to temperature. Extrapolating this behavior to absolute zero yields a hypothetical stationary lattice. The corresponding band gap is identified in this model as the bare band gap.

Through the **electron–phonon interaction**, lattice vibrations modify the energies of the conduction and valence bands and consequently the band gap. This modification is called band gap renormalization. Quantum mechanics predicts a finite mean-square atomic displacement even at absolute zero, *a.k.a.*, **zero-point motion**. The resulting modification of the band gap at absolute zero is called **zero-point renormalization (ZPR)**. 

*Note that the electron–phonon interaction is also the primary reason the band gap decreases with increasing temperature in most semiconductors, with a generally smaller contribution from thermal expansion.*

At $T=0$

$$E_g(0)=E_g^{\mathrm{bare}}+\Delta E_g(0)$$

For Si, the zero-point renormalization $\Delta E_g(0)$ is −64 meV, corresponding to a reduction in the bare band gap of about 5%.

![Si band gap renormalization](<files_for_docs/band gap renormalization.png>)

Curiously, this effect is not universally negative. In some semiconductors, such as PbS and PbSe, electron–phonon interactions can produce a positive zero-point band gap renormalization.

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
-\frac{\zeta T_D}{2} = -64\ \mathrm{meV} \quad\Rightarrow\quad T_D = \frac{2 \times 64\ \mathrm{meV}}{0.318\ \mathrm{meV\,K^{-1}}} \approx 402.5\ \mathrm{K}
$$

Note that the derived value of $T_D$ (402.5 K) differs from the handbook Debye temperature for Si (645 K) because phonon modes contribute differently to band gap renormalization than to heat capacity. It is therefore an effective characteristic temperature rather than the conventional Debye temperature.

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

## Usage

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python si_indirect_gap.py
```

The script opens a window with two tabs and saves each plot as a PNG:

| Tab | Plot | Saved as |
| --- | --- | --- |
| Gap vs. T | Indirect gap vs. temperature, with band-edge wavelength on the right axis | `si_indirect_gap.png` |
| T vs. wavelength | Temperature vs. band-edge wavelength, with gap energy on the top axis | `si_T_vs_bew.png` |
