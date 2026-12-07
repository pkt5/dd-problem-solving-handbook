# Contributing

## Workflow

1. If you are a collaborator, create a branch. Otherwise, fork the repository.
2. Edit the relevant `chapters/*.tex` file.
3. Open a pull request. CI must build cleanly, and you can download the built PDF from the run's artifacts to check the layout.
4. Keep each pull request to one topic or chapter so reviews and merges stay simple.

Do not commit PDFs or build files; `.gitignore` already excludes them.

## Style rules (the book is printed in black and white)

- **No colour anywhere.** Use bold, underline, italics, frames and line styles instead.
- Use the box environments defined in `main.tex`:

| Environment | Use for | Look |
|---|---|---|
| `\begin{procbox}{title}` | Step-by-step procedure (use the `steps` list inside) | solid frame |
| `\begin{trapbox}` | Edge cases and traps | dashed frame |
| `\begin{shortbox}` | Shortcuts | thick left bar |
| `\begin{formbox}{title}` | Formulas and rules | double rule |
| `\begin{instrbox}{title}` | How to approach a question type | heavy frame |
| `\begin{example}{title}` | Worked example (numbered automatically) | thin frame |

- Every worked example ends with `\ans{...}`.
- Other macros:
  - `\kw{term}`: bold term that is also added to the index.
  - `\nb`: a bold, underlined "Note:".
  - `\why{...}`: an italic justification.
  - `\kmapfour{corner}{row00}{row01}{row11}{row10}{caption}`: a K-map.
- Draw diagrams with `circuitikz` or TikZ in black line art only, without fills.
- Verilog goes in `lstlisting` blocks; the black-and-white style is set globally.

## Index

- Add `\index{term}` next to the text it refers to. Use `\index{Verilog!operators}` for a sub-entry.
- `python autoindex.py` adds keyword index entries (lines ending in `%AUTO`) under headings. It is safe to rerun because it replaces its own old lines.
- `mkind.py` merges entries that differ only in case. Keep entry names lowercase unless they are proper nouns.

## Correctness

Check every numerical answer. Where possible, check it by brute force (a truth table, simulation or a short script). Say in the pull request how you checked it.
