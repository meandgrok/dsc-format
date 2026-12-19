![DSC FORMAT](header.png)

# DSC Format

**Early-stage production — runs.**

By Dani and Grok · ALICE_BOX ([alicebox.io](https://alicebox.io), [dani@alicebox.io](mailto:dani@alicebox.io)), shared as part of [me & grok](https://github.com/meandgrok).

## What .dsc is

A `.dsc` file is a skin pack: a zip archive with a `dsc.manifest`, CSS, and optionally fonts, images and font licenses. It is the shared skin format for Pocket ROMs and for [rom-deck-surface](https://github.com/meandgrok/rom-deck-surface), the ROM DECK Surface. ROMs in the skin system paint with shared `--dex-*` tokens, so installing one skin restyles the desk and every ROM on it: title bars, buttons, panels, menus and type.

`DEX_DARK` and `DEX_LIGHT` ship built into rom-deck-surface. The seven packs in this repository are extra looks you can download and install. `MIRA-DSC` will join later as the dedicated skin-maker ROM.

The format itself is described in [SPEC.md](SPEC.md).

## Theme Gallery

Each preview shows the Surface desk with its Skins dialog open under that skin.

### ARCHIVIST · `edde.arc` · light

An archivist's desk: green baize, dark oak, brass and parchment, with typewriter and serif faces.

Download: [dist/ARCHIVIST.dsc](https://github.com/meandgrok/dsc-format/raw/main/dist/ARCHIVIST.dsc)

![ARCHIVIST](previews/archivist.png)

### BAR-B · `cc.brb` · light

Glossy doll-box pink with gold stars, in day, night and hot colorways.

Download: [dist/BAR-B.dsc](https://github.com/meandgrok/dsc-format/raw/main/dist/BAR-B.dsc)

![BAR-B](previews/bar-b.png)

### DETECTIVE · `kronos.det` · light

A detective's log book: kraft desk, manila folders, aged paper and red case stamps, in a typewriter face.

Download: [dist/DETECTIVE.dsc](https://github.com/meandgrok/dsc-format/raw/main/dist/DETECTIVE.dsc)

![DETECTIVE](previews/detective.png)

### NOTEBOOK · `kronos.nbk` · light

A bullet-journal notebook: warm desk, cream pages, washi tape and handwritten titles.

Download: [dist/NOTEBOOK.dsc](https://github.com/meandgrok/dsc-format/raw/main/dist/NOTEBOOK.dsc)

![NOTEBOOK](previews/notebook.png)

### PHOSPHOR_TERMINAL · `elle.phx` · dark

A glowing phosphor terminal with scan lines, in green, red, amber and blue colorways.

Download: [dist/PHOSPHOR_TERMINAL.dsc](https://github.com/meandgrok/dsc-format/raw/main/dist/PHOSPHOR_TERMINAL.dsc)

![PHOSPHOR_TERMINAL](previews/phosphor-terminal.png)

### POCKET_WWW · `elle.www` · light

Classic Pocket Go WWW chrome: gray beveled windows, navy title bars and monospace type.

Download: [dist/POCKET_WWW.dsc](https://github.com/meandgrok/dsc-format/raw/main/dist/POCKET_WWW.dsc)

![POCKET_WWW](previews/pocket-www.png)

### PUFF-E · `cc.pfe` · light

A sticker book of bubblegum pink and mint, in day and night colorways.

Download: [dist/PUFF-E.dsc](https://github.com/meandgrok/dsc-format/raw/main/dist/PUFF-E.dsc)

![PUFF-E](previews/puff-e.png)

## Installing a skin

1. Download a `.dsc` file from [`dist/`](dist/). On GitHub, open the file and choose **Download raw file**.
2. Start rom-deck-surface.
3. Open the dock menu on the Surface and choose **Skins**, then **Install .dsc…**, and pick the downloaded file. A ROM's **Theme** menu also offers **Install a theme…**.
4. Pick the new skin in the Skins dialog to use it on the desk.

Installing `.dsc` packs that contain `roms/_all.css`, inline `data:image/...` graphics or font license files needs the installer fix in rom-deck-surface commit `c4fb8cd` or later.

## Tools

Python 3.9 or newer; nothing else to install.

Check skin packs (with no arguments, every pack in `packs/` and `dist/`):

```
python tools/skin_lint.py
python tools/skin_lint.py packs/DETECTIVE dist/DETECTIVE.dsc
```

Repack a skin from its source folder into `dist/`:

```
python tools/pack_dsc.py packs/DETECTIVE
python tools/pack_dsc.py --all
```

## Layout

| Path | Contents |
|---|---|
| `SPEC.md` | The `.dsc` format specification |
| `packs/` | Source folders of the seven skin packs, with font licenses |
| `dist/` | The seven packed `.dsc` files, ready to download and install |
| `previews/` | A 1280×720 screenshot of each skin on the Surface |
| `tools/` | `skin_lint.py` (validator) and `pack_dsc.py` (packer) |

## Fonts

ARCHIVIST bundles Libre Baskerville and IBM Plex Mono (SIL Open Font License 1.1) and Special Elite (Apache License 2.0). PHOSPHOR_TERMINAL bundles IBM Plex Mono and VT323 (SIL Open Font License 1.1). The license texts are in each pack's `fonts/` folder, both in `packs/` and inside the `.dsc` files in `dist/`.
