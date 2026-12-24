#!/usr/bin/env python3
"""Installa claude-mascot per l'utente corrente / installs claude-mascot for the current user.

  ./install.py               copia i programmi, genera gli sprite, aggiunge gli hook di Claude Code
  ./install.py --uninstall   toglie gli hook e i programmi

Le configurazioni di Waybar, Hyprland e kitty non vengono toccate: le righe da aggiungere
sono stampate alla fine. settings.json viene salvato in un backup prima di ogni modifica.
"""
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
BIN = Path.home() / ".local/bin"
SETTINGS = Path.home() / ".claude/settings.json"
EVENTS = ["SessionStart", "UserPromptSubmit", "PreToolUse", "PostToolUse", "Notification", "Stop", "SessionEnd"]
PROGRAMS = ["claude-mascot", "llm-mascot"]


def without_mascot(settings: dict) -> dict:
    """Toglie solo i nostri hook, lasciando tutti gli altri."""
    hooks = settings.get("hooks", {})
    for event in list(hooks):
        groups = []
        for group in hooks[event]:
            cmds = group.get("hooks", [])
            keep = [h for h in cmds if "claude-mascot hook " not in h.get("command", "")]
            if keep or not cmds:
                groups.append({**group, "hooks": keep})
        if groups:
            hooks[event] = groups
        else:
            del hooks[event]
    if "hooks" in settings and not hooks:
        del settings["hooks"]
    return settings


def with_mascot(settings: dict, program: str) -> dict:
    settings = without_mascot(settings)
    hooks = settings.setdefault("hooks", {})
    for event in EVENTS:
        group = {"hooks": [{"type": "command", "command": f"{program} hook {event}", "timeout": 5}]}
        if event in ("PreToolUse", "PostToolUse"):
            group = {"matcher": "*", **group}
        hooks.setdefault(event, []).append(group)
    return settings


def update_settings(change) -> None:
    old = SETTINGS.read_text() if SETTINGS.exists() else "{}"
    try:
        settings = json.loads(old)
    except ValueError as err:
        sys.exit(f"{SETTINGS} non e' un JSON valido, non lo tocco: {err}")
    new = json.dumps(change(settings), indent=2, ensure_ascii=False) + "\n"
    if SETTINGS.exists():
        shutil.copy2(SETTINGS, f"{SETTINGS}.bak-mascot-{time.strftime('%Y%m%d-%H%M%S')}")
    SETTINGS.parent.mkdir(parents=True, exist_ok=True)
    SETTINGS.write_text(new)


def main() -> None:
    if "--uninstall" in sys.argv:
        update_settings(without_mascot)
        for name in PROGRAMS:
            (BIN / name).unlink(missing_ok=True)
        print("Tolto. Ricordati le righe aggiunte a Waybar, Hyprland e kitty.")
        return
    BIN.mkdir(parents=True, exist_ok=True)
    (Path.home() / ".config/waybar").mkdir(parents=True, exist_ok=True)
    for name in PROGRAMS:
        shutil.copy2(HERE / name, BIN / name)
        (BIN / name).chmod(0o755)
        subprocess.run([str(BIN / name), "gen"], check=True)
    program = str(BIN / "claude-mascot")
    update_settings(lambda s: with_mascot(s, program))
    print(f"""
Fatto. Ora aggiungi / now add:

1) ~/.config/waybar/config.jsonc   ("custom/claude" va anche in modules-left, o dove preferisci)
   "custom/claude": {{ "exec": "{program} bar", "return-type": "json",
                      "restart-interval": 5, "on-click": "{program} click" }}

2) ~/.config/waybar/style.css, in cima / at the top
   @import "claude-mascot.css";

3) Hyprland
   hyprland.lua:   hl.bind("SUPER + H", hl.dsp.exec_cmd("{program} click"))
                   hl.bind("SUPER + J", hl.dsp.exec_cmd("{program} mini"))
   hyprland.conf:  bind = SUPER, H, exec, {program} click
                   bind = SUPER, J, exec, {program} mini

4) ~/.config/kitty/kitty.conf   (poi riavvia kitty / then restart kitty)
   allow_remote_control socket-only
   listen_on unix:${{XDG_RUNTIME_DIR}}/kitty-{{kitty_pid}}
""")


if __name__ == "__main__":
    main()
