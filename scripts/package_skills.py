#!/usr/bin/env python3
"""Create one portable ZIP archive per selected skill."""
from __future__ import annotations

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from skilllib import ROOT, discover_skills


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skills", nargs="*", help="Skill folder names to package.")
    parser.add_argument("--all", action="store_true", help="Package every skill.")
    parser.add_argument("--output", type=Path, default=ROOT / "dist", help="Output directory.")
    args = parser.parse_args()

    available = {skill["directory"] for skill in discover_skills()}
    if args.all and args.skills:
        parser.error("Use either --all or skill names, not both.")
    selected = sorted(available if args.all else set(args.skills))
    if not selected:
        parser.error("Provide one or more skill names, or use --all.")
    unknown = sorted(set(selected) - available)
    if unknown:
        parser.error(f"Unknown skill name(s): {', '.join(unknown)}")

    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    for name in selected:
        folder = ROOT / name
        archive = output / f"{name}.zip"
        with ZipFile(archive, "w", ZIP_DEFLATED) as bundle:
            for path in sorted(folder.rglob("*")):
                if path.is_file() and not path.is_symlink():
                    bundle.write(path, path.relative_to(ROOT).as_posix())
        print(f"Packaged {name} -> {archive}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
