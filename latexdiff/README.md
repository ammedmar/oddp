In a terminal navigate to this directory and include in each of the subdirectories the project states to compare. Then run

latexdiff --flatten old/project_name.tex new/project_name.tex > diff.tex

The option flatten is used if multiple files are used.
Finally, compile diff.tex.