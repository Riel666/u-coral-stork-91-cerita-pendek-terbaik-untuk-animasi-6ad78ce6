#!/usr/bin/env python3
"""One short story of at most 1000 characters, written to be turned into an AI animation: a complete story with characters, events and a turn that lands.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "Di Pasar Senja, bayangan bisa disewakan. Setiap pagi, Dara menempelkan bayangannya ke dinding kios, seperti perangko, lalu menukarnya dengan sekarung beras untuk Ibu, yang batuknya tak pernah sembuh. Siang hari bayangannya bekerja di kios orang lain: mengangkat karung, menyapu lantai, menari di bawah lampu neon ketika pemiliknya tertawa. Suatu malam bayangan itu tidak pulang. Dara mencarinya ke gang-gang sempit, memanggil namanya sendiri ke dalam sumur. Di ujung gang terakhir, ia menemukannya duduk di samping ranjang Ibu, memegangi tangan Ibu yang dingin — dan untuk pertama kalinya, bayangan itu menangis. Dara tidak marah. Ia duduk di sisi lain ranjang dan berbisik, ‘Terima kasih sudah pulang lebih dulu.’ Sejak malam itu, bayangan Dara tidak pernah disewakan lagi."


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
