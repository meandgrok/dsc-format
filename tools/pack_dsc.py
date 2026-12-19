#!/usr/bin/env python3
"""Pack a .dsc skin source folder into an installable .dsc (a zip with dsc.manifest at its root).

    python tools/pack_dsc.py packs/DETECTIVE                 -> dist/DETECTIVE.dsc
    python tools/pack_dsc.py packs/DETECTIVE out/X.dsc
    python tools/pack_dsc.py --all                           -> repack every folder in packs/ into dist/
    python tools/pack_dsc.py --all --no-licenses             -> leave font license files out of the archives

By default the archive holds dsc.manifest, every .css, font and image file, plus the font
license files (fonts/*.txt, OFL*.txt, LICENSE*.txt) that ship with bundled fonts.
The ROM DECK installer accepts only css, fonts and images inside a .dsc, so a pack that
bundles fonts should be installed by copying its unpacked folder from packs/ into the
installed-skins folder, or packed with --no-licenses for Install .dsc...
"""
from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOWED = {".css", ".woff", ".woff2", ".ttf", ".otf", ".png", ".jpg", ".jpeg", ".gif", ".webp"}
FIXED_DATE = (2026, 1, 1, 0, 0, 0)


def is_license(f: Path) -> bool:
    if f.suffix.lower() != ".txt":
        return False
    n = f.name.lower()
    return f.parent.name.lower() == "fonts" or n.startswith(("ofl", "license", "licence"))


def pack(src: Path, out: Path, licenses: bool = True) -> Path:
    if not (src / "dsc.manifest").is_file():
        raise SystemExit(f"{src}: dsc.manifest missing")
    man = json.loads((src / "dsc.manifest").read_text(encoding="utf-8"))
    if not (src / "tokens.css").is_file():
        raise SystemExit(f"{src}: tokens.css missing")
    files = [src / "dsc.manifest"] + sorted(
        f for f in src.rglob("*")
        if f.is_file() and (f.suffix.lower() in ALLOWED or (licenses and is_license(f))))
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(out.suffix + ".tmp")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files:
            info = zipfile.ZipInfo(f.relative_to(src).as_posix(), date_time=FIXED_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, f.read_bytes())
    tmp.replace(out)
    print(f"{out}  ({man.get('name')} {man.get('code')} v{man.get('version')}, {len(files)} files)")
    return out


def resolve(p: str) -> Path:
    path = Path(p)
    if path.is_absolute() or path.exists():
        return path
    for base in (ROOT / "packs", ROOT):
        if (base / p).exists():
            return base / p
    return path


def main(argv: list[str]) -> int:
    licenses = "--no-licenses" not in argv
    args = [a for a in argv if not a.startswith("--")]
    if "--all" in argv:
        packs = sorted(d for d in (ROOT / "packs").iterdir() if (d / "dsc.manifest").is_file())
        outdir = Path(args[0]) if args else ROOT / "dist"
        for d in packs:
            pack(d, outdir / f"{d.name}.dsc", licenses)
        return 0
    if not args:
        raise SystemExit(__doc__)
    src = resolve(args[0])
    out = Path(args[1]) if len(args) > 1 else ROOT / "dist" / f"{src.name}.dsc"
    pack(src, out, licenses)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
