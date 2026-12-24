"""Run both labs and verify their intentional failures and local Markdown links."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
for dirname, script, good, bad in (
    ("01-refund-agent", "lab.py", "6/6 passed", "4/6 passed"),
    ("02-booking-agent", "booking.py", "5/5 passed", "4/5 passed"),
):
    path = ROOT / "labs" / dirname
    for flags, code, expected in (([], 0, good), (["--variant", "regression"], 1, bad)):
        result = subprocess.run([sys.executable, script, *flags], cwd=path,
                                capture_output=True, text=True)
        print(result.stdout, end="")
        if result.returncode != code or expected not in result.stdout:
            raise SystemExit(result.stderr or f"Unexpected {dirname} result")
    subprocess.run([sys.executable, "-m", "unittest", "discover", "-v"],
                   cwd=path, check=True)

for md in ROOT.rglob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)", md.read_text(encoding="utf-8")):
        rel = url.split("#")[0]
        if "://" not in url and rel and not (md.parent / rel).exists():
            raise SystemExit(f"Broken link in {md.relative_to(ROOT)}: {url}")
print("Both labs and local Markdown links passed verification.")
