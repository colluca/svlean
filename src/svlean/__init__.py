# Copyright 2026 ETH Zurich and University of Bologna.
# Licensed under the Apache License, Version 2.0, see LICENSE for details.
# SPDX-License-Identifier: Apache-2.0
"""SVLean: a framework for formalizing and verifying parameterized SystemVerilog in Lean 4.

This package is `svlean`, the command-line tool that translates SystemVerilog into Lean.
Parameters stay free: a module becomes a family of Lean functions indexed by its parameters,
of their declared SV types. The documentation, including the supported subset and the rules of
the translation, is in `docs/`; `docs/documentation.md` says how to build it.
"""

from importlib.metadata import version

__version__ = version('svlean')
