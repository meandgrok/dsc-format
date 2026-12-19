# The .dsc skin pack format

A **.dsc** file is a skin for Pocket ROMs and for [rom-deck-surface](https://github.com/meandgrok/rom-deck-surface). It is an ordinary zip archive with the extension `.dsc`, holding a small manifest, CSS, and optionally fonts, images and font license files. One skin dresses every ROM that takes part in the skin system, because ROMs paint with shared tokens instead of fixed colors.

## 1. Archive structure

```
DETECTIVE.dsc
├── dsc.manifest        required: JSON metadata
├── tokens.css          required: the skin's palette
├── roms/
│   ├── _all.css        optional: skin-wide extras worn by every ROM
│   └── <romcode>.css   optional: flourishes for one ROM (for example kronos.abj.css)
├── fonts/
│   ├── *.woff2         optional: bundled fonts (.woff, .woff2, .ttf, .otf)
│   └── OFL-*.txt       license text for each bundled font
└── (images)            optional: .png, .jpg, .jpeg, .gif, .webp
```

Rules:

- `dsc.manifest` sits at the root of the archive. An archive with a single wrapper folder is also accepted on install.
- Allowed files: `dsc.manifest`, `.css`, fonts (`.woff`, `.woff2`, `.ttf`, `.otf`), images (`.png`, `.jpg`, `.jpeg`, `.gif`, `.webp`), and font license text files (`*.txt` under `fonts/`, or any `LICENSE*` / `OFL*` file).
- Files under `roms/` are named `<romcode>.css`, where the ROM code looks like `<maker>.<abc>` (lowercase letters and digits, a dot, three characters), or `_all.css`.
- CSS must not use `@import` or load remote resources (`http://`, `https://`, `//`). Inline `data:image/...` URIs, such as small SVG patterns, are allowed.
- Every file a CSS `url()` points to must be inside the pack, relative to the CSS file.
- No JavaScript. A skin only changes how things look.

Source folders in `packs/` have the same layout, unpacked. `tools/pack_dsc.py` turns a source folder into a `.dsc`.

## 2. dsc.manifest

```json
{
  "code": "kronos.det",
  "name": "DETECTIVE",
  "version": 7,
  "scheme": "light",
  "builtin": false,
  "set": "ABUJO detective log book",
  "preview": ["#9d8462", "#f3ead5", "#a1352a", "#e6d09c", "#1c2433"]
}
```

| Field | Required | Meaning |
|---|---|---|
| `code` | yes | Stable skin id, `<maker>.<abc>`: lowercase letters or digits, a dot, then three characters. ROMs and the desk refer to a skin by this code. |
| `name` | yes | Display name, 1 to 64 characters from letters, digits, `.`, `_` and `-` (no spaces). Also used as the installed folder name, `<name>.dsc`. |
| `version` | no | Integer, default 1. Bump it whenever the skin changes; the loader adds it to every skin URL as `?v=`, so pages pick up the new files. |
| `scheme` | no | `light` or `dark`. Tells ROMs whether the skin is a light or dark look. |
| `builtin` | no | `true` only for skins shipped inside rom-deck-surface (`DEX_DARK`, `DEX_LIGHT`). Packs use `false`. |
| `set` | no | Short description of the look. |
| `preview` | no | Up to 8 hex colors shown as the skin's swatch strip in the Skins dialog. |
| `tints` | no | Names of the colorways the skin offers, for information. The CSS declares them (see section 6). |

## 3. How a page gets painted

ROMs and the Surface load `dsc-load.js` from the ROM DECK skin server:

```html
<script src="http://127.0.0.1:43170/skins/dsc-load.js" data-rom="cc.tfc" data-pick></script>
```

When a skin is painted, the loader puts `data-dsc-skin`, `data-theme="<NAME>"`, `data-scheme` and `data-dsc-pick` on `<html>`, then links these stylesheets in order:

| Order | File | Purpose |
|---|---|---|
| 1 | `cc.dex/dex-base.css` | Every token with a default, plus the shared components. Always from the built-in DEX_DARK skin. |
| 2 | `cc.dex/dex-shell.css` | The shared shell: title bar, window buttons, buttons, fields, tabs and cabinet pieces, drawn from role tokens. |
| 3 | `cc.dex/makers.css` | Maker accent colors, unless the skin turns them off. |
| 4 | `<skin>/tokens.css` | The skin's palette. |
| 5 | `<skin>/roms/_all.css` | Optional skin-wide extras worn by every ROM. |
| 6 | `<skin>/roms/<romcode>.css` | Optional flourishes for this one ROM. |

Under **Rom's own look** (`data-theme="native"`) none of these are linked, so the ROM's own CSS is the whole look. Every paint fires a `dsc:change` event on `document` with `{ code, name, scheme, native }`.

Skin files are served at `/skins/<code>/<file>`, for example `/skins/kronos.det/tokens.css`.

## 4. CSS tokens

All shared tokens are named `--dex-*`. The base defines each one inside `:where(:root)`, so any skin overrides it.

### Core tokens

| Need | Token |
|---|---|
| Desk / app background | `--dex-bg`, optional texture `--dex-bg-image` |
| Main panel, page, paper | `--dex-surface`, `--dex-surface-image`, `--dex-paper` |
| Raised panel, hover card | `--dex-surface-2` |
| Inputs, wells, code areas | `--dex-surface-sunk` |
| Title bars, strips, menus | `--dex-chrome`, text `--dex-chrome-ink` |
| Text | `--dex-ink`, `--dex-ink-soft`, `--dex-mute`, `--dex-ink-faint` |
| Lines | `--dex-border`, `--dex-border-soft`, `--dex-border-w` |
| Accent | `--dex-accent`, `--dex-accent-2`, `--dex-accent-ink`, `--dex-accent-wash`, `--dex-focus` |
| Status | `--dex-good`, `--dex-warn`, `--dex-bad`, `--dex-info` |
| Tag palette | `--dex-tag-1` ... `--dex-tag-8` |
| Fonts | `--dex-font`, `--dex-font-display`, `--dex-font-hand`, `--dex-font-mono`, `--dex-font-chip` |
| Shape | `--dex-radius`, `--dex-radius-sm` |
| Shadows | `--dex-shadow-tint`, `--dex-drop-shadow`, `--dex-pop-shadow`, `--dex-sheet-shadow` |
| Grid | `--dex-grid`, `--dex-grid-major` |

### Derived tokens

The built-in skins also set a derived set (about 87 tokens): `--dex-cap-*` for the window title bar, `--dex-menu-*`, `--dex-strip-*`, `--dex-panel*`, `--dex-btn-*`, `--dex-field-*`, `--dex-chip-*`, `--dex-scroll-*`, accent alphas such as `--dex-accent-a16`, and window shadows. Core tokens fall back to these, so an older skin still fills the core. A pack's `tokens.css` normally sets the derived set in full.

### Role tokens

ROMs paint with **role tokens** (`--dex-role-*`). A role says what a surface is for: app background, panel, card, field, pop-up, selection, title bar with its spine, tape and stamp, window buttons, buttons, tabs, cabinet drawers, slips, pins, stamps, menus and the desk. The base maps each role from the core tokens, which gives the DEX_DARK and DEX_LIGHT answer. A skin answers the roles it wants to change in its own `:root`, either in `tokens.css` or, in the packs here, in `roms/_all.css`. Because the shared shell draws from roles only, answering the roles once restyles every ROM that reads them. `--dex-role-glow` (default `transparent`) is the bloom color of a lit screen; PHOSPHOR_TERMINAL answers it.

A skin may also define its own palette, such as DETECTIVE's `--det-*` or PHOSPHOR_TERMINAL's `--phx-*`, and build its role answers from it.

## 5. Fonts

- A skin can use system fonts by name, or declare `@font-face` with `local()` or a bundled font file.
- Bundled fonts live in `fonts/` and are referenced relative to the CSS file: `url("fonts/VT323-Regular.woff2")`.
- Ship each bundled font's license text next to it. In these packs: IBM Plex Mono, Libre Baskerville and VT323 under the SIL Open Font License 1.1, and Special Elite under the Apache License 2.0.
- Faces named but not bundled fall back through the font stack to whatever the machine has.

## 6. Tints: one skin, several colorways

A skin can offer several colorways. It lists them in its CSS, first one is the default:

```css
:root { --dex-tints: green red amber blue; --dex-tint-label: "Phosphor"; }
```

While that skin is painted, the loader puts `data-dsc-tint="<one>"` and `data-dsc-tints="<all>"` on `<html>`. The skin answers `:root[data-dsc-tint="red"] { ... }`, ideally by swapping only its own palette. The chosen tint is kept per window in localStorage (`dsc-tint:<skin code>`); otherwise the desk's tint is used, then the first. PHOSPHOR_TERMINAL has green, red, amber and blue; BAR-B has day, night and hot; PUFF-E has day and night.

## 7. Choosing and installing skins

**rom-deck-surface.** The Surface keeps the active desk skin in `active.json` in the installed-skins folder. The Skins dialog (dock menu, then **Skins**) lists the built-in skins and every installed pack, and **Install .dsc…** installs a downloaded `.dsc`. Built-in skins ship with rom-deck-surface; installed packs go to the installed-skins folder (`DeckHost/skins` under the user's local application data, or the folder named by `DECK_HOST_SKINS`). Each installed pack is unpacked into a folder named `<name>.dsc`.

**ROMs.** With `data-pick` on its loader tag, a ROM gets a **Theme** menu:

- **Use system** (default): on the Surface desk the ROM follows the desk's skin; on its own it follows the system light/dark setting (light = DEX_LIGHT, dark = DEX_DARK).
- **A named skin** overrides the system choice for that ROM only.
- **Install a theme…** installs a `.dsc` and switches that ROM to it.

The per-ROM choice is kept in that window's localStorage (`dsc-pick:<romcode>`) and never changes the desk skin.

## 8. Making a skin

1. Copy a source folder in `packs/`, for example `NOTEBOOK`. In `dsc.manifest`, give it a new `code`, `name` and `scheme`, and set `version` to 1.
2. In `tokens.css`, set the palette. Answer the `--dex-role-*` roles that should differ from the defaults, in `tokens.css` or `roms/_all.css`.
3. `roms/_all.css` (optional) sets core tokens the derived set cannot express, such as `--dex-ink-soft`, `--dex-warn`, `--dex-tag-*`, fonts and `--dex-bg-image`. Add `--dex-makers: off;` to turn maker accents off for the skin.
4. `roms/<romcode>.css` (optional) holds flourishes for one ROM. Start selectors with `:root[data-dsc-skin]` and use that ROM's prefixed classes.
5. Check it with `python tools/skin_lint.py packs/<NAME>` and pack it with `python tools/pack_dsc.py packs/<NAME>`.
6. Install the `.dsc` and look at several ROMs under it. Switch skins on an open page and back; nothing should be left behind.
7. Bump `version` whenever the skin changes.

## 9. Tools

- `tools/skin_lint.py` checks skin packs (folders or `.dsc` archives): manifest fields, required files, allowed file types, `roms/` names, outside references, missing referenced files, and a license beside every bundled font. With no arguments it checks every pack in `packs/` and `dist/`. Given a ROM folder, it instead reports hard-coded colors, fonts, radii and shadows that a skin cannot reach.
- `tools/pack_dsc.py` packs a source folder into a `.dsc`, including font license files. `--no-licenses` leaves them out.
