"""Relay the laptop's one-percent excuse to the scorer.

pad1221 wants a single line: the excuse a dying laptop offers at 1%.
The staged line is checked against the 200-char gate here, then the
original text lands in the output directory, unmodified.
"""
import json
import os
import pathlib

LID = "u-pad1221-the-one-percent-excuse-81abf91a"
CEILING = 200


def scoop():
    tray = pathlib.Path(__file__).resolve().parent
    return (tray / "entry.txt").read_text(encoding="utf-8").strip()


def xray(line):
    ledger = []
    rules = (
        ("line is missing", lambda t: t == ""),
        ("crosses the ceiling", lambda t: len(t) > CEILING),
    )
    for label, probe in rules:
        if probe(line):
            ledger.append(label)
    return ledger


def unload(line):
    bay = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    bay.mkdir(parents=True, exist_ok=True)
    crate = bay / "entry.txt"
    crate.write_text(line + "\n", encoding="utf-8")
    return crate


def handoff():
    line = scoop()
    ledger = xray(line)
    manifest = {
        "lid": LID,
        "excuse": line,
        "under_ceiling": len(line) <= CEILING,
        "span": len(line),
        "spoken_words": len(line.split()),
        "ledger": ledger,
        "unloaded": False,
    }
    if not ledger:
        manifest["bay"] = str(unload(line))
        manifest["unloaded"] = True
    print(json.dumps(manifest))
    return 1 if ledger else 0


if __name__ == "__main__":
    raise SystemExit(handoff())
