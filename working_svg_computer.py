"""Dimensioned sheets from the same geometry used by the computer hardware models."""

import fnmatch
from html import escape
from pathlib import Path
import shutil
import subprocess
import tempfile
import textwrap

import svg_styles

from screw_model_geometry import build_model, resolve_thread
from screw_model_views import projection_path
from working_metadata import read_yaml


ROOT = Path(__file__).resolve().parent
DRAWING = "working_mechanical_drawing"


def label(**kwargs):
    kwargs.setdefault("size", 3.7)
    kwargs.setdefault("anchor", "start")
    kwargs.setdefault("weight", "normal")
    x, y, value = kwargs["x"], kwargs["y"], kwargs["value"]
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{kwargs["anchor"]}" '
            f'font-size="{kwargs["size"]}" font-weight="{kwargs["weight"]}" stroke="none" '
            f'fill="currentColor">{escape(value)}</text>')


def dimension(**kwargs):
    kwargs.setdefault("vertical", False)
    a, b, origin = kwargs["a"], kwargs["b"], kwargs["origin"]
    if kwargs["vertical"]:
        path = f'M{origin},{a} V{b} m-1.5,1.5 l3,-3 M{origin-1.5},{a+1.5} l3,-3'
        text = label(x=origin+2, y=(a+b)/2+1, value=kwargs["value"], size=3.3)
    else:
        path = f'M{a},{origin} H{b} m-1.5,1.5 l3,-3 M{a-1.5},{origin+1.5} l3,-3'
        text = label(x=(a+b)/2, y=origin+5, value=kwargs["value"], size=3.3, anchor="middle")
    return f'<path d="{path}" stroke="currentColor" stroke-width=".2" fill="none"/>{text}'


