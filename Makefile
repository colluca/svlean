# Copyright 2026 ETH Zurich and University of Bologna.
# Solderpad Hardware License, Version 0.51, see LICENSE for details.
# SPDX-License-Identifier: SHL-0.51

# The targets of sv2lean.mk, for use in this repository, with everything built in build/.

all: sv2lean_test sv2lean_docs

include sv2lean.mk

.PHONY: all
