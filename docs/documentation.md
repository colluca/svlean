# Documentation

This site is deployed to <https://colluca.github.io/sv2lean/> by CI, from the `main` branch.
It is built by [MkDocs](https://www.mkdocs.org/) from [`mkdocs.yml`](../mkdocs.yml): the pages in
`docs/`, and the reference of the Python package, generated from its docstrings by mkdocstrings
(which reads the sources without importing them).

```sh
uv run --extra docs mkdocs serve   # at http://127.0.0.1:8000
make sv2lean_docs                  # or a static build, to build/sv2lean_docs
```

- **Links to files outside `docs/`** are written relative to the page, like any link, and go to the files on GitHub, on the `main` branch.
  See [`mkdocs_hooks.py`](../mkdocs_hooks.py).
- **Links to a module** of the package go to its reference page, `api/<module>.md`, e.g.
  [`lower.py`](api/lower.md).
- **Inline SystemVerilog** is highlighted when prefixed with `#!sv`, e.g. `#!sv a[W-1:0]` is
  written `` `#!sv a[W-1:0]` ``.
