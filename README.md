<!--
Create a stand-alone html file. 

Note that this requires pandoc, which is installed separately (i.e., not a Python package): https://pandoc.org/installing.html

pandoc README.md -o README.html --embed-resources --standalone --math-method=mathjax:"https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js" -c style.css --metadata title="Si Band Gap README"

-->

# Temperature dependence of the Si indirect band gap

`si_indirect_gap.py` plots the indirect band gap of silicon against temperature, using the empirical fit from

> M. Cardona, "Electron–phonon interaction in tetrahedral semiconductors," *Solid State Commun.* **133**, 3–18 (2005), Eq. (17).

![Si indirect gap vs. temperature, with the high-T asymptote and band-edge wavelength axis](files_for_docs/si_indirect_gap.png)

![Si temperature vs. indirect band-edge wavelength](files_for_docs/si_T_vs_bew.png)

<br>

## Indirect Band Gap vs. T

$$
\hbar\omega_{\mathrm{ind}}(T) = \hbar\omega_{\mathrm{ind}}(0) - \frac{\zeta T_D}{2}\left[\left\{1 + \left(\frac{2T}{T_D}\right)^{p}\right\}^{1/p} - 1\right]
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

## High-temperature asymptote

For $T \gg T_D$ the gap falls linearly:

$$
\hbar\omega_{\mathrm{ind}}(T) \approx \hbar\omega_{\mathrm{ind}}(0) + \frac{\zeta T_D}{2} - \zeta T
$$

Extended back to $T = 0$, this line sits $\zeta T_D/2 = 64$ meV above $\hbar\omega_{\mathrm{ind}}(0)$. That difference is the zero-point renormalization. The plot shows this line dashed.

## Band-edge wavelength

The plot's right-hand axis converts the gap to wavelength:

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

The script shows the plot and saves it as `si_indirect_gap.png`.
