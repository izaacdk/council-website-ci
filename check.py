from pathlib import Path

page = Path("index.html").read_text(encoding="utf-8")

required = [
    "<title>Housing repairs</title>",
    "<h1>Report a repair</h1>",
    '<html lang="en-GB">'
]

for item in required:
    if item not in page:
        print("Missing:", item)
        raise SystemExit(1)

print("All checks passed")
