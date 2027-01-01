"""Make the computer hardware proof sheet from the published part assets."""

import fnmatch
import io
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

from working_metadata import read_yaml


ROOT = Path(__file__).resolve().parent


def font(**kwargs):
    kwargs.setdefault("bold", False)
    size = kwargs["size"]
    try:
        return ImageFont.truetype("arialbd.ttf" if kwargs["bold"] else "arial.ttf", size)
    except OSError:
        return ImageFont.load_default(size=size)


def main(**kwargs):
    kwargs.setdefault("root", ROOT)
    root = Path(kwargs["root"])
    pattern = kwargs.get("filter") or "*"
    paths = sorted((root/"parts").glob("hardware_computer_*/working.yaml"))
    if not any(fnmatch.fnmatchcase(path.parent.name, pattern) for path in paths):
        return None
    files = ["three_d_model/render_product_high.png", "three_d_model/render_high.png", "working_mechanical_drawing.png"]
    records = [(path.parent, read_yaml(path)["computer_hardware"]) for path in paths
               if all((path.parent/name).is_file() for name in files)]
    if not records:
        return None
    records.sort(key=lambda entry: (entry[1]["cell"], entry[1]["finish"]))
    width, margin, gap = 1880, 34, 22
    card_width, card_height = (width-2*margin-gap)//2, 332
    height = 146+((len(records)+1)//2)*(card_height+gap)+12
    sheet = Image.new("RGB", (width, height), "#f1f0eb")
    draw = ImageDraw.Draw(sheet)
    draw.text((margin, 30), "Computer hardware catalogue", font=font(size=44, bold=True), fill="#1a1a1a")
    draw.text((margin, 87), f"Gorffy 525 PCS  /  {len(records)} built records  /  Product, isometric and drawing views",
              font=font(size=22), fill="#555555")
    for i, (folder, info) in enumerate(records):
        x = margin+(i % 2)*(card_width+gap)
        y = 132+(i//2)*(card_height+gap)
        draw.rounded_rectangle((x, y, x+card_width, y+card_height), radius=10, fill="white", outline="#d7d7d0")
        draw.text((x+17, y+14), info["title"], font=font(size=25, bold=True), fill="#1a1a1a")
        draw.text((x+17, y+48), f"{info['marking']}   /   {info['finish'].upper()}", font=font(size=17), fill="#555555")
        for filename, dx, box, title in zip(files, [17, 238, 459], [(210, 210), (210, 210), (410, 210)],
                                             ["PRODUCT", "ISOMETRIC", "DIMENSIONED VIEWS"]):
            with Image.open(folder/filename) as source:
                image = source.convert("RGB")
                if filename.endswith("working_mechanical_drawing.png"):
                    w, h = image.size
                    image = image.crop((round(w*10/210), round(h*89/297),
                                        round(w*199/210), round(h*224/297)))
                scaled = ImageOps.contain(image, box, Image.Resampling.LANCZOS)
            sheet.paste(scaled, (x+dx+(box[0]-scaled.width)//2, y+76+(box[1]-scaled.height)//2))
            draw.text((x+dx+box[0]//2, y+305), title, anchor="mt", font=font(size=14, bold=True), fill="#555555")
    destination = root/"presentation"/"computer_hardware_contact_sheet.png"
    destination.parent.mkdir(parents=True, exist_ok=True)
    buffer = io.BytesIO()
    sheet.save(buffer, format="PNG", optimize=True)
    payload = buffer.getvalue()
    if not destination.is_file() or payload != destination.read_bytes():
        destination.write_bytes(payload)
    return destination
