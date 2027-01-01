# A Worked Control for Tier C1 — Version 3

**One Positive and Ten Negative Controls for Lattice Monte Carlo Codes**

Roger Cooperman (ORCID [0009-0009-5011-2135](https://orcid.org/0009-0009-5011-2135)) and A.E. Petrunina V.V. (ORCID [0009-0002-4595-736X](https://orcid.org/0009-0002-4595-736X)), XISOSIS, Vienna, 31 December 2026.

## Publication identifiers

- GitHub: **[GITHUB PLACEHOLDER]**
- DOI: **[DOI PLACEHOLDER]**
- Licence: **MIT** — Copyright (c) 2026 Roger Cooperman and A.E. Petrunina V.V.

## Status: draft for author review

This version addresses the critical review of the Tier C1 benchmark protocol. It specifies ten negative controls, including N7–N10, a joint statistical calibration design, exact structural audits, and a reproducibility contract. The manuscript distinguishes earlier reported measurements from new analytical verification and proposed simulations.

**The full Version 3 Monte Carlo driver, joint calibration, hold-out validation and independent execution have not been completed.** The checker in this package performs deterministic analytical and reference-geometry checks only; its PASS result is not a full L2 validation verdict. No new empirical benchmark results or Version 3 DOI are claimed.

## Files

| File | Purpose |
| --- | --- |
| `control_supplement_v3.pdf` | Formatted 15-page Version 3 manuscript (black-and-gold design; full MIT License appendix) |
| `control_supplement_v3.tex` | Editable, self-contained LaTeX source |
| `c1_v3_analytic_checks.py` | Deterministic analytical checker (standard-library Python) |
| `c1_v3_analytic_results.json` | Saved output from the checker |
| `LICENSE` | Full MIT License |
| `SHA256SUMS` | SHA-256 integrity manifest for this archive's substantive files |
| `.gitignore` | Excludes generated LaTeX auxiliary files and Python caches |

## Reproduce the analytical checks

Use Python 3.8 or later; there are no external Python dependencies.

```sh
python3 c1_v3_analytic_checks.py > reproduced_analytic_results.json
```

The script must complete successfully and report `"result": "PASS"`. The expected exact checks cover 4,096 configurations, 49,152 local action differences and 36,864 gauge transformations, including N9/N10 mutation witnesses. It also recomputes the numerical targets, checks N7/N8 exact alternative laws and numerically propagates the reference plaquette dynamics through 1,000 warm-up sweeps. Floating-point results may vary slightly by platform.

Run the checker without Python's `-O` optimisation flag, which disables assertions.

## Build the manuscript

Install a standard LaTeX distribution with the packages imported by the source: `geometry`, `amsmath`, `amssymb`, `booktabs`, `array`, `tabularx`, `xcolor`, `fancyhdr`, and `hyperref`. Then run:

```sh
pdflatex -interaction=nonstopmode -halt-on-error control_supplement_v3.tex
pdflatex -interaction=nonstopmode -halt-on-error control_supplement_v3.tex
```

Alternatively, use Tectonic:

```sh
tectonic control_supplement_v3.tex
```

The supplied PDF is the reviewed manuscript; rebuilding may produce different PDF bytes because of metadata, fonts or the TeX engine.

## Verify archive integrity

On systems with GNU `sha256sum`:

```sh
sha256sum -c SHA256SUMS
```

Run this before rebuilding the PDF or modifying files. These digests check archive integrity; they are not a pre-registration timestamp or an experimental settings manifest.

## Citation and licensing

The Version 3 manuscript and its accompanying files are released under the MIT License. See the accompanying LICENSE file for the full licence text; the PDF includes the same text in its appendix. Copyright (c) 2026 Roger Cooperman and A.E. Petrunina V.V.

GitHub: [GITHUB PLACEHOLDER]

DOI: [DOI PLACEHOLDER]

Replace these placeholders with the actual Version 3 repository URL and DOI after assignment. Update the publication metadata in the LaTeX source, the Python checker, and the README. Then rebuild the PDF, rerun the checker to update the JSON results, and regenerate SHA256SUMS. The prior DOI strings in the cited references refer to earlier publications and should not be replaced.

The manuscript retains the evidence limitations of the supplied Version 3 draft; this restyling does not establish a new empirical validation result.
