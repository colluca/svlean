# SVLean

SVLean is an open-source framework for formalizing and verifying parameterized SystemVerilog hardware in Lean 4.
It keeps the parameters of a design symbolic, so a single proof covers every legal configuration, rather than one elaborated instance.

The following table gives an overview of the contents of this documentation:

| Page | What it describes |
|---|---|
| [Usage](usage.md) | Installing SVLean, and running a translation from the command line |
| [Translation](translation.md) | How a SystemVerilog module becomes a Lean program, worked through an example |
| [Verification](verification.md) | How SystemVerilog assumptions and assertions are turned into a Lean proposition |
| [Supported subset](subset.md) | The currently supported subset of SystemVerilog constructs |
| [Architecture](architecture.md) | How SVLean is built |
| [Tests](tests.md) | The unit, regression and validation tests, and how to run them |
| [Documentation](documentation.md) | How this site is built |
| Reference | The API of each Python module, generated from its docstrings |
