# SVLean

[![ci](https://github.com/colluca/svlean/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/colluca/svlean/actions/workflows/ci.yml)

SVLean is an open-source framework for formalizing and verifying parameterized SystemVerilog hardware in Lean 4.
It keeps the parameters of a design symbolic, so a single proof covers every legal configuration, rather than one elaborated instance.

It has two main components:

- `svlean`, a command-line tool that translates SystemVerilog into Lean.
- `SVLean.Core`, a Lean library that defines the semantics of the supported SystemVerilog subset.

`svlean` is integrated into [pulp-formal](https://github.com/colluca/pulp-formal), where it is used to verify IPs against their spec for all legal values of their parameters at once.

## Getting started

To get started, check out the [documentation](https://colluca.github.io/svlean/) or follow the pulp-formal [tutorial](https://colluca.github.io/pulp-formal/tutorial).

## Status

SVLean is under development: it has no releases yet, and anything may change.
It translates a [subset of SystemVerilog](https://colluca.github.io/svlean/subset/), and rejects everything else.
The translator itself is not verified, but [tested](https://colluca.github.io/svlean/tests/) against other tools.

## License

SVLean is released under the [Apache License 2.0](https://github.com/colluca/svlean/blob/main/LICENSE).
The IPs in `tests/fixtures/cc_binary_to_gray` and `tests/fixtures/cc_lzc` are from [common_cells](https://github.com/pulp-platform/common_cells), under the [Solderpad Hardware License 0.51](https://github.com/colluca/svlean/blob/main/tests/fixtures/cc_binary_to_gray/LICENSE).
