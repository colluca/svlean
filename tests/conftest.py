# Copyright 2026 ETH Zurich and University of Bologna.
# Licensed under the Apache License, Version 2.0, see LICENSE for details.
# SPDX-License-Identifier: Apache-2.0
"""Shared helpers of the sv2lean tests.

`translate` runs the translator on SV text in a temporary directory. The Lean tests need
`lake` (elan's, on PATH or in ~/.elan/bin) and a built `lean/` package (`lake build` there);
they are skipped, and say so, without it."""

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

from sv2lean import emit, objectives
from sv2lean.lower import Translator
from sv2lean.slang_source import Reader, Sources

HERE = Path(__file__).resolve().parent
SV2LEAN = HERE.parent
LEAN = SV2LEAN / 'lean'

# The sources of the fixture IPs, RTL and spec.
FIXTURES = HERE / 'fixtures'
GRAY = [FIXTURES / 'cc_binary_to_gray' / f
        for f in ('rtl/cc_binary_to_gray.sv', 'spec/cc_binary_to_gray_spec.sv')]
LZC = [FIXTURES / 'cc_lzc' / f
       for f in ('rtl/cc_pkg.sv', 'rtl/cc_lzc.sv', 'spec/cc_lzc_spec.sv')]
COUNTER = [FIXTURES / 'counter' / f
           for f in ('rtl/fixture_counter.sv', 'spec/fixture_counter_spec.sv')]


def lake():
    found = shutil.which('lake') or str(Path.home() / '.elan' / 'bin' / 'lake')
    return found if Path(found).is_file() else None


needs_lake = pytest.mark.skipif(lake() is None or not (LEAN / '.lake' / 'build').is_dir(),
                                reason='needs lake and a built lean/ package')


def write_sources(tmp_path, sources):
    paths = []
    for name, text in sources.items():
        path = tmp_path / name
        path.write_text(text)
        paths.append(path)
    return paths


def write_flist(tmp_path, paths):
    """A command file that lists the source files `paths`."""
    flist = tmp_path / 'sources.f'
    flist.write_text(''.join('{}\n'.format(p) for p in paths))
    return flist


def translate(tmp_path, sources, tops, specs=(), files=(), out=None):
    """Translate the SV texts `sources` ({file name: text}) and `files`; returns
    (translator, manifest, output directory)."""
    paths = write_sources(tmp_path, sources) + [Path(f) for f in files]
    src = Sources(write_flist(tmp_path, paths), defines=['SYNTHESIS'], base=SV2LEAN)
    tr = Translator(Reader(src))
    spec_path = tmp_path / 'objectives.json'
    spec_path.write_text(json.dumps(list(specs)))
    specs = objectives.read(spec_path)
    for top in list(tops) + [s['top'] for s in specs]:
        tr.module(top, None)
    out = out or tmp_path / 'out'
    man = emit.write(out, tr, specs, src)
    return tr, man, out


def lean_build(workdir, gen_dirs, extra, timeout=900):
    """Build the generated modules of `gen_dirs` and the Lean files `extra` against the
    sv2lean package; returns (returncode, output)."""
    workdir.mkdir(parents=True, exist_ok=True)
    (workdir / 'Gen').mkdir(exist_ok=True)
    for d in gen_dirs:
        for f in (Path(d) / 'Gen').glob('*.lean'):
            shutil.copy(str(f), str(workdir / 'Gen' / f.name))
    shutil.copy(str(LEAN / 'lean-toolchain'), str(workdir / 'lean-toolchain'))
    roots = []
    for f in extra:
        shutil.copy(str(f), str(workdir / Path(f).name))
        roots.append(Path(f).stem)
    (workdir / 'lakefile.toml').write_text('\n'.join([
        'name = "sv2lean_test"',
        'defaultTargets = ["Gen", "Tests"]',
        '[[require]]', 'name = "sv2lean"', 'path = "{}"'.format(LEAN),
        '[[require]]', 'name = "asiclib"',
        'path = "{}"'.format(LEAN / '.lake' / 'packages' / 'asiclib'),
        '[[lean_lib]]', 'name = "Gen"', 'globs = ["Gen.+"]', 'roots = []',
        '[[lean_lib]]', 'name = "Tests"', 'roots = [{}]'.format(
            ', '.join('"{}"'.format(r) for r in roots)), '']))
    env = dict(os.environ)
    env['PATH'] = str(Path(lake()).parent) + os.pathsep + env.get('PATH', '')
    p = subprocess.run([lake(), 'build'], cwd=str(workdir), stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, universal_newlines=True, timeout=timeout,
                       env=env)
    return p.returncode, p.stdout
