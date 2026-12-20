"""Create a standalone Product Shot gallery from an ordered UTF-8 CSV."""
import argparse
import base64
import csv
import json
from pathlib import Path


def build(manifest, output):
    root = manifest.resolve().parent
    template = Path(__file__).with_name("gallery.html").read_text(encoding="utf8")
    items = []
    with manifest.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not {"file", "name", "category"}.issubset(reader.fieldnames or []):
            raise ValueError("Expected CSV columns: file,name,category,spec")
        for row in reader:
            file = (root / row["file"]).resolve()
            if root not in file.parents or not file.is_file():
                raise ValueError(f"Row {reader.line_num}: expected a local image under the CSV folder")
            raw = file.read_bytes()
            if raw.startswith(b"\x89PNG\r\n\x1a\n"):
                mime = "image/png"
            elif raw.startswith(b"\xff\xd8\xff"):
                mime = "image/jpeg"
            elif raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
                mime = "image/webp"
            else:
                raise ValueError(f"Row {reader.line_num}: expected PNG, JPEG or WebP")
            item = {k: (row.get(k) or "").strip() for k in ("name", "category", "spec")}
            if not item["name"] or not item["category"]:
                raise ValueError(f"Row {reader.line_num}: missing name or category")
            item["src"] = f"data:{mime};base64," + base64.b64encode(raw).decode("ascii")
            items.append(item)
    if not items:
        raise ValueError("Empty catalog")
    marker = 'id="items">[]</script>'
    if template.count(marker) != 1:
        raise ValueError("Use the original gallery.html as the template")
    payload = json.dumps(items, ensure_ascii=False).replace("<", r"\u003c")
    with output.open("x", encoding="utf8") as stream:
        stream.write(template.replace(marker, 'id="items">' + payload + '</script>'))
    print(f"{len(items)} products → {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.manifest, args.output)
