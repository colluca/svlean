# Copyright 2026 ETH Zurich and University of Bologna.
# Licensed under the Apache License, Version 2.0, see LICENSE for details.
# SPDX-License-Identifier: Apache-2.0

# Make targets of SVLean itself, for a Makefile to include: its installation, its Lean
# package, its tests and its documentation. Nothing here knows the designs it translates.
#
# Inputs: SVLEAN_BUILDDIR (default: build, next to the including Makefile), LAKE (lake), UV
# (uv) and SVLEAN_PYTHON (3.12, the Python version uv installs SVLean with).
# Outputs: SVLEAN, the installed svlean, and the targets $(SVLEAN_VENV)/installed,
# svlean_lean, svlean_test and svlean_docs.

SVLEAN_DIR      := $(patsubst %/,%,$(dir $(abspath $(lastword $(MAKEFILE_LIST)))))
SVLEAN_BUILDDIR ?= build
LAKE            ?= lake
UV              ?= uv
SVLEAN_PYTHON   ?= 3.12

# SVLean has a virtual environment of its own, made by uv with the dependencies locked in its
# uv.lock and SVLean installed from its sources in editable mode. uv fetches the Python
# SVLEAN_PYTHON if it is not installed. After a change of the dependencies in pyproject.toml,
# `uv lock` in $(SVLEAN_DIR) updates uv.lock: the installation refuses a stale one.
SVLEAN_VENV   := $(abspath $(SVLEAN_BUILDDIR))/svlean-venv
SVLEAN        := $(SVLEAN_VENV)/bin/svlean
SVLEAN_SYNC   := cd $(SVLEAN_DIR) && UV_PROJECT_ENVIRONMENT=$(SVLEAN_VENV) \
		  $(UV) sync -q --locked --python $(SVLEAN_PYTHON)

$(SVLEAN_VENV)/installed: $(SVLEAN_DIR)/pyproject.toml $(SVLEAN_DIR)/uv.lock
	$(SVLEAN_SYNC) --extra test
	touch $@

# SVLean.Core and ASIClib, built once in SVLean's Lean package (fetches ASIClib the first time).
svlean_lean:
	cd $(SVLEAN_DIR)/lean && $(LAKE) build

svlean_test: $(SVLEAN_VENV)/installed svlean_lean
	cd $(SVLEAN_DIR) && PATH="$(SVLEAN_VENV)/bin:$$PATH" $(SVLEAN_VENV)/bin/pytest

# The documentation (mkdocs.yml): the README and the reference of the Python package,
# generated from the docstrings, in $(SVLEAN_BUILDDIR)/svlean_docs.
$(SVLEAN_VENV)/docs-installed: $(SVLEAN_VENV)/installed
	$(SVLEAN_SYNC) --extra test --extra docs
	touch $@

svlean_docs: $(SVLEAN_VENV)/docs-installed
	cd $(SVLEAN_DIR) && $(SVLEAN_VENV)/bin/mkdocs build --strict \
		--site-dir $(abspath $(SVLEAN_BUILDDIR))/svlean_docs

.PHONY: svlean_lean svlean_test svlean_docs
