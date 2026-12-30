# Four Clifford orbits suffice for exact projective 3-designs

**Research draft 2 · 22 December 2026 · FatManLean** (draft 1: 14 December 2026)

[Read the eight-page paper](Four-Clifford-Orbits.pdf) · [LaTeX source](Four-Clifford-Orbits.tex) · [Verification output](checks.txt)

How many starting states are needed to reproduce the measurement statistics of up to three identical copies of a random pure state? This manuscript proposes a weighted construction using at most four starting states. After choosing a starting state, sample a uniform Clifford operation and apply it to that state. All three copies use the same resulting state.

The motivating question appears in Zhu, Mao and Yi, [*Third moments of qudit Clifford orbits and 3-designs based on magic orbits*](https://arxiv.org/abs/2410.13575v1), Section X C, immediately after equation (224) on pages 41–42 of the preprint.

**Prior and later results.** The four-orbit bound was also stated in [Zenodo record 24959106](https://zenodo.org/records/24959106), dated 8 December 2026. Zenodo removed that record on 18 December 2026 (stated reason: spam), and only its abstract was seen for this comparison. At p = 3 one orbit is already known to suffice for every n. For p ≥ 5, later drafts in this project reduce four orbits to one for n ≥ 2 ([Multi-Qudit-Clifford-Orbit-Designs](https://github.com/FatManLean/Multi-Qudit-Clifford-Orbit-Designs)), and for n = 1 with p ≡ 2 (mod 3) ([Single-Clifford-Orbit-3-Designs](https://github.com/FatManLean/Single-Clifford-Orbit-3-Designs)). For n = 1 with p ≡ 1 (mod 3), one orbit is certified through p = 5011, and three orbits suffice for every such prime ([PhaseDesigns.pdf](https://github.com/FatManLean/Single-Clifford-Orbit-3-Designs/blob/main/PhaseDesigns.pdf), Theorem 1). The first open one-orbit case is p = 5023.

## Main claims

- **Pages 2–3.** For any positive number of systems with prime local dimension at least five, at most four Clifford orbits suffice. The bound concerns the number of orbits. Each orbit can contain many states.
- **Page 4.** A construction with ninth roots of unity gives two orbits for two or more qutrits. This does not improve the known count of one.
- **Pages 5–7.** Two orbits suffice in additional cases. For two five-level systems, the draft gives weights of 16/27 and 11/27 on two cubic orbits, both at stabilizer purity 49/625.

The argument concerns weighted complex projective 3-designs. It does not establish the minimum possible number of orbits or a global bound on stabilizer entropy.

## Reproduce the checks

Run these commands from the repository root with Python 3.9 or later. Both scripts use only the standard library. Leave assertions enabled.

```sh
python3 -I check_design.py
python3 -I check_phases.py
```

[check_design.py](check_design.py) tests 124 third-moment identities in dimensions 5, 7, 9, 11, 13, 25, 27 and 49. It also checks the two explicit trace identities on page 7. Increasing the stabilizer weight by 1/100 and reducing the other weight accordingly changes all 76 nonpermutation tests, as expected.

[check_phases.py](check_phases.py) checks the symmetric projection formula, the mixing weights, separation of unordered triples and the characteristic-three lift.

[checks.txt](checks.txt) records the output of both commands in order under Python 3.12.16. The finite checks support review of the proof. They cannot establish the result in every dimension.

To check file integrity on a system with GNU coreutils, run `sha256sum -c SHA256SUMS.txt` on the original files. The [manifest](SHA256SUMS.txt) covers the eight other files, including the supplied PDF. A locally rebuilt PDF may have different metadata.

To compile the paper, run `pdflatex Four-Clifford-Orbits.tex` twice with Latin Modern and the LaTeX packages listed at the top of the source installed.

## Authorship and review

FatManLean directed the project. ChatGPT generated the mathematical arguments, manuscript and code. Claude revised the citations and comparisons in draft 2. This draft is open for independent review. It has not been peer reviewed or formally verified. No claim of historical priority is made.

Corrections and references to related constructions are welcome through GitHub Issues. Please identify the page and equation or the script and failing check.

## License

Everything in this repository, including the papers, notes, data and code, is licensed under [CC BY 4.0](LICENSE) (Creative Commons Attribution 4.0 International). Anyone may share, adapt and build on it for any purpose, with credit. Suggested attribution: FatManLean (2026), four-clifford-orbits, https://github.com/FatManLean/four-clifford-orbits, CC BY 4.0.
