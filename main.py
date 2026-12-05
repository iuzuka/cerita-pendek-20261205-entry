#!/usr/bin/env python3
"""Perahu Kertas untuk Ibu — make.fun entry.

Writes the short story (Indonesian, max 1000 characters) to
/output/entry.txt (UTF-8, mode 0644). The program exits non-zero
if the story is outside the 1-1000 character range. Deterministic:
the output is the same bytes on every run — no network, no
randomness, no date/time — so two runs produce byte-identical files
(verified with sha256sum/cmp).
"""

import os

STORY = (
    "Perahu Kertas untuk Ibu\n"
    "\n"
    "Setiap sore, Raka melipat perahu kertas di tepi sungai. Di setiap "
    "perahu ia menulis satu kalimat untuk Ibu, yang bekerja jauh di "
    "seberang laut: \"Ibu, aku juara kelas.\" \"Ibu, gigiku copot satu.\" "
    "\"Ibu, aku rindu.\"\n"
    "\n"
    "Perahu-perahu itu hanyut dan hilang di tikungan sungai. Tak pernah "
    "ada balasan. Tapi Raka terus melipat.\n"
    "\n"
    "Sore ini perahunya berbeda: ia menggambar rumah kecil beratap "
    "merah, dan menulis, \"Ibu, pulanglah. Aku sudah besar.\"\n"
    "\n"
    "Perahu itu berlayar melewati tikungan sungai, menembus badai, "
    "melintasi laut yang luas, sampai mengetuk jendela Ibu di kota "
    "yang jauh.\n"
    "\n"
    "Ibu membacanya sambil menangis, lalu mengepak tasnya.\n"
    "\n"
    "Saat fajar, Raka berdiri di tepi sungai — dan sebuah kapal besar "
    "muncul dari kabut. Ibu melambaikan tangan dari geladak."
)


def main():
    count = len(STORY)
    if not 1 <= count <= 1000:
        raise SystemExit(
            f"story length {count} characters is outside the 1-1000 range"
        )
    # Honour MAKEFUN_OUTPUT_DIR when the harness sets it (the grader
    # runs the entry with its own output directory); default /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({count} characters)")


if __name__ == "__main__":
    main()
