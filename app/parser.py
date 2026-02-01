from lxml import etree
import re

NUMBER_REGEX = re.compile(r"-?\d+(?:\.\d+)?")

def extract_gridlines(svg_bytes: bytes):
    # Decode safely (handles BOM on Windows)
    try:
        svg_text = svg_bytes.decode("utf-8-sig")
        root = etree.fromstring(svg_text.encode("utf-8"))
    except Exception as e:
        raise ValueError(f"Invalid SVG file: {e}")

    raw_gridlines = []

    for element in root.iter():
        if not isinstance(element.tag, str):
            continue

        if not element.tag.lower().endswith("path"):
            continue

        d = element.get("d")
        if not d:
            continue

        nums = NUMBER_REGEX.findall(d)
        if len(nums) < 4:
            continue

        try:
            x, y, dx, dy = map(float, nums[:4])
        except ValueError:
            continue

        # Relative horizontal line (l dx 0)
        if dy == 0:
            raw_gridlines.append({
                "label": None,
                "orientation": "H",
                "coordinate": y
            })

        # Relative vertical line (l 0 dy)
        elif dx == 0:
            raw_gridlines.append({
                "label": None,
                "orientation": "V",
                "coordinate": x
            })

    # Deduplicate (important for clean output)
    unique = {}
    for g in raw_gridlines:
        key = (g["orientation"], round(g["coordinate"], 2))
        unique[key] = g

    return {
        "gridlines": sorted(
            unique.values(),
            key=lambda g: (g["orientation"], g["coordinate"])
        )
    }
