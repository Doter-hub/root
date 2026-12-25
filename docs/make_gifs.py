"""Rigenera le GIF del README: python docs/make_gifs.py (servono python-cairo e ffmpeg)"""
import json
import os
import subprocess
import sys
import tempfile
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

import cairo

DOCS = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
STATES = (("thinking", "working"), ("done", "finished"), ("attention", "needs you"), ("idle", "waiting"), ("off", "no session"))
CELL, HIGH, Z = 168, 112, 6

for look, name in (("sprout", "states"), ("onion", "states-onion"), ("tropea", "states-tropea")):
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["XDG_CONFIG_HOME"] = tmp
        cfg = Path(tmp) / "claude-mascot/config.json"
        cfg.parent.mkdir()
        cfg.write_text(json.dumps({"look": look}))
        loader = SourceFileLoader(look, str(DOCS.parent / "claude-mascot"))
        cm = module_from_spec(spec_from_loader(look, loader))
        loader.exec_module(cm)
        fr = cm.frames()
        for i in range(64):
            img = cairo.ImageSurface(cairo.FORMAT_RGB24, CELL * len(STATES), HIGH)
            cr = cairo.Context(img)
            cr.set_source_rgb(0.04, 0.04, 0.04); cr.paint()
            cr.set_antialias(cairo.ANTIALIAS_NONE)
            cr.select_font_face("JetBrainsMono Nerd Font"); cr.set_font_size(13)
            for n, (state, label) in enumerate(STATES):
                x0 = CELL * n + 12
                for (x, y), c in fr[state][i % len(fr[state])].items():
                    cr.set_source_rgb(*(int(c[k:k + 2], 16) / 255 for k in (1, 3, 5)))
                    cr.rectangle(x0 + x * Z, 12 + y * Z, Z, Z); cr.fill()
                cr.set_source_rgb(0.6, 0.6, 0.63)
                cr.move_to(x0 + 7 * Z - cr.text_extents(label).width / 2, 100); cr.show_text(label)
            img.write_to_png(f"{tmp}/{i:03}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(cm.FPS), "-i", f"{tmp}/%03d.png", "-vf",
                        "split[a][b];[a]palettegen=reserve_transparent=0[p];[b][p]paletteuse=dither=none", str(DOCS / f"{name}.gif")], check=True)
