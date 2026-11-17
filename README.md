# oddp

The current manuscript is [main.tex](main.tex). On the `recursive` branch it loads only the five files in `sec/mvp/`; the other files in `sec/` are earlier attempts and are not part of it.

**On the `recursive` branch, start with [recursive_branch.md](recursive_branch.md)**: status, the files that `main.tex` actually loads, and the decisions still needed.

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
