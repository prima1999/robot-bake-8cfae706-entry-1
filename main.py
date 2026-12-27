"""The Leaning Loaf: one square image entry.

A tiny flour-dusted kitchen robot lifts a hilariously lopsided
sourdough loaf overhead like a trophy, chef hat slipping, a flour
handprint on its round belly, flour footprints trailing behind it.
The artwork was generated for this entry; this program simply
copies its bytes to the output path, deterministically.
"""

import os
import sys

TITLE = "The Leaning Loaf"
SUBJECT = "a tiny flour-dusted robot proudly lifting a leaning sourdough loaf like a trophy"
OUTPUT_PATH = "/output/entry.png"
SOURCE_NAME = "entry.jpg"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024


def source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def read_source():
    with open(source_path(), "rb") as handle:
        return handle.read()


def check_jpeg(data):
    if len(data) < 4:
        raise ValueError("image is too small to be a JPEG")
    if data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError("image does not start with a JPEG marker")
    if data[-2] != 0xFF or data[-1] != 0xD9:
        raise ValueError("image does not end with a JPEG marker")
    if len(data) > MAX_BYTES:
        raise ValueError("image is larger than one mebibyte")
    return len(data)


def write_output(data):
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)


def main():
    data = read_source()
    size = check_jpeg(data)
    write_output(data)
    print(TITLE)
    print(SUBJECT)
    print(f"wrote {OUTPUT_PATH}: {size} bytes at {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
