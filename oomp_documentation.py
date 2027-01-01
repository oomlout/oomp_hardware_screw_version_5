"""Offline OOMP README generation. Depends only on PyYAML; never builds assets."""
from __future__ import annotations

import argparse
import fnmatch
import html
import json
import os
from pathlib import Path
import re
from urllib.parse import quote

import yaml

START = '<!-- oomp-documentation:start -->'
END = '<!-- oomp-documentation:end -->'
# High renders use the full mesh, including threads. Low renders use the display mesh.
IMAGES = ('three_d_model/render_product_high.png', 'three_d_model/render_high.png',
          'three_d_model/render_product_low.png', 'three_d_model/render_low.png',
          '3dpr_presentation.png', '3dpr.png', 'image.png', 'image.jpg',
          'data/working_svg_square_pins_300.png', 'data/working_svg_top_300.png',
          'images/pcb_3d_populated.png', 'initial_generated.png')


def text(value):
    return html.escape(str(value)).replace('|', '&#124;').replace('\n', ' ').replace('[', '&#91;').replace(']', '&#93;').replace('`', '&#96;')


def link(target, page):
    return quote(os.path.relpath(target, page.parent).replace('\\', '/'), safe='/.-_')


def write(path, content):
    if path.is_symlink():
        raise ValueError(f'Refusing linked output: {path}')
    content = content.rstrip() + '\n'
    if path.exists() and path.read_text(encoding='utf-8') == content:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8', newline='\n')


def managed(path, body):
    old = path.read_text(encoding='utf-8') if path.exists() else ''
    block = START + '\n' + body.rstrip() + '\n' + END
    if START in old or END in old:
        if old.count(START) != 1 or old.count(END) != 1 or old.index(START) > old.index(END):
            raise ValueError(f'Malformed documentation markers: {path}')
        write(path, old[:old.index(START)] + block + old[old.index(END) + len(END):])
    else:
        # Keep specialist material at its original relative-link location.
        retained = '\n\n<details>\n<summary>Existing technical notes</summary>\n\n' + old.rstrip() + '\n\n</details>' if old.strip() else ''
        write(path, block + retained)


def preview(folder):
    return next((folder / name for name in IMAGES if (folder / name).is_file()), None)


def screwfix_references(data):
    primary = data.get('supplier_data', {}).get('screwfix')
    if not primary:
        return []
    return [primary, *primary.get('additional_listings', [])]


def confirmat_links(data):
    suppliers = data.get('supplier_data', {})
    codes = []
    for name, record in suppliers.items():
        if name in ('amazon_uk', 'screwfix'):
            continue
        title = {'arvo_helat': 'Arvo-Helat', 'cuisines_rangements_bains': 'Cuisines Rangements Bains',
                 'pgb_polska': 'pgb-Polska'}.get(name, name)
        codes.append(f"[{title} {record['supplier_part_number']}]({record['supplier_website']})")
    listing = suppliers.get('amazon_uk')
    amazon = (f"[{listing['brand']} · {listing['pack_quantity']} pcs · {listing['supplier_id']}]"
              f"({listing['supplier_website']})" if listing else '—')
    return ' · '.join(codes), amazon


def confirmat_page(data, folder):
    p = data['three_d_model_details']['parameters']
    info = data['confirmat_details']
    product, amazon = confirmat_links(data)
    title = f"Confirmat screw Ø{p['diameter_mm']:g} × {p['length_mm']:g} mm"
    lines = [f"# {title}", "", "[Catalogue](../../README.md) · [Part metadata](working.yaml)", "",
             f"{info['typical_application']}. Suggested board thickness is "
             f"{info['recommended_board_thickness_min_mm']}–{info['recommended_board_thickness_max_mm']} mm. "
             "Pre-drill the joint.", "",
             f"![{title}]({(preview(folder) or folder/'diagram_threaded.svg').relative_to(folder).as_posix()})", "",
             "| Head Ø | Hex key | Pitch | Shoulder including head | Finish |",
             "| --- | --- | --- | --- | --- |",
             f"| {p['head_diameter_mm']:g} mm | {p['hex_key_mm']} mm | {p['pitch_mm']:g} mm | "
             f"{p['shoulder_length_mm']:g} mm | {p['finish'].replace('_', ' ')} |", "",
             "Length includes the head. The diameter refers to the outside of the coarse thread.", "",
             "## Product references", "", f"Supplier · {product}", "", f"Amazon UK · {amazon}", "",
            "These products match the nominal size and hex drive. Finish and geometry can vary by supplier.", ""]
    references = screwfix_references(data)
    if references:
        lines += ["### Screwfix UK", "",
                  "| Code | Brand | Pack | Nominal size | Listed diameter | Material |",
                  "| --- | --- | --- | --- | --- | --- |"]
        for item in references:
            lines.append(f"| [{item['supplier_id']}]({item['supplier_website']}) | {item['brand']} | "
                         f"{item['pack_size']} | {item['bolt_size']} × {item['product_length_mm']} mm | "
                         f"{item['product_diameter_mm']} mm | {item['material']} ({item['colour'].lower()}) |")
        lines += ["", "Screwfix lists the colour as silver. The drive size and zinc finish are unconfirmed.", ""]
        for item in references:
            if float(item['product_diameter_mm']) != p['diameter_mm']:
                lines += [f"**Check the diameter before ordering {item['supplier_id']}.** "
                          f"Screwfix lists {item['product_diameter_mm']} mm for this {item['bolt_size']} screw. "
                          f"The model uses {p['diameter_mm']:g} mm.", ""]
    lines += ["## Model and drawings", "", data['three_d_model_details']['note'], ""]
    for label, path in [('Model assumptions and sources', 'three_d_model/README.md'),
                        ('Parameters', 'three_d_model/parameters.json'), ('Standalone generator', 'three_d_model/model.py'),
                        ('Detailed STL', 'three_d_model/model_full.stl'), ('Detailed GLB', 'three_d_model/model_full.glb'),
                        ('Display STL', 'three_d_model/model_display.stl'), ('Display GLB', 'three_d_model/model_display.glb'),
                        ('OpenSCAD', '3dpr.scad'), ('Printable preview', '3dpr.stl'),
                        ('Isometric drawing', 'three_d_model/full/isometric.svg'), ('Threaded diagram', 'diagram_threaded.svg'),
                        ('Plain diagram', 'diagram_plain.svg'), ('Silhouette', 'diagram_solid.svg'),
                        ('Drawer label', 'label_drawer.svg'), ('Product render', 'three_d_model/render_product_high.png'),
                        ('Studio', 'three_d_model/studio.blend')]:
        if (folder/path).is_file():
            lines.append(f'- [{label}]({path})')
    return '\n'.join(lines)


