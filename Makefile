# Copyright 2026 ETH Zurich and University of Bologna.
# Licensed under the Apache License, Version 2.0, see LICENSE for details.
# SPDX-License-Identifier: Apache-2.0

# The targets of svlean.mk, for use in this repository, with everything built in build/.

all: svlean_test svlean_docs

include svlean.mk

.PHONY: all
