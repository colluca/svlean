# sv2lean

[![ci](https://github.com/colluca/sv2lean/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/colluca/sv2lean/actions/workflows/ci.yml)

sv2lean translates SystemVerilog modules into Lean programs and propositions to prove, with their parameters left free, so a proof covers every legal parameter value at once.
It is the translator behind the `sv2lean` backend of [pulp-formal](https://github.com/colluca/pulp-formal).

**[Documentation](https://colluca.github.io/sv2lean/)**

## Getting started

- [Usage](https://colluca.github.io/sv2lean/usage/) explains how to install sv2lean and translate a module.
- [Translation](https://colluca.github.io/sv2lean/translation/) works through an example.
- The [pulp-formal tutorial](https://colluca.github.io/pulp-formal/tutorial/#part-2-sv2lean) proves an IP correct for every parameter value, with sv2lean.

## Status

sv2lean is under development: it has no releases yet, and anything may change.
It translates a [subset of SystemVerilog](https://colluca.github.io/sv2lean/subset/), and rejects everything else.
The translator itself is not verified, but [tested](https://colluca.github.io/sv2lean/tests/) against other tools.

## Use of AI

sv2lean is written with the help of AI (Claude Code), and reviewed by its author.
The commits that AI contributed to name it as a co-author.

## License

sv2lean is released under the [Solderpad Hardware License 0.51](LICENSE).
