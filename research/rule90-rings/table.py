"""Fill the table at the end of the post from single.txt (widths 3-64), so the page has the numbers as text."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
POST = HERE.parent.parent / "site" / "src" / "posts" / "width-is-a-clock.html"

rows = []
for line in (HERE / "single.txt").read_text().split("\n"):
    if not line.strip():
        continue
    n, mu, lam = map(int, line.split())
    if n < 3:
        continue
    if n & (n - 1) == 0:
        rows.append(f"<tr><td>{n}</td><td>{mu}</td><td>none: blank by step {mu}</td></tr>")
    else:
        rows.append(f"<tr><td>{n}</td><td>{mu}</td><td>{lam:,}</td></tr>")

text = POST.read_text()
new, count = re.subn(r"(<tbody>\s*<!--.*?-->).*?(\s*</tbody>)",
                     lambda m: m.group(1) + "\n      " + "\n      ".join(rows) + m.group(2), text, flags=re.S)
assert count == 1, "table body not found"
POST.write_text(new)
print(len(rows), "rows")
