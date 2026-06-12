import shutil
import subprocess
import sys
from pathlib import Path
from os import environ


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "paper" / "figures" / "final-flow.drawio"
OUTPUTS = {
    "svg": ROOT / "paper" / "figures" / "final-flow.svg",
    "pdf": ROOT / "paper" / "figures" / "final-flow.pdf",
}

DRAWIO_CANDIDATES = [
    environ.get("DRAWIO_EXE"),
    r"D:\Program Files\flow chart\draw.io.exe",
    r"D:\Program Files\flow chart\diagrams.net.exe",
    shutil.which("draw.io"),
    shutil.which("drawio"),
    shutil.which("diagrams.net"),
]


def find_drawio() -> Path:
    for candidate in DRAWIO_CANDIDATES:
        if not candidate:
            continue
        path = Path(candidate)
        if path.exists():
            return path
    print("[FAIL] draw.io executable not found.")
    print("Set DRAWIO_EXE or install draw.io Desktop in D:\\Program Files\\flow chart.")
    sys.exit(1)


def export_format(exe: Path, fmt: str) -> None:
    if fmt not in OUTPUTS:
        print(f"[FAIL] Unsupported format: {fmt}")
        sys.exit(1)
    if not SOURCE.exists():
        print(f"[FAIL] Source file not found: {SOURCE}")
        sys.exit(1)

    output = OUTPUTS[fmt]
    output.parent.mkdir(parents=True, exist_ok=True)

    command = [
        str(exe),
        "--export",
        "--format",
        fmt,
        "--output",
        str(output),
        str(SOURCE),
    ]
    if fmt == "pdf":
        command.insert(2, "--crop")

    subprocess.run(command, check=True)
    print(f"[OK] {SOURCE.relative_to(ROOT)} -> {output.relative_to(ROOT)}")


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    formats = ["svg", "pdf"] if mode == "all" else [mode]
    exe = find_drawio()
    print(f"[draw.io] {exe}")
    for fmt in formats:
        export_format(exe, fmt)


if __name__ == "__main__":
    main()
