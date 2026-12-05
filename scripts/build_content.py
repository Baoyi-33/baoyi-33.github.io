import json
from pathlib import Path

def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def items(folder):
    return [read(p) for p in sorted(Path("content", folder).glob("*.json"))]

def write(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")

diary = read("little-world.json")
artist = read("artist-content.json")
diary["posts"] = [{**p, "category": category} for folder, category in [("dog","Dog"),("kitchen","Kitchen")] for p in reversed(items(folder))] + diary["posts"]
artist["events"] += items("events")
artist["videos"] += items("videos")
write("little-world-published.json", diary)
write("artist-content-published.json", artist)
