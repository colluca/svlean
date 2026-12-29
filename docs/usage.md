# Usage

## Installation

Install SVLean from [PyPI](https://pypi.org/project/svlean/), and build its Lean library once, with Lake from [elan](https://github.com/leanprover/elan):

```sh
pip install svlean
(cd "$(svlean lean-path)" && lake build)   # SVLean.Core and ASIClib
```

To work on SVLean itself, install it from its repository with [uv](https://docs.astral.sh/uv/), which uses the dependencies locked in [`uv.lock`](../uv.lock):

```sh
uv sync --extra test             # in the root of the repository, creates .venv
source .venv/bin/activate
(cd lean && lake build)
```

## Translating a design

```sh
# Translate a top module and everything it instantiates
svlean translate --flist build/formal.flist -D SYNTHESIS --top cc_binary_to_gray --out out/

# Translate a harness together with its proof objectives (as pulp-formal does)
svlean translate --flist sources.f -D SYNTHESIS --objectives objectives.json --out out/

svlean lean-path                            # the path where the Lean SVLean.Core library is installed
```

`--objectives` takes an _objectives_ file as described in the [Verification](verification.md#the-objectives-file) page, and translates the top module of each
objective. It cannot be combined with `--top`. With `--top`, SVLean translates the modules
only: it lists their concurrent properties without translating them into a Lean proposition.

The output directory holds:

- `Gen/<module|package>.lean` for each translated module or package;
- `ir/<module|package>.json`, the module or package as parsed, before lowering,
  with its parameters left as names (for inspection; nothing reads it back);
- `sourcemap.json`: for each generated Lean definition, the SystemVerilog location it was
  translated from (for tracing a Lean goal back to the RTL; nothing reads it back);
- `manifest.json`: the inputs and their SHA-256, the hash of the semantics and the toolchain,
  modules, parameters, properties, obligations, objectives and the hashes of the outputs;
- `diagnostics.json` (see [`diagnostics.py`](api/diagnostics.md)).

A failed translation writes only the diagnostics, with the location of the first construct it
cannot translate, and exits with 1.
