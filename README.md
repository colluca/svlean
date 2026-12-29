# SVLean

[![ci](https://github.com/colluca/svlean/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/colluca/svlean/actions/workflows/ci.yml)

SVLean translates SystemVerilog modules into Lean programs and propositions to prove, with their parameters left free, so a proof covers every legal parameter value at once.
It is the translator behind the `svlean` backend of [pulp-formal](https://github.com/colluca/pulp-formal).

**[Documentation](https://colluca.github.io/svlean/)**

## Getting started

- [Usage](https://colluca.github.io/svlean/usage/) explains how to install SVLean and translate a module.
- [Translation](https://colluca.github.io/svlean/translation/) works through an example.
- The [pulp-formal tutorial](https://colluca.github.io/pulp-formal/tutorial/#part-2-svlean) proves an IP correct for every parameter value, with SVLean.

## Status

SVLean is under development: it has no releases yet, and anything may change.
It translates a [subset of SystemVerilog](https://colluca.github.io/svlean/subset/), and rejects everything else.
The translator itself is not verified, but [tested](https://colluca.github.io/svlean/tests/) against other tools.

## License

SVLean is released under the [Apache License 2.0](LICENSE).
The IPs in `tests/fixtures/cc_binary_to_gray` and `tests/fixtures/cc_lzc` are from [common_cells](https://github.com/pulp-platform/common_cells), under the [Solderpad Hardware License 0.51](tests/fixtures/cc_binary_to_gray/LICENSE).
