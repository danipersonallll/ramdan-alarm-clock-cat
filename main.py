#!/usr/bin/env python3
"""Wake the Cat: delivers the bundled alarm-clock picture."""
import os
import shutil


def ring_bells() -> None:
    # The picture carries the joke; no text anywhere in the frame.
    bedroom = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(bedroom, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    portrait = os.path.join(here, "picture.jpg")
    pillow = os.path.join(bedroom, "entry.png")
    shutil.copyfile(portrait, pillow)


if __name__ == "__main__":
    ring_bells()
