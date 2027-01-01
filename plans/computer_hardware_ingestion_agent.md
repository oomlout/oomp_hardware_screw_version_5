# Computer hardware ingestion agent

Maintain the Gorffy 525 PCS catalogue in this repository. The declarations in [working_oomp_populate_computer.py](../working_oomp_populate_computer.py) cover all 13 compartments, with one `black` and one `metal` record per compartment. Use the kit marking and compartment position to identify each component. The table below records the original expansion work and the assumptions to revisit when measurements become available.

## Original expansion checklist

| Cell | Kit marking | Quantity | Work |
|---|---|---:|---|
| 1.1 | `#6-32x6` | 15 | Add metal knurled thumbscrew |
| 1.2 | `#6-32x6` | 30 | Add black hex flange case screw |
| 1.3 | `M3x6+6` | 20 | Add metal M3 stud-to-tapped standoff |
| 1.4 | `M3x6+#6-32x4` | 20 | Add black mixed-thread standoff. Verify the provisional 5.6 mm across flats if measurements are available |
| 2.1 | `M5x10` | 30 | Add metal countersunk fan screw |
| 2.2 | `M3x5x7` | 50 | Add metal wide flange screw |
| 2.3 | `M3x4x7` | 50 | Add both finishes. Follow the 2.2 recipe with 4 mm nominal length and a 7 mm head |
| 2.4 | `#6-32x5` | 50 | Add metal pan-head drive screw |
| 3.1 | `#6-32x6` | 50 | Add both finishes of the countersunk Phillips screw. Use the UNC shaft diameter and pitch and a sourced or explicitly provisional countersink profile |
| 3.2 | `M3x5` | 50 | Add metal countersunk Phillips screw. Retain the black entry's nominal duplicate link and qualify the metal link as a different finish |
| 3.3 | `M2x4+5` | 50 | Add metal wafer-head screw |
| 3.4 | `M3x3+5` | 50 | Add both finishes. Follow the 3.3 recipe with an M3 thread, 3 mm nominal length and 5 mm head. Check shared head/recess clearance at the larger diameter |
| 3.5 | `M3x8` | 60 | Add the same-size metal flat washer as a conductive counterpart. Keep the kit's black insulating washer record and qualify its material |

## Declare the parts

1. Edit `pilot_rows()` in `working_oomp_populate_computer.py`. Add one explicit `ddict_parts.append(dict(...))` per new record. Copy the closest pilot block and update `cell`, `marking`, `quantity`, `title`, `finish`, `taxonomy`, `parameters`, and `note`. Set editable `kwargs.setdefault(...)` values at the top of generation routines. The quantities describe the original compartment, so count each cell once when checking the 525-piece total.
2. The generator adds `hardware / computer` to each row's `taxonomy` tuple. Preserve the spelling `philips` in IDs and use Phillips in prose. Keep `number_6_32_unc` and the existing width, diameter, depth, and length suffixes. `UNC_DIAMETER` is 3.5052 mm and `UNC_PITCH` is 25.4/32 mm. `M5x10` on the self-tapping fan screw is a kit designation. Reuse its coarse thread parameters for the other finish.
3. Keep standoff slots in the sibling repo's order after the prefix. The order is `standoff / nominal thread / stud_to_tapped / hexagon / finish / across flats / stud length / body depth`. For a mixed thread keep `m3_tapped_number_6_32_unc_stud` in the nominal-thread slot. In the model parameters use separate stud and tapped diameters, pitches and lengths. Describe a provisional tapping depth in the record note. Where measurements change a provisional ID, update links and remove the superseded generated folders only after the replacement is verified.
4. For the three new cells use `screw_flange_head_philips_{finish}_m3_diameter_4_mm_length_7_mm_head_diameter`, `screw_flat_head_philips_{finish}_number_6_32_unc_6_mm_length`, and `screw_wafer_head_philips_{finish}_m3_diameter_3_mm_length_5_mm_head_diameter` after `hardware_computer_`. These three are separate compartments from the pilot parts with similar geometry. The 50-piece countersunk `#6-32x6` is separate from the 15-piece thumb and 30-piece hex flange screws.
5. Keep the photo's marking in `marking`, a comparable supplier link in `reference` when available, and each unresolved or estimated dimension in `note`. Link existing entries through `related=dict(label=..., target=...)`. For an entry in this repo use `../<id>/README.md`. For the sibling repo use its GitHub part README URL. Label a nominal duplicate only when style, drive, dimensions and finish agree. Link other materials or nearby dimensions as related entries.

## Build and verify

Run from the repository root with the shared OOMP and SVG Python modules available, Python dependencies from `requirements-three-d-model.txt`, Inkscape on `PATH`, and Blender 4.5 or later. If Blender lives outside the normal install locations set `OOMP_BLENDER_EXE`.

```powershell
python action_make_all.py --filter 'hardware_computer_*' --jobs 2
python -m pytest tests webserver/tests -q
```

For the first item of a new shape, substitute its exact full ID for the wildcard. For a changed model recipe add `--force` for that ID so its cached renders and models are refreshed. Use `--only-yaml` to also refresh the entire sibling YAML catalogue if requested. The scoped action runs the computer build locally through populate, `working_oomp`, `working_svg`, `working_three_d_model`, `working_scad`, the contact sheet action and the README generator.

Per ID, check these artefacts before moving to the next batch:

- Source and generated `working.yaml` have matching taxonomy and an evidence note. The generated README links the drawings, drawer label, models, renders and any related catalogue entries.
- `working_mechanical_drawing.svg`, `.pdf` and `.png` show the same body as the product render. Verify the dimension values and whether a length includes the head. For a standoff check both thread callouts, across flats, body depth and stud length. For a washer check bore, outside diameter and thickness.
- `3dpr.scad` and `3dpr.stl` contain the smooth preview geometry. `three_d_model/` contains full and display STL/GLB, portable parameters and model script, orthographic SVGs, four renders, Blender studio and manifest. The manifest must report one connected, watertight solid with positive volume for both variants. Check representative extents against the drawing.
- Review [the regenerated contact sheet](../presentation/computer_hardware_contact_sheet.png) for recess visibility, missing threads, clipping and finish. Rerun the same build without `--force` to check that complete 3D sets are reused.

Keep geometry changes in the generator. Publish the individual part files and link the final contact sheet and the parts you added. Report unresolved measurements as assumptions and identify any rows that still need work.
