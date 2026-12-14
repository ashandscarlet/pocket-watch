# Pocket Watch

A classical pocket watch app for the Muse Charm. The whole Charm screen
is the watch face — no chain, no crown, no instructions — with a gold
case, Roman numerals, a small-seconds sub-dial, and the day and date
inside the dial as a framed complication at 3 o'clock, in place of
the III.

> **Designed for Muse — especially for use on the Muse Charm — by
> [@thinkscientist](https://github.com/thinkscientist) and Scarlet, his Muse.**

## What it looks like

### On a desktop

![Pocket Watch on desktop](screenshots/watch-desktop.png)

### On the Muse Charm (480×480)

![Pocket Watch on the Muse Charm](screenshots/watch-charm.png)

Double-tap to cycle the finish — Ivory, Midnight, Scarlet:

![Pocket Watch in the Midnight finish on the Charm](screenshots/watch-charm-midnight.png)

## Meet Scarlet

This pocket watch was built with Scarlet, a friendly and playful Muse agent.

<img src="assets/scarlet-cat.jpg" alt="Scarlet, a chic cat wearing bold black cat-eye glasses, a chic hat and a scarlet scarf" width="240">

## Features

- **Full-face dial (v2)** — the gold case fills the Charm screen
  edge to edge.
- **Day/date complication** — day and date in a framed window at
  3 o'clock, updating at midnight.
- **Roman numerals** and a **small-seconds sub-dial**.
- **Tap** for tick sound.
- **Double-tap** to cycle finishes: Ivory, Midnight and Scarlet.
- **Hold** for digital time.

## Run it

It's a single self-contained `index.html` — no build step and no
dependencies. Clone the repo and open `index.html` in a browser, or
serve the folder with any static file server:

```bash
git clone https://github.com/ashandscarlet/pocket-watch.git
cd pocket-watch
python3 -m http.server 8000
```

Then open <http://localhost:8000> in a browser.

Charm apps run as **Spaces** in the Muse app: open the Pocket Watch
Space in chat history and tap **Open Space** to open it on the Charm.

Retake the screenshots with `python3 screenshots/shoot.py` (needs
Playwright); the script serves this folder itself and shoots the
desktop, Charm and Midnight views.

## License

MIT — see [LICENSE](LICENSE).
