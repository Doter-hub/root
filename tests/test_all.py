"""Test senza schermo: python tests/test_all.py"""
import json
import os
import subprocess
import sys
import tempfile
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
TMP = tempfile.TemporaryDirectory()
os.environ.update(HOME=TMP.name, XDG_RUNTIME_DIR=TMP.name + "/run", XDG_CONFIG_HOME=TMP.name + "/cfg")


def load(name, file):
    loader = SourceFileLoader(name, str(ROOT / file))
    mod = module_from_spec(spec_from_loader(name, loader))
    loader.exec_module(mod)
    return mod


cm, inst = load("claude_mascot", "claude-mascot"), load("install", "install.py")


def hook(event, **data):
    subprocess.run([sys.executable, str(ROOT / "claude-mascot"), "hook", event],
                   input=json.dumps({"session_id": "s1", **data}), text=True, check=True)
    f = cm.SESS / "s1.json"
    return json.loads(f.read_text())["state"] if f.exists() else None


def test_hook_states():
    assert hook("SessionStart") == "idle"
    assert hook("UserPromptSubmit") == "thinking"
    assert hook("Notification", message="Claude needs your permission to use Bash") == "attention"
    assert hook("PostToolUse") == "thinking"
    assert hook("Stop") == "done"
    assert hook("SessionEnd") is None


def test_menu():
    opts, sel = cm.parse_menu(["Do you trust this folder?", "", "❯ No, exit", "  Yes, I trust this folder", "",
                               "Enter to confirm · Esc to cancel"])
    assert opts[sel] == "No, exit" and len(opts) == 2
    assert cm.parse_menu(["$ ls", "file.txt"]) is None


def test_activity():
    rows = [{"type": "user", "message": {"content": "ciao"}},
            {"type": "assistant", "message": {"id": "m1", "usage": {"input_tokens": 5, "output_tokens": 7}, "content": [
                {"type": "text", "text": "ecco\nfatto"},
                {"type": "tool_use", "name": "Edit", "input": {"file_path": "/x/a.py", "new_string": "b"}}]}}]
    f = Path(TMP.name) / "t.jsonl"
    f.write_text("".join(json.dumps(r) + "\n" for r in rows))
    cm._transcript_path = lambda: f
    act = cm.Activity()
    assert act.update() and not act.update()
    assert [i["kind"] for i in act.items] == ["user", "reply", "edit"]
    assert act.last_reply == "ecco\nfatto" and act.tok["output"] == 7


def test_sprites():
    cm.CSS.parent.mkdir(parents=True)
    cm.cmd_gen()
    assert "#custom-claude.thinking-0" in cm.CSS.read_text() and (cm.SHARE / "idle-0.svg").exists()


def test_looks():
    cfg = Path(TMP.name) / "cfg/claude-mascot/config.json"
    cfg.parent.mkdir(parents=True)
    n = {k: len(v) for k, v in cm.frames().items()}
    seen = set()
    for look in ("sprout", "onion", "tropea", "boh"):
        cfg.write_text(json.dumps({"look": look}))
        m = load("m_" + look, "claude-mascot")
        fr = m.frames()
        assert {k: len(v) for k, v in fr.items()} == n                  # stesse animazioni per tutti
        assert all(0 <= x < m.W and 0 <= y < m.H for f in sum(fr.values(), []) for x, y in f)
        seen.add(m._svg(fr["idle"][0]))
    cfg.unlink()
    assert len(seen) == 3                                               # "boh" ricade sul germoglio


def test_install_keeps_other_hooks():
    mine = {"model": "opus", "hooks": {"Stop": [{"hooks": [{"type": "command", "command": "beep"}]}]}}
    once = inst.with_mascot(json.loads(json.dumps(mine)), "/b/claude-mascot")
    twice = inst.with_mascot(json.loads(json.dumps(once)), "/b/claude-mascot")
    assert once == twice and len(once["hooks"]["Stop"]) == 2
    assert inst.without_mascot(twice) == mine
    assert inst.without_mascot(inst.with_mascot({}, "/b/claude-mascot")) == {}


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("OK  ", name)
