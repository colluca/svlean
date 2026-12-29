# Copyright 2026 ETH Zurich and University of Bologna.
# Licensed under the Apache License, Version 2.0, see LICENSE for details.
# SPDX-License-Identifier: Apache-2.0

# The targets of sv2lean.mk, for use in this repository, with everything built in build/.

all: sv2lean_test sv2lean_docs

include sv2lean.mk

.PHONY: all
