# DD Problem-Solving Handbook

A black-and-white, print-ready problem-solving handbook for **Digital Design (CS F215)**. It covers the full syllabus: step-by-step procedures, circuit diagrams, formulas, shortcuts, edge cases, a strategy for unfamiliar problems, worked examples and an index.

**Download the latest PDF:** [Releases → latest](../../releases/tag/latest). CI rebuilds it on every push to `main`.

## Contents

| File | Chapter |
|---|---|
| `chapters/00_front.tex` | Title page, box legend, question-type locator |
| `chapters/01_strategy.tex` | Approaching unfamiliar problems |
| `chapters/02_numbers.tex` | Number systems, complements, overflow, codes, BCD arithmetic |
| `chapters/03_boolean.tex` | Boolean algebra, canonical forms, K-maps, NAND/NOR |
| `chapters/04_qm.tex` | Quine–McCluskey, Petrick's method |
| `chapters/05_combinational.tex` | Adders, comparators, decoders, MUX implementation, cost and delay |
| `chapters/06_sequential.tex` | Flip-flops, analysis, design, sequence detectors, state reduction |
| `chapters/07_timing.tex` | Timing, setup and hold, maximum clock frequency |
| `chapters/08_counters.tex` | Ripple and synchronous counters, ring and Johnson counters, dividers |
| `chapters/09_registers.tex` | Shift registers, serial adder |
| `chapters/10_verilog.tex` | Verilog semantics (conceptual) |
| `chapters/11_pld.tex` | PLA, PAL, ROM |
| `chapters/12_multiplication.tex` | Shift-add and Booth multiplication |
| `chapters/13_asm.tex` | ASM charts, control design |
| `chapters/14_families.tex` | Logic families: TTL, DTL, CMOS, fan-out, open collector |
| `chapters/15_casestudies.tex` | Mixed case studies, final checklist |
| `chapters/16_formulas.tex` | Formula appendix |

## Building locally

You need [Tectonic](https://tectonic-typesetting.github.io/) and Python 3. On Windows, run the build from Git Bash.

```sh
sh build.sh
```

If `tectonic` is not on your PATH, put its full path in a file named `.tectonic-path` (this file is git-ignored) or set the `TECTONIC` environment variable. The build compiles twice: `mkind.py` generates the index between the two passes.

If you can't build locally, open a pull request anyway. CI builds the PDF and attaches it to the run under **Artifacts → handbook-pdf**.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the style rules.