def part_body(data, folder, root):
    if 'confirmat_details' in data:
        return confirmat_page(data, folder)
    page = folder / 'README.md'
    title = data.get('name_proper') or data.get('name') or folder.name.replace('_', ' ')
    lines = [f'# {text(title)}', '', '## Summary', '',
             f'OOMP catalogue record for {text(title)}. Use the metadata to identify this variant and the part folder to inspect its available assets.', '']
    picture = preview(folder)
    if picture:
        lines += [f'![Catalogue preview of {text(title)}]({link(picture, page)})', '',
                  'Catalogue illustration; consult the source dimensions and datasheet for specification.', '']
    lines += ['## Details', '', f'**OOMP folder ID:** `{folder.name}`', '',
              f'[Catalogue](../../README.md) · [Part metadata](working.yaml)', '',
              '| Field | Value |', '| --- | --- |']
    for key in ('id', 'short_code', 'short_code_alpha', 'md5_6', 'md5_6_alpha', 'oomp_key', *[f'taxonomy_{i}' for i in range(1, 16)]):
        if data.get(key) not in (None, ''):
            lines.append(f'| {text(key)} | {text(data[key])} |')
    computer = data.get('computer_hardware')
    if computer:
        lines += ['', '### Kit notes', '',
                  f"Gorffy 525 PCS, cell {text(computer['cell'])}, marking `{text(computer['marking'])}`. "
                  f"The kit label lists {computer['kit_quantity']} pieces in this compartment.", '', text(computer['note'])]
        related = computer.get('related')
        if related:
            lines += ['', f"[{text(related['label'])}]({related['target']})"]
        for source in data['three_d_model_details'].get('sources', []):
            lines += ['', f"[{text(source['title'])}]({source['url']})"]
        lines += ['', '### Generated files', '']
        for description, filename in [('Dimensioned SVG', 'working_mechanical_drawing.svg'),
                                       ('Drawing PDF', 'working_mechanical_drawing.pdf'),
                                       ('Drawing PNG', 'working_mechanical_drawing.png'),
                                       ('Drawer label', 'label_drawer.svg'),
                                       ('OpenSCAD preview', '3dpr.scad'), ('Printable STL', '3dpr.stl'),
                                       ('Detailed STL', 'three_d_model/model_full.stl'),
                                       ('Detailed GLB', 'three_d_model/model_full.glb'),
                                       ('Display GLB', 'three_d_model/model_display.glb'),
                                       ('Isometric render', 'three_d_model/render_high.png'),
                                       ('Product render', 'three_d_model/render_product_high.png'),
                                       ('Blender studio', 'three_d_model/studio.blend'),
                                       ('Model assumptions', 'three_d_model/README.md'),
                                       ('Model parameters', 'three_d_model/parameters.json')]:
            if (folder/filename).is_file():
                lines.append(f'- [{description}]({filename})')
    metadata = yaml.dump(data, Dumper=getattr(yaml, 'CSafeDumper', yaml.SafeDumper), sort_keys=False, allow_unicode=True)
    fence = '`' * max(3, max((len(m[0])+1 for m in re.finditer(r'`+', metadata)), default=3))
    lines += ['', '<details>', '<summary>Full part metadata</summary>', '', fence+'yaml', metadata.rstrip(), fence, '', '</details>', '',
              '## Parts', '', '[Open the canonical part folder](./) for the files available for this variant. Alternative model formats describe the same record; they are not extra components.', '',
              '## Assembly', '', 'No assembly procedure is inferred from this catalogue record. Use any retained technical notes and the original manufacturer documentation for installation details.']
    return '\n'.join(lines)


