"""Build the site and collect only browser-facing files for static hosting."""
import json
import shutil
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from build import ROOT, build


class AssetLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value:
                url = urlsplit(value)
                if not url.scheme and not url.netloc and url.path:
                    self.paths.append(unquote(url.path))


def prepare():
    build()
    data = json.loads((ROOT / "content.json").read_text(encoding="utf-8"))
    pages = ["index.html"] + [job["detail"]["page"] for job in data["experience"]]
    destination = ROOT / "dist"
    destination.mkdir(exist_ok=True)
    for page in pages:
        shutil.copy2(ROOT / page, destination / page)
    shutil.copytree(ROOT / "assets", destination / "assets", dirs_exist_ok=True)
    (destination / ".nojekyll").touch()
    for page in pages:
        parser = AssetLinks()
        parser.feed((destination / page).read_text(encoding="utf-8"))
        for resource in parser.paths:
            if not (destination / resource).is_file():
                raise FileNotFoundError(f"Missing published file referenced by {page}: {resource}")
    print(f"Prepared {len(pages)} pages and all linked assets in dist/.")


if __name__ == "__main__":
    prepare()
