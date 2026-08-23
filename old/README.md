# Previous manuscript

This directory preserves the previous paper under its original driver name,
`oddp.tex`.

Compile it from this directory:

```text
latexmk -pdf oddp.tex
```

Its historical sections and figures live in `sec/` and `tables/`. Its frozen
packages, commands, style, and bibliography live in `aux/`, so changes to the
current manuscript's infrastructure do not affect this archive.
