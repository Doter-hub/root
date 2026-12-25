# Root

**A little green sprout with root access to your status bar. It keeps you company while you use [Claude Code](https://claude.com/claude-code) on Hyprland.** It lives in Waybar, shows at a glance what Claude is doing, and opens two panels to follow the work and reply without leaving your current window.

**English** · [Italiano](README.it.md)

![The sprout's animations: working, finished, needs you, waiting, no session](docs/states.gif)

Root is a sprout, so it has roots. It's also a Linux user, so it waits for you next to a `#` prompt. It hops while Claude works, dives underground and pops back up with an `OK` when the job is done, jumps with a red exclamation mark when Claude needs your permission, and wilts when no session is open.

## Looks

Same animations, three looks. The panels change colour to match. Set `look` in the [config](#configure).

**`sprout`**: the green sprout above, the default.

**`onion`**: a white onion, with white panels.

![The white onion's animations](docs/states-onion.gif)

**`tropea`**: a red onion from Tropea, with magenta panels.

![The Tropea onion's animations](docs/states-tropea.gif)

## The big panel: Super+H

![History on the left, live code on the right](docs/super-h.png)

The left side lists everything Claude did: your requests, commands, files read, edits and replies. The right side follows the file being edited, live. Click any edit or reply to open it.

## The strip: Super+J

![A long, low strip with history and code](docs/super-j.png)

The same information in a long, low strip under the bar. It reserves its own space, so your other windows stay visible below it.

## In both panels

- **Reply from the panel**: type in the box at the bottom and press Enter. Start with `!` to run a shell command.
- **Answer Claude's questions**: permission and trust prompts appear in the panel, and you choose with the arrow keys.
- **Copy text**: drag to select, then press Ctrl+C. Double-click selects a word.
- **Paste images**: Ctrl+V with an image on the clipboard attaches it to your message.

| Key | Action |
|---|---|
| ↑ ↓ | Previous / next item (strip) |
| PgUp PgDn | Scroll (strip) |
| End | Back to live, when the text box is empty (strip) |
| Mouse wheel | Scroll |
| Esc | Clear the selection, then close |

## Requirements

- Hyprland, Waybar and Claude Code
- [kitty](https://sw.kovidgoyal.net/kitty/), to send text without changing focus
- Python 3.10+ with PyGObject and Cairo, GTK 3 and gtk-layer-shell
- `wl-clipboard`, `rofi`, `libnotify`, `grimblast` and JetBrainsMono Nerd Font

On Arch Linux (`grimblast-git`, used only for screenshots, is in the AUR):

```bash
sudo pacman -S python-gobject python-cairo gtk3 gtk-layer-shell wl-clipboard rofi libnotify kitty ttf-jetbrains-mono-nerd
```

## Install

```bash
git clone https://github.com/Doter-hub/root.git
cd root
./install.py
```

Root doesn't need root: everything is installed for your user only, and the command is called `claude-mascot`.

The installer copies the programs to `~/.local/bin`, generates the sprites and adds its hooks to `~/.claude/settings.json`, after making a backup and leaving your other hooks alone. It then prints the lines to add to Waybar, Hyprland and kitty. `./install.py --uninstall` removes the programs and hooks.

## Configure

Optional. Copy [`config.example.json`](config.example.json) to `~/.config/claude-mascot/config.json`:

| Setting | Meaning |
|---|---|
| `look` | `sprout`, `onion` or `tropea`. Afterwards run `claude-mascot gen` and reload Waybar (`pkill -USR2 waybar`) |
| `workspace` | Move Claude Code windows to this workspace. `null` leaves them where they are |
| `launchers` | Entries of the menu shown when Claude Code isn't running: `[label, command]` |
| `rofi_theme` | A `.rasi` theme for that menu |
| `robot_port` | Port of a local `llama-server`. A small robot shows whether the model is asleep or working |
| `side_panel` | Name of another panel on the left that these should make room for |

The interface is in Italian for now.

## Privacy

Root makes no internet connections. It reads Claude Code's local session files and keeps its state in `$XDG_RUNTIME_DIR`, which is cleared when you log out. The only network request goes to the local model server on your own machine.

## Tests

```bash
python tests/test_all.py
```

## License

[MIT](LICENSE). Root and all sprites are original. This is an unofficial project, not affiliated with or endorsed by Anthropic. Claude is a trademark of Anthropic.
