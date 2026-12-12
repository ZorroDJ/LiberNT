#!/usr/bin/env python3
# PROJECT:     LiberNT host-native tests
# LICENSE:     GPL-2.0-or-later (https://spdx.org/licenses/GPL-2.0-or-later)
# PURPOSE:     Compile the current D3D compositor's frame and caption shader artifacts
# COPYRIGHT:   Copyright 2026 ZorroDJ <ugo@mydsl.it>
import argparse
import pathlib
import subprocess
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument('--root', required=True)
parser.add_argument('--compiler', default='glslangValidator')
parser.add_argument('--cc', default='cc')
args = parser.parse_args()
root = pathlib.Path(args.root)
with tempfile.TemporaryDirectory() as temporary:
    directory = pathlib.Path(temporary)
    wrapper = directory / 'source.c'
    source = directory / 'dwm.hlsl'
    binary = directory / 'source'
    text = directory / 'dwm.spv'
    wrapper.write_text('#include <stdint.h>\n#include <stdio.h>\ntypedef uint32_t ULONG; typedef int32_t LONG;\n#define __inline inline\n#include "gpud3dshader.h"\nint main(void) { fputs(DwmD3dShaderSource, stdout); return 0; }\n')
    subprocess.run([args.cc, '-std=c11', '-I', str(root / 'base/system/dwm'), str(wrapper), '-o', str(binary)], check=True)
    shader = subprocess.check_output([str(binary)], text=True)
    source.write_text(shader)
    entries = [('QuadVS', 'vert'), ('VisualVS', 'vert'), ('WindowPS', 'frag'),
           ('ChromePS', 'frag'), ('BorderPS', 'frag'), ('BackdropPS', 'frag')]
    for entry, stage in entries:
        subprocess.run([args.compiler, '-D', '-V', '-S', stage, '-e', entry,
                        '-o', str(text), str(source)], check=True)
        print(f'PASS: current DWM {entry} shader compilation', flush=True)
