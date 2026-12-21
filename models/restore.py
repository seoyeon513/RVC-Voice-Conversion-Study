"""Reassemble original RVC archives, without loading any model."""
import argparse
import hashlib
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
BASE = "https://raw.githubusercontent.com/seoyeon513/RVC-Voice-Conversion-Study/main/models"
EXPECTED = {
    "100": "3254654adf36cea5224ebc9528e46d3e4fb6f0dad4d79bfa6fd327f45dd26e04",
    "200": "0478dff8d1c53ddb26a3bceda25e8fc04d9dd9a3009ba3effb1edf9ef010472b",
    "250": "1a7fb578797cb7ab91328db6445e12e39dadbb564c66c50c4e3ab9603d2afe0d",
}


def restore(epoch, download):
    name = epoch + "e"
    target = ROOT / (name + ".zip")
    if target.exists():
        if hashlib.sha256(target.read_bytes()).hexdigest() == EXPECTED[epoch]:
            print("Already verified:", target)
            return
        raise FileExistsError(f"Move the existing file first: {target}")

    digest = hashlib.sha256()
    with NamedTemporaryFile(dir=ROOT, delete=False) as output:
        tmp = Path(output.name)
    try:
        with tmp.open("wb") as output:
            for number in range(1, 9):
                part = f"{name}/{name}.zip.{number:03}"
                print(part)
                if (ROOT / part).is_file():
                    stream = (ROOT / part).open("rb")
                elif download:
                    stream = urlopen(f"{BASE}/{part}", timeout=90)
                else:
                    raise FileNotFoundError(f"Missing {part}. Use --download to fetch it.")
                with stream:
                    for block in iter(lambda: stream.read(1024 * 1024), b""):
                        output.write(block)
                        digest.update(block)
        if digest.hexdigest() != EXPECTED[epoch]:
            raise ValueError("SHA-256 mismatch. Check the eight parts.")
        os.link(tmp, target)
        print("Verified:", target)
    finally:
        tmp.unlink()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("epoch", choices=[*EXPECTED, "all"])
    parser.add_argument("--download", action="store_true", help="Fetch missing parts from GitHub")
    args = parser.parse_args()
    for item in (EXPECTED if args.epoch == "all" else [args.epoch]):
        restore(item, args.download)
