#!/usr/bin/env python3
# PROJECT:     LiberNT host-native tests
# LICENSE:     GPL-2.0-or-later (https://spdx.org/licenses/GPL-2.0-or-later)
# PURPOSE:     Compile the current D3D compositor's frame and caption shader artifacts
# COPYRIGHT:   Copyright 2026 ZorroDJ <ugo@mydsl.it>
import argparse
import ast
import pathlib
import re
import subprocess
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument('--root', required=True)
parser.add_argument('--compiler', default='glslangValidator')
args = parser.parse_args()
root = pathlib.Path(args.root)
header = (root / 'base/system/dwm/gpud3dshader.h').read_text()
body = header.split('static const char DwmD3dShaderSource[] =', 1)[1]
shader = ''.join(ast.literal_eval(part) for part in re.findall(r'"(?:\\.|[^"\\])*"', body))
entries = [('QuadVS', 'vert'), ('VisualVS', 'vert'), ('WindowPS', 'frag'),
           ('ChromePS', 'frag'), ('BorderPS', 'frag'), ('BackdropPS', 'frag')]
with tempfile.TemporaryDirectory() as temporary:
    directory = pathlib.Path(temporary)
    source = directory / 'dwm.hlsl'
    binary = directory / 'dwm.spv'
    source.write_text(shader)
    for entry, stage in entries:
        subprocess.run([args.compiler, '-D', '-V', '-S', stage, '-e', entry,
                        '-o', str(binary), str(source)], check=True)
        print(f'PASS: current DWM {entry} shader compilation', flush=True)
