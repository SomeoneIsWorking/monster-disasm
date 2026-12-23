#!/usr/bin/env python3
"""Assemble the USA version, compare it with your own ROM, and check config/symbols/ against the labels.

    python3 tools/check_build.py <asm6f> <rom.nes>

Output goes to build/ (ignored by git). The iNES header's unused bytes may differ; everything after it must not.
"""

import re
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANK = 0x4000
SYMBOL = re.compile(r"^(\w+) = 0x([0-9A-F]+);")


def main() -> int:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    build = ROOT / "build"
    build.mkdir(exist_ok=True)
    # asm6f takes an argument that starts with "/" for an option, so the output path stays relative.
    subprocess.run([sys.argv[1], "-q", "-m", "monster.asm", "build/usa.nes"], cwd=ROOT, check=True)
    ours, user = (build / "usa.nes").read_bytes()[16:], Path(sys.argv[2]).read_bytes()[16:]
    if ours != user:
        first = next((i for i, (a, b) in enumerate(zip(ours, user, strict=False)) if a != b), min(len(ours), len(user)))
        sys.exit(f"the build differs from the ROM, first at payload offset 0x{first:X}")

    labels = {}
    for line in (build / "usa.mlb").read_text(errors="replace").splitlines():
        kind, address, name, *_ = [*line.split(":", 3), "", ""]
        if kind == "NesPrgRom" and name:
            labels[name] = int(address.split("-")[0], 16)
    variables = {}
    for line in (ROOT / "vars.asm").read_text(encoding="latin-1").splitlines():
        if match := re.match(r"(\w+)\s+\.equ\s+\$([0-9A-Fa-f]+)\s*$", line.strip()):
            variables[match[1]] = int(match[2], 16)

    count, wrong = 0, []
    for path in sorted((ROOT / "config/symbols").glob("*.txt")):
        for match in filter(None, map(SYMBOL.match, path.read_text().splitlines())):
            name, address = match[1], int(match[2], 16)
            if path.stem == "ram":
                found = variables.get(name)
            else:
                offset = labels.get(name)
                bank = int(path.stem.removeprefix("prg"))
                base = 0xC000 if bank == 7 else 0x8000
                found = None if offset is None else offset - bank * BANK + base
            count += 1
            if found != address:
                wrong.append(f"{path.name}: {name} is {'no label' if found is None else f'0x{found:04X}'}")
    if wrong:
        sys.exit("\n".join(wrong))
    print(f"payload equals the ROM (CRC32 {zlib.crc32(ours):08X}); {count} names agree with the disassembly")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
