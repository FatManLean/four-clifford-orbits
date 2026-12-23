# Four Clifford orbits suffice for exact projective 3-designs

**Research draft 1 · 14 December 2026 · FatManLean**

[Read the eight-page paper](Four-Clifford-Orbits.pdf) · [LaTeX source](Four-Clifford-Orbits.tex) · [Verification output](checks.txt)

How many starting states are needed to reproduce the measurement statistics of up to three identical copies of a random pure state? This manuscript proposes a weighted construction using at most four starting states. After choosing a starting state, sample a uniform Clifford operation and apply it to that state. All three copies use the same resulting state.

The motivating question appears in Zhu, Mao and Yi, [*Third moments of qudit Clifford orbits and 3-designs based on magic orbits*](https://arxiv.org/abs/2410.13575v1), Section X C, immediately after equation (224) on pages 41–42 of the preprint.

**Later results.** For prime local dimension at least five, later drafts in this project reduce four orbits to one for two or more systems ([Multi-Qudit-Clifford-Orbit-Designs](https://github.com/FatManLean/Multi-Qudit-Clifford-Orbit-Designs)) and for one system with p ≡ 2 (mod 3) ([Single-Clifford-Orbit-3-Designs](https://github.com/FatManLean/Single-Clifford-Orbit-3-Designs)). For one system with p ≡ 1 (mod 3), single orbits are certified for every such prime through 1297. The four-orbit bound is still this project's best general bound there from p = 1303.

## Main claims

- **Pages 2–3.** For any positive number of systems with prime local dimension at least five, at most four Clifford orbits suffice. The bound concerns the number of orbits. Each orbit can contain many states.
- **Page 4.** A construction with ninth roots of unity gives two orbits for two or more qutrits.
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

FatManLean directed the project. ChatGPT generated the mathematical arguments, manuscript and code. This draft is open for independent review. It has not been peer reviewed or formally verified. No claim of historical priority is made.

Corrections and references to related constructions are welcome through GitHub Issues. Please identify the page and equation or the script and failing check.

## License

Code: [MIT](LICENSE-MIT). Recorded output: CC BY 4.0. See [LICENSE](LICENSE) for scope. The manuscript is not covered by these licenses.
