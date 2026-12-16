"""Generate leetcode.svg: a progress card for a LeetHub-synced LeetCode repo.

Works with LeetHub-3.0's layout, where each accepted problem gets its own folder:
    0001-two-sum/
        0001-two-sum.py
        README.md        <- problem statement; holds the difficulty (Easy/Medium/Hard)

Problems are grouped by difficulty, one green square per solved problem.
Same look as the Deep-ML and NeetCode cards (light and dark mode, Departure Mono font).
Standard library only. Run from the repo root:  python scripts/leetcode_card.py
"""

import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(".")
OUT = ROOT / "leetcode.svg"
SKIP = {"scripts", "docs", ".github"}
TITLE = "Algorithms Practice · LeetCode"
ORDER = ["Easy", "Medium", "Hard", "Unsorted"]
CODE_EXT = {".py", ".js", ".ts", ".java", ".cpp", ".c", ".cs", ".go", ".rs",
            ".kt", ".swift", ".sql", ".rb", ".php", ".scala", ".dart", ".sh"}
DIFF_RE = re.compile(r"\b(Easy|Medium|Hard)\b")

WIDTH = 880
PAD = 20
CELL = 7
GAP = 2
STEP = CELL + GAP
PER_ROW = (WIDTH - 2 * PAD + GAP) // STEP
FONT = 'font-family="Departure Mono,ui-monospace,monospace"'

# Departure Mono by Helena Zhang, SIL Open Font License 1.1 (basic Latin subset).
FONT_B64 = (
    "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"
)

FONT_FACE = (
    "@font-face{font-family:'Departure Mono';"
    f"src:url(data:font/woff2;base64,{FONT_B64}) format('woff2');}}"
)


def difficulty(folder):
    """Read Easy/Medium/Hard from the problem's README (or its parent folder name)."""
    readme = folder / "README.md"
    if readme.exists():
        m = DIFF_RE.search(readme.read_text(encoding="utf-8", errors="ignore"))
        if m:
            return m.group(1)
    if folder.parent.name in ORDER:  # layouts that sort into Easy/ Medium/ Hard/ folders
        return folder.parent.name
    return "Unsorted"


def collect():
    counts = {}
    for folder in ROOT.rglob("*"):
        if not folder.is_dir() or any(p.startswith(".") or p in SKIP for p in folder.parts):
            continue
        if any(f.is_file() and f.suffix in CODE_EXT for f in folder.iterdir()):
            d = difficulty(folder)
            counts[d] = counts.get(d, 0) + 1
    return [(d, counts[d]) for d in ORDER if counts.get(d)]


def build(groups):
    out = [f'<text x="{PAD}" y="34" class="tx" font-size="22" {FONT}>{escape(TITLE)}</text>']
    y = 70
    for name, solved in groups:
        out.append(f'<text x="{PAD}" y="{y}" class="tx" font-size="11" {FONT}>{escape(name)}</text>')
        out.append(
            f'<text x="{WIDTH - PAD}" y="{y}" class="dim" font-size="11" text-anchor="end" {FONT}>'
            f"{solved} solved</text>"
        )
        y += 8
        for i in range(solved):
            x = PAD + (i % PER_ROW) * STEP
            ry = y + (i // PER_ROW) * STEP
            out.append(f'<rect x="{x}" y="{ry}" width="{CELL}" height="{CELL}" rx="1.5" class="e"/>')
        rows = (solved + PER_ROW - 1) // PER_ROW
        y += rows * STEP + 22

    total = sum(n for _, n in groups)
    if not groups:
        out.append(f'<text x="{PAD}" y="{y}" class="dim" font-size="11" {FONT}>No problems synced yet</text>')
        y += 22
    word = "problem" if total == 1 else "problems"
    out.append(f'<text x="{PAD}" y="{y}" class="dim" font-size="11" {FONT}>{total} {word} solved on LeetCode</text>')
    height = y + 10

    head = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img" aria-label="LeetCode progress: {total} {word} solved">
<style>
  {FONT_FACE}
  .bg{{fill:#ffffff}}.tx{{fill:#18181b}}.dim{{fill:#71717a}}.e{{fill:#15a349}}
  @media (prefers-color-scheme:dark){{
    .bg{{fill:#0b0b0d}}.tx{{fill:#fafafa}}.dim{{fill:#8b8b95}}.e{{fill:#34d27b}}
  }}
</style>
<rect width="{WIDTH}" height="{height}" class="bg"/>"""
    return head + "\n" + "\n".join(out) + "\n</svg>\n"


if __name__ == "__main__":
    OUT.write_text(build(collect()), encoding="utf-8")
    print(f"Wrote {OUT}")
