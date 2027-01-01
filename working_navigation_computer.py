"""Build browsable taxonomy indexes that link to canonical computer parts."""

import os
from pathlib import Path
from urllib.parse import quote

from working_metadata import read_yaml, write_text_atomic


ROOT = Path(__file__).resolve().parent


def relative_link(**kwargs):
    source = kwargs["source"]
    target = kwargs["target"]
    return quote(os.path.relpath(target, source).replace("\\", "/"), safe="/.-_")


def write_page(**kwargs):
    path = kwargs["path"]
    content = kwargs["content"].rstrip() + "\n"
    if not path.is_file() or path.read_text(encoding="utf-8") != content:
        write_text_atomic(path, content)


def main(**kwargs):
    kwargs.setdefault("root", ROOT)
    root = Path(kwargs["root"])
    navigation = root / "navigation_oobb"
    computer = navigation / "hardware" / "computer"
    tree = {}
    for source in sorted((root / "parts").glob("hardware_computer_*/working.yaml")):
        part = read_yaml(source)
        segments = [part.get(f"taxonomy_{i}") for i in range(3, 16) if part.get(f"taxonomy_{i}")]
        folder = computer
        for segment in segments:
            child = folder / segment
            tree.setdefault(folder, {})[segment] = child
            folder = child
        target = relative_link(source=folder, target=source.parent / "README.md")
        name = part["computer_hardware"]["title"]
        write_page(path=folder / "README.md", content=f"# {name}\n\n[Up](../README.md)\n\n[Open canonical part record]({target})")
    if not tree:
        return 0
    for folder, children in tree.items():
        name = "Computer hardware" if folder == computer else folder.name.replace("_", " ").title()
        lines = [f"# {name}", "", "[Up](../README.md)", ""]
        for segment in sorted(children):
            lines.append(f'- [{segment.replace("_", " ")}]({quote(segment)}/README.md)')
        write_page(path=folder / "README.md", content="\n".join(lines))
    for folder, title in [(navigation, "Hardware catalogue"), (navigation / "hardware", "Hardware")]:
        lines = [f"# {title}", "", f'[Catalogue overview]({relative_link(source=folder, target=root / "README.md")})', ""]
        for child in sorted((p for p in folder.iterdir() if p.is_dir()), key=lambda p: p.name):
            target = f"{quote(child.name)}/README.md" if (child / "README.md").is_file() else f"{quote(child.name)}/"
            lines.append(f'- [{child.name.replace("_", " ")}]({target})')
        write_page(path=folder / "README.md", content="\n".join(lines))
    return len(tree)
