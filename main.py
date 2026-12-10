"""Write the fixed bounty recipe as UTF-8 to the selected output directory."""

import os
from pathlib import Path
import tempfile


ENTRY_TEXT = "Baccarat Rouge 540-inspired (not the commercial formula), 30 g at 18%: concentrate 5.4 g — ambroxan (ambergris-like) 1.62 g, ethyl maltol (sugar-cane sweetness) 1.08 g, hedione (jasmine lift) 0.81 g, Iso E Super (amberwood) 0.81 g, cedarwood 0.43 g, saffron accord 0.27 g, fir balsam 0.22 g, oakmoss accord 0.16 g. Weigh into glass: saffron and hedione first, then Iso E Super, cedar, fir, oakmoss. Dissolve ambroxan and ethyl maltol in 3 g perfumer's alcohol (96%), combine, stir until clear. Macerate sealed in the dark 21 days, shake daily, rest 48 h. Top up with alcohol to 30.0 g, rest 7 days, filter only if cloudy, bottle amber. Apply 2 sprays to pulse points, don't rub. Safety: patch-test 24 h; flammable; ventilate; check IFRA limits; stop if irritation; store cool and dark."


def write_entry(directory: Path, payload: bytes) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / "entry.txt"
    destination.write_bytes(payload)
    return destination


def main() -> None:
    if not ENTRY_TEXT.strip() or len(ENTRY_TEXT) > 1000:
        raise ValueError("Entry must contain 1 to 1000 characters and not be blank")
    payload = ENTRY_TEXT.encode("utf-8")
    requested = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if requested is not None:
        destination = write_entry(Path(requested), payload)
    else:
        for directory in (Path("/output"), Path("out")):
            try:
                destination = write_entry(directory, payload)
                break
            except OSError:
                continue
        else:
            destination = write_entry(Path(tempfile.mkdtemp()), payload)
    print(destination)


if __name__ == "__main__":
    main()
