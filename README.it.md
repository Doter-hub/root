# Root

**Un piccolo germoglio verde che ti fa compagnia mentre usi [Claude Code](https://claude.com/claude-code) su Hyprland.** Sta nella Waybar, mostra a colpo d'occhio cosa sta facendo Claude e apre due pannelli per seguire il lavoro e rispondere senza cambiare finestra.

[English](README.md) · **Italiano**

![Le animazioni del germoglio: al lavoro, finito, ha bisogno di te, in attesa, nessuna sessione](docs/states.gif)

Root è un germoglio, quindi ha le radici. È anche un utente Linux, quindi ti aspetta accanto al prompt `#`. Saltella mentre Claude lavora, si infila sottoterra e salta fuori con un `OK` quando ha finito, salta con un punto esclamativo rosso quando serve un permesso e appassisce quando non ci sono sessioni aperte.

Ha tre aspetti con le stesse animazioni, e i pannelli prendono gli stessi colori. Si sceglie con `"look"` in `~/.config/claude-mascot/config.json`, poi `claude-mascot gen` e `pkill -USR2 waybar`:

- `sprout`: il germoglio verde qui sopra, quello di partenza
- `onion`: una cipolla bianca

  ![Le animazioni della cipolla bianca](docs/states-onion.gif)
- `tropea`: una cipolla rossa di Tropea

  ![Le animazioni della cipolla di Tropea](docs/states-tropea.gif)

- **Super+H**: pannello grande, con la cronologia a sinistra e il codice in diretta a destra.
- **Super+J**: striscia lunga e bassa sotto la barra, che lascia visibili le altre finestre.
- **Rispondi dal pannello**: scrivi nella casella e premi Invio. Con `!` all'inizio esegui un comando della shell.
- **Copia**: trascina per selezionare, poi Ctrl+C.

![Pannello grande](docs/super-h.png)

## Installazione

```bash
sudo pacman -S python-gobject python-cairo gtk3 gtk-layer-shell wl-clipboard rofi libnotify kitty ttf-jetbrains-mono-nerd
git clone https://github.com/Doter-hub/root.git
cd root
./install.py
```

Root non ha bisogno di root: si installa solo per il tuo utente, e il comando si chiama `claude-mascot`.

L'installatore salva una copia di `~/.claude/settings.json`, aggiunge i suoi hook e stampa le righe da mettere in Waybar, Hyprland e kitty. Per togliere tutto: `./install.py --uninstall`.

Le opzioni (workspace, menu di avvio, tema) sono in [`config.example.json`](config.example.json), da copiare in `~/.config/claude-mascot/config.json`. Il [README in inglese](README.md) le spiega una per una.

Root e tutti gli sprite sono originali. Progetto amatoriale non ufficiale, non affiliato ad Anthropic. Licenza [MIT](LICENSE).
