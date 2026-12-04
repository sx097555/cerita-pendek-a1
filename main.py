#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — entry writer.

Writes the chosen short story (Indonesian, <= 1000 chars) to
/output/entry.txt (UTF-8). The story: an old lantern maker lights his
last lantern — the same red-lantern design his late wife painted fifty
years ago — and watches it rise to join hundreds of others over the
rice fields.
"""

import os

STORY = (
    "Di ujung desa, Pak Darman menyalakan lampion terakhirnya. Tujuh puluh tahun ia membuat "
    "lampion dari kertas minyak dan bambu, dan malam ini, untuk pertama kalinya, tangannya "
    "gemetar. Lampion itu berwarna merah delima, bergambar seekor burung camar yang terbang "
    "menuju bulan \u2014 sama seperti yang pernah dibuat istrinya, Ratna, lima puluh tahun lalu, "
    "sebelum ia pergi. \"Satu kali lagi,\" bisik Darman. Ia mengangkat lampion ke langit. Api "
    "kecil di dalamnya berdenyut seperti jantung. Angin malam mendorongnya naik, pelan, pelan, "
    "hingga bergabung dengan ratusan lampion lain yang berkilau seperti kunang-kunang raksasa "
    "di atas sawah. Di bawah, anak-anak bersorak dan menunjuk ke langit, wajah mereka "
    "diterangi cahaya keemasan. Darman tersenyum. Ia tahu lampionnya akan padam sebelum fajar, "
    "tapi malam ini, untuk sesaat, seluruh desa melihat langit menyala \u2014 dan Ratna, di suatu "
    "tempat, pasti tersenyum juga."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = STORY.strip()
    assert 1 <= len(text) <= 1000, f"story length {len(text)} out of range"
    assert text.strip(), "story must not be blank"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
