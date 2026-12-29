# Copyright 2026 ETH Zurich and University of Bologna.
# Licensed under the Apache License, Version 2.0, see LICENSE for details.
# SPDX-License-Identifier: Apache-2.0
"""Point the links of the documentation to files of the repository outside docs/ to GitHub.

A page links to such a file by its path relative to the page, which the site does not have.

The reference links each object to its source: the templates in templates/ put after its heading
the link that griffe makes to the object's lines on GitHub.
"""

import os
import posixpath
import re
from pathlib import Path

# The link to the repository's files on GitHub.
_REPO = "https://github.com/colluca/sv2lean"
_BRANCH = "main"

# An inline Markdown link `[text](target)`, with a target that is not a URL or an anchor.
_LINK = re.compile(r"\]\((?![a-z]+:|#)([^)\s]+)\)")


def on_config(config):
    # Griffe links each object to its lines on GitHub, in the repository and at the commit given
    # here rather than at the commit checked out and its remote `origin`, which may be a fork.
    os.environ["GRIFFE_GIT_REMOTE_URL"] = _REPO
    os.environ["GRIFFE_GIT_COMMIT_HASH"] = _BRANCH
    return config


def on_page_markdown(markdown, page, config, files):
    root = Path(config.config_file_path).resolve().parent
    docs = Path(config.docs_dir).resolve()

    def rewrite(match):
        path, _, fragment = match.group(1).partition("#")
        file = (docs / posixpath.dirname(page.file.src_uri) / path).resolve()
        if file.is_relative_to(docs):
            return match.group(0)
        path = file.relative_to(root).as_posix()
        return f"]({_REPO}/blob/{_BRANCH}/{path}{'#' + fragment if fragment else ''})"

    return _LINK.sub(rewrite, markdown)
