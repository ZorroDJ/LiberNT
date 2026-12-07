#!/usr/bin/env python3
# PROJECT:     LiberNT host-native tests
# LICENSE:     GPL-2.0-or-later (https://spdx.org/licenses/GPL-2.0-or-later)
# PURPOSE:     Client captions leave their fill to the current DWM frame palette
# COPYRIGHT:   Copyright 2026 ZorroDJ <ugo@mydsl.it>
import argparse
import pathlib
import re

parser = argparse.ArgumentParser()
parser.add_argument('--root', required=True)
args = parser.parse_args()
root = pathlib.Path(args.root)
files = ['base/applications/terminal/window.cpp', 'base/applications/terminal/settingsui.cpp']
for name in files:
    source = (root / name).read_text()
    function = re.search(r'(?ms)^void\n\w+::OnPaint\(.*?^\}', source)
    assert function, f'{name}: OnPaint not found'
    body = function.group()
    assert 'Glass(ShellFrame::GlassTone::Clear)' in body, f'{name}: caption fill does not follow the frame palette'
    assert not re.search(r'Fill\([^;]*RGB\(0, 0, 0\)', body), f'{name}: opaque black covers the caption palette'
print('PASS: Terminal and Settings client caption fills leave color to the frame')
