# oddp

The current manuscript is [main.tex](main.tex). Its sections live in `sec/`.

Its LaTeX infrastructure follows the layout in `template/`:

- `aux/packages.tex` loads package dependencies.
- `aux/style.tex` configures bibliography, links, references, and layout.
- `aux/usualcmds.tex` contains reusable mathematical commands and environments.
- `aux/commands.tex` contains commands specific to this manuscript.
- `aux/usualpapers.bib` and `aux/bibliography.bib` contain shared and
  manuscript-specific references, respectively.

Compile the current manuscript from the repository root with
`latexmk -pdf main.tex`.

The previous manuscript is self-contained in `old/`. Compile it from that
directory with `latexmk -pdf oddp.tex`.

Start with [the rewrite orientation](notes/orientation.md) for the current
mathematical route, next milestones, and an assessment of the older notes.
Conceptual and editorial material lives in `notes/`. The `latexdiff/`
directory contains comparison tooling and snapshots.