def drawing_svg(**kwargs):
    kwargs.setdefault("scale", 5)
    part = kwargs["part"]
    scale = kwargs["scale"]
    info = part["computer_hardware"]
    recipe = part["three_d_model_details"]
    p = resolve_thread(recipe["parameters"])
    styles = svg_styles.get_stylesheet(part["svg_details"]["stylesheet"])
    ink = svg_styles.resolve("outline", styles)["stroke"]
    muted = svg_styles.resolve("label.muted", styles)["color"]
    mono = svg_styles.resolve("label.mono", styles)["font"]
    mesh = build_model(p, "display", recipe["variants"]["display"])
    end_path, end = projection_path(mesh, p, "display", "top", visibility_size=600)
    side_path, _ = projection_path(mesh, p, "display", "front", visibility_size=600)
    side_x, side_y = 132, 171
    end_x, end_y = 54, 141
    lo_z, hi_z = mesh.bounds[:, 2]

    lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297">',
             f'<title>{escape(part["id"])}</title>', '<rect width="210" height="297" fill="white"/>',
             f'<g font-family="Arial, sans-serif" color="{ink}">',
             f'<rect x="5" y="5" width="200" height="287" rx="2" fill="none" stroke="{ink}" stroke-width=".38"/>',
             f'<g font-family="{escape(mono, quote=True)}">',
             label(x=14, y=18, value="OOMLOUT / OOMP", weight="bold"),
             label(x=196, y=18, value=part["md5_6"].upper(), anchor="end"), '</g>',
             label(x=14, y=41, value=info["title"], size=8, weight="bold"),
             label(x=14, y=54, value=f'{info["marking"]}   /   {info["finish"].upper()}   /   HARDWARE / COMPUTER', size=4.2),
             f'<path d="M14,64 H196 M14,193 H196" stroke="{ink}" stroke-width=".3"/>',
             label(x=14, y=74, value="ORTHOGRAPHIC VIEWS", weight="bold"),
             label(x=196, y=74, value=f"{scale:g}:1   /   mm   /   PRINT AT 100%", anchor="end"),
             label(x=end_x, y=95, value="END", anchor="middle"),
             label(x=side_x, y=95, value="SIDE", anchor="middle")]
    for path, x, y in [(end_path, end_x, end_y), (side_path, side_x, side_y)]:
        lines.append(f'<path d="{path}" transform="translate({x} {y}) scale({scale})" '
                     f'fill="none" stroke="{ink}" stroke-width="{.32/scale}" stroke-linecap="round"/>')

    component = p.get("component")
    if component == "standoff":
        width = p["across_flats_mm"]
        stud = p["stud_length_mm"]
        depth = p["body_depth_mm"]
        threaded_end = "#6-32 UNC" if "#6-32" in info["marking"] else "M3 × 0.5"
        lines += [dimension(a=end_y-scale*width/2, b=end_y+scale*width/2, origin=17,
                            value=f"{width:g} AF", vertical=True),
                  dimension(a=side_y-scale*hi_z, b=side_y-scale*stud, origin=161,
                            value=f"{depth:g}", vertical=True),
                  dimension(a=side_y-scale*stud, b=side_y-scale*lo_z, origin=161,
                            value=f"{stud:g}", vertical=True)]
        values = [("Hex body across flats", f"{width:g} mm"), ("Body depth / stud length", f"{depth:g} / {stud:g} mm"),
                  ("Stud / tapped thread", f"{threaded_end} / M3 × 0.5"),
                  ("Overall / modelled blind depth", f"{p['length_mm']:g} / {p['tapped_depth_mm']:g} mm")]
    elif component == "washer":
        lines += [dimension(a=end_x+scale*end[0, 0], b=end_x+scale*end[1, 0], origin=169,
                            value=f"Ø{p['outer_diameter_mm']:g}"),
                  dimension(a=side_y-scale*hi_z, b=side_y-scale*lo_z, origin=163,
                            value=f"{p['body_depth_mm']:g}", vertical=True)]
        values = [("Outside diameter", f"{p['outer_diameter_mm']:g} mm"),
                  ("Clearance bore", f"Ø{p['bore_mm']:g} mm"), ("Thickness", f"{p['body_depth_mm']:g} mm")]
    else:
        lines += [dimension(a=end_x+scale*end[0, 0], b=end_x+scale*end[1, 0], origin=170,
                            value=f"Ø{p['head_diameter_mm']:g}"),
                  dimension(a=side_y-scale*p["length_mm"], b=side_y-scale*lo_z,
                            origin=164, value=f"{p['length_mm']:g}", vertical=True)]
        length_basis = "Overall" if p["head_style"] == "countersunk" else "Under head"
        if p.get("thread_profile") == "self_tapping_visualization":
            thread = f"Ø{p['diameter_mm']:g} coarse self-tapping"
        elif "#6-32" in info["marking"]:
            thread = "#6-32 UNC"
        else:
            thread = f"M{p['diameter_mm']:g} × {p['pitch_mm']:g}"
        values = [("Thread designation / pitch", f"{thread} / {p['pitch_mm']:.4g} mm"),
                  (f"Nominal length ({length_basis.lower()})", f"{p['length_mm']:g} mm"),
                  ("Head diameter / overall length", f"{p['head_diameter_mm']:g} / {p['overall_length_mm']:g} mm")]
        if "head_across_flats_mm" in p:
            values.append(("Head across flats", f"{p['head_across_flats_mm']:g} mm"))
    for i, (name, value) in enumerate(values):
        y = 203+i*6
        lines += [label(x=14, y=y, value=name), label(x=99, y=y, value=value)]
    lines += [f'<g color="{muted}">',
              label(x=14, y=233, value="CATALOGUE VISUALIZATION / DIMENSIONS INCLUDE ASSUMPTIONS", size=3.1, weight="bold")]
    for i, line in enumerate(textwrap.wrap(info["note"], width=95)):
        lines.append(label(x=14, y=240+i*5, value=line, size=3.4))
    lines += [label(x=14, y=281, value="GORFFY 525 PCS  /  KIT CELL " + info["cell"], size=3.1),
              label(x=196, y=281, value="SEE PART README FOR SOURCES", size=3.1, anchor="end"), '</g></g></svg>']
    return '\n'.join(lines)+'\n'


def main(**kwargs):
    kwargs.setdefault("root", ROOT)
    kwargs.setdefault("drawing_dpi", 144)
    pattern = kwargs.get("filter") or "hardware_computer_*"
    for path in sorted((Path(kwargs["root"])/"parts").glob("hardware_computer_*/working.yaml")):
        if not fnmatch.fnmatchcase(path.parent.name, pattern):
            continue
        generated = drawing_svg(part=read_yaml(path))
        svg = path.with_name(f"{DRAWING}.svg")
        targets = [svg.with_suffix(".pdf"), svg.with_suffix(".png")]
        if svg.is_file() and svg.read_text(encoding="utf-8") == generated and all(target.is_file() for target in targets):
            continue
        inkscape = shutil.which("inkscape")
        if inkscape is None:
            raise FileNotFoundError("Inkscape is required to export computer hardware drawing PDFs and PNGs")
        with tempfile.TemporaryDirectory(prefix=".drawing-", dir=path.parent) as staging:
            source = Path(staging)/svg.name
            source.write_text(generated, encoding="utf-8", newline="\n")
            for target in targets:
                export = source.with_suffix(target.suffix)
                subprocess.run([inkscape, str(source), f"--export-filename={export}",
                                f"--export-dpi={kwargs['drawing_dpi']}"], check=True, capture_output=True)
            for target in targets:
                source.with_suffix(target.suffix).replace(target)
            source.replace(svg)
        print(f"  Drawing generated: {path.parent.name}", flush=True)