def generate(root, pattern='*'):
    root = Path(root).resolve()
    config = json.loads((root / 'documentation.json').read_text(encoding='utf-8'))
    records = []
    loader = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)
    for source in sorted((root / 'parts').glob('*/working.yaml')):
        if source.is_symlink() or source.parent.is_symlink():
            raise ValueError(f'Linked part source: {source}')
        data = yaml.load(source.read_text(encoding='utf-8'), Loader=loader)
        if not isinstance(data, dict):
            raise ValueError(f'Expected part mapping: {source}')
        if data.get('taxonomy_1') == 'navigation':
            continue
        records.append((source.parent, data))
    page = root / 'README.md'
    lines = [f'# {config["title"]}', '', '## Summary', '', config['summary'], '']
    example = next(((folder, picture, data) for folder, data in records if (picture := preview(folder))), None)
    picture = example[1] if example else None
    if picture:
        folder, picture, data = example
        title = text(data.get('name_proper') or folder.name.replace('_', ' '))
        lines += [f'[![Catalogue illustration of {title}]({link(picture, page)})]({link(folder, page)}/)', '',
                  f'Representative example: {title}. Other variants differ.', '']
    lines += ['## Details', '', f'[OOMP version 5 directory](https://github.com/oomlout/oomlout_oomp_version_5) · [Generator and maintenance guide](README_GENERATOR.md)', '']
    if config.get('source_repository'):
        lines += [f'[Full source catalogue]({config["source_repository"]})', '']
    lines += ['## Parts', '']
    if records:
        lines += [f'Browse **{len(records)} records** in the [part folders](parts/).', '']
    else:
        target = config.get('browse')
        lines += [f'[Browse the catalogue]({target})' if target else 'No generated part records are present in this checkout yet.', '']
    confirmats = [(folder, data) for folder, data in records if 'confirmat_details' in data]
    if confirmats:
        lines += ['### Confirmat screws for wood and MDF', '',
                  'Length includes the head. Supplier dimensions, drive and finish can vary. Check the part page for differences.', '',
                  '| Size (mm) | Head Ø | Hex key | Board | Supplier code | Amazon UK |',
                  '| --- | --- | --- | --- | --- | --- |']
        for folder, data in confirmats:
            p = data['three_d_model_details']['parameters']
            info = data['confirmat_details']
            product, amazon = confirmat_links(data)
            for item in screwfix_references(data):
                product += (f" · [Screwfix {item['supplier_id']}]({item['supplier_website']})"
                            f" ({item['product_diameter_mm']} mm listed)")
            size = f"{p['diameter_mm']:g} × {p['length_mm']:g}"
            board = f"{info['recommended_board_thickness_min_mm']}–{info['recommended_board_thickness_max_mm']}"
            lines.append(f"| [{size}]({link(folder/'README.md', page)}) | {p['head_diameter_mm']:g} mm | "
                         f"{p['hex_key_mm']} mm | {board} mm | {product} | {amazon} |")
        lines += ['']
    computer_records = sorted(((folder, data['computer_hardware']) for folder, data in records
                               if 'computer_hardware' in data), key=lambda entry: (entry[1]['cell'], entry[1]['finish']))
    if computer_records:
        lines += ['### Computer hardware', '']
        if (root/'navigation_oobb/hardware/computer/README.md').is_file():
            lines += ['[Browse computer hardware by taxonomy](navigation_oobb/hardware/computer/README.md)', '']
        if (root/'presentation/computer_hardware_contact_sheet.png').is_file():
            lines += ['[Contact sheet](presentation/computer_hardware_contact_sheet.png)', '']
        for folder, data in computer_records:
            title = f"{data['title']} · {data['marking']} · {data['finish']}"
            lines.append(f'- [{text(title)}]({link(folder / "README.md", page)})')
        lines += ['']
    lines += ['## Assembly', '', config.get('assembly', 'Choose an exact record before using its files. Installation and compatibility depend on the selected component; refer to its technical notes.'), '']
    # Root content is deliberately small; earlier setup stays in README_GENERATOR.
    write(page, START + '\n' + '\n'.join(lines).rstrip() + '\n' + END)
    if config.get('part_pages', True):
        for folder, data in records:
            if fnmatch.fnmatchcase(folder.name, pattern):
                managed(folder / 'README.md', part_body(data, folder, root))
    return {'repository': root.name, 'parts': len(records), 'part_pages': config.get('part_pages', True), 'preview': bool(picture)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=Path.cwd())
    args = parser.parse_args()
    print(json.dumps(generate(args.project)))
