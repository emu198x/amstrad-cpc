#!/usr/bin/env python3
"""Build synthetic, fully-free firmware images that prove a machine boots.

The Amstrad CPC manufacturer ROM cannot be copied to a public CI runner. So
the claim that matters most — "does this machine start at all" — is the
one public CI can least often check.

A synthetic firmware image answers a weaker but real version of it. The
machine crate takes its ROM as bytes, so the ROM socket can hold code this
project wrote. That proves the reset vector is fetched, the ROM is readable
where the memory map says it is, the CPU executes, the video hardware takes
its programming, and a frame reaches the framebuffer.

**It does not prove the manufacturer's firmware boots.** That is a different
and stronger claim, available only where the real ROM may be distributed.
The two should be worded differently wherever they are reported.

The CPC has a 6845 whose registers are all zero at reset, so no display
exists until the firmware builds one. The program is therefore mostly CRTC
setup. The register values are an ordinary text-mode screen; they are not
tuned, because the claim is that the machine runs and paints, not that it
paints correctly.

Each image is paired with a control image that spins immediately without
touching any hardware. The control is what "the firmware never ran" looks
like, and it renders black. That is the comparison the expected colour is
chosen against; it is not guesswork about what a hung machine would show.

Run with no arguments to write the images; `--check` rebuilds and compares
instead, for CI.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _z80_rom(program: bytes, size: int = 0x2000) -> bytes:
    """A Z80 ROM at $0000 — reset lands on the first byte, no vector needed."""
    rom = bytearray(b"\xFF" * size)
    rom[:len(program)] = program
    return bytes(rom)


CPC_CRTC = [
    (0, 63), (1, 40), (2, 46), (3, 0x8E), (4, 38), (5, 0),
    (6, 25), (7, 30), (8, 0), (9, 7), (12, 0x30), (13, 0x00),
]


def amstrad_cpc() -> bytes:
    """Amstrad CPC, 32 KiB firmware — the lower 16 KiB ROM sits at `$0000`.

    The 6845 is addressed through port `$BCxx` (register select) and `$BDxx`
    (data), the Gate Array through `$7Fxx`. `OUT (C),A` is used throughout
    rather than `OUT (n),A`: the latter puts the accumulator on the high
    address byte and would send the port number as the data.

    Power-on RAM is zero, so every pixel is pen 0. Setting pen 0 and the
    border to the same colour floods the frame without touching video RAM.
    """
    code = bytearray([0xF3, 0x0E, 0x00])                     # di ; ld c,0
    for reg, val in CPC_CRTC:
        code += bytes([0x06, 0xBC, 0x3E, reg, 0xED, 0x79])   # select
        code += bytes([0x06, 0xBD, 0x3E, val, 0xED, 0x79])   # data
    code += bytes([0x06, 0x7F])                              # ld b,$7F
    for value in (0x00, 0x46, 0x10, 0x46, 0x80):
        # pen 0, its colour, the border, its colour, then mode/ROM select.
        code += bytes([0x3E, value, 0xED, 0x79])
    code += bytes([0x18, 0xFE])                              # jr $
    return _z80_rom(bytes(code), 0x8000)


def amstrad_cpc_control() -> bytes:
    """The same socket, spinning immediately. Renders black."""
    return _z80_rom(bytes([0xF3, 0x18, 0xFE]), 0x8000)


IMAGES = {
    "amstrad-cpc.rom": amstrad_cpc,
    "amstrad-cpc-control.rom": amstrad_cpc_control,
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=HERE)
    parser.add_argument(
        "--check",
        action="store_true",
        help="rebuild and compare with the committed images instead of writing",
    )
    args = parser.parse_args()

    drifted = []
    for name, build_image in IMAGES.items():
        path = args.out_dir / name
        image = build_image()
        if args.check:
            current = path.read_bytes() if path.exists() else b""
            if current != image:
                drifted.append(name)
        else:
            path.write_bytes(image)
            print(f"wrote {path} ({len(image)} bytes)")

    if drifted:
        print(f"synthetic firmware has drifted: {', '.join(drifted)}", file=sys.stderr)
        print(f"Run `python3 {Path(__file__).name}` and commit.", file=sys.stderr)
        return 1
    if args.check:
        print(f"synthetic firmware images are current ({len(IMAGES)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
