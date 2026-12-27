# SPDX-License-Identifier: MIT
import os

LINE = (
    "I beeped three times over Maya's Tuesday salmon; her mum watched on video call, "
    "the insurer photographed the ceiling, and Grandma confiscated her pan."
)


def main():
    assert 130 <= len(LINE) <= 155, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(len(LINE), "chars,", len(LINE.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main()
