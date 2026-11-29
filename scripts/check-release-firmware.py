#!/usr/bin/env python3
"""Check the official firmware matrix and its v1.2.0 encoder migration."""
from pathlib import Path
from struct import unpack_from
import sys


def read_application(file):
    uf2 = file.read_bytes()
    if not uf2 or len(uf2) % 512:
        raise SystemExit(f"{file.name}: invalid UF2 length")
    application = bytearray()
    blocks = len(uf2) // 512
    for offset in range(0, len(uf2), 512):
        first, second, flags, address, size, index, total, family = unpack_from("<8I", uf2, offset)
        valid = (
            (first, second, flags, family) == (0x0A324655, 0x9E5D5157, 0x2000, 0xADA52840)
            and (size, index, total) == (256, offset // 512, blocks)
            and address == 0x26000 + len(application)
            and address + size <= 0xAD000
            and unpack_from("<I", uf2, offset + 508)[0] == 0x0AB16F30
        )
        if not valid:
            raise SystemExit(f"{file.name}: invalid application block {offset // 512}")
        application.extend(uf2[offset + 32:offset + 32 + size])
    return application


def main():
    base = bytes.fromhex("bb8ebaf37f23be631aec02a7476dee2c")
    display = bytes.fromhex("e400d299f657e0411e95c1aee2f82701")
    images = {
        "sweep_left": base,
        "sweep_left_display": display,
        "sweep_left_trackpad": base,
        "sweep_left_display_trackpad": display,
        "sweep_right": None,
        "sweep_right_trackpad": None,
        "settings_reset": None,
    }
    root = Path(sys.argv[1])
    if {path.stem for path in root.glob("*.uf2")} != images.keys():
        raise SystemExit("The artifact does not contain the official Sweep Pro UF2 matrix")
    for name, signature in images.items():
        app = read_application(root / f"{name}.uf2")
        if signature is not None and signature not in app:
            raise SystemExit(f"{name}.uf2: missing v1.2.0 encoder storage signature {signature.hex()}")
        print(f"{name}.uf2 verified")


if __name__ == "__main__":
    main()
