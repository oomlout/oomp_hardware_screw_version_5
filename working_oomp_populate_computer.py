"""Editable variant records from the Gorffy 525-piece PC hardware kit."""

import copy

from screw_model_render import presentation_defaults


UNC = "number_6_32_unc"
UNC_DIAMETER = 3.5052
UNC_PITCH = 25.4 / 32
FLAT_M3 = "hardware_screw_flat_head_philips_black_m3_diameter_5_mm_length"
NYLON_M3 = "hardware_standoff_m3_stud_to_tapped_hexagon_nylon_white_6_mm_across_flats_6_mm_stud_length_6_mm_depth"
STANDOFF_REPO = "https://github.com/oomlout/oomp_hardware_spacer_standoff_version_5/blob/main/parts/"


def pilot_rows(**kwargs):
    kwargs.setdefault("black", "black")
    kwargs.setdefault("metal", "metal")
    black = kwargs["black"]
    metal = kwargs["metal"]

    ddict_parts = []
    ddict_parts.append(dict(
        cell="1.1", marking="#6-32x6", quantity=15, title="Knurled thumbscrew",
        finish=black, taxonomy=("screw", "knurled_thumb", black, UNC, "6_mm_length"),
        parameters=dict(head_style="knurled_thumb", length_mm=6, diameter_mm=UNC_DIAMETER,
                        pitch_mm=UNC_PITCH, head_diameter_mm=8, head_height_mm=7,
                        neck_diameter_mm=5.2, neck_height_mm=2.4, knurl_depth_mm=.26,
                        knurl_count=16, recess_type="none"),
        note="Head, neck and straight knurl are estimated from the label. Drive face is unresolved and modelled plain."))
    ddict_parts.append(dict(
        cell="1.1", marking="#6-32x6", quantity=15, title="Knurled thumbscrew",
        finish=metal, taxonomy=("screw", "knurled_thumb", metal, UNC, "6_mm_length"),
        parameters=dict(head_style="knurled_thumb", length_mm=6, diameter_mm=UNC_DIAMETER,
                        pitch_mm=UNC_PITCH, head_diameter_mm=8, head_height_mm=7,
                        neck_diameter_mm=5.2, neck_height_mm=2.4, knurl_depth_mm=.26,
                        knurl_count=16, recess_type="none"),
        related=dict(label="Same size in the other finish",
                     target="../hardware_computer_screw_knurled_thumb_black_number_6_32_unc_6_mm_length/README.md"),
        note="Head, neck and straight knurl are estimated from the label. Drive face is unresolved and modelled plain."))
    ddict_parts.append(dict(
        cell="1.2", marking="#6-32x6", quantity=30, title="Hex flange case screw",
        finish=metal, taxonomy=("screw", "hex_flange_head", "philips", metal, UNC, "6_mm_length"),
        parameters=dict(head_style="hex_flange", length_mm=6, diameter_mm=UNC_DIAMETER,
                        pitch_mm=UNC_PITCH, head_diameter_mm=6.7, head_height_mm=2.6,
                        head_across_flats_mm=5.5, flange_thickness_mm=.6),
        reference=("Comparable Phillips hex flange screw", "https://www.sinoning.com/product/25pcs-pc-case-power-supply-psu-hard-drive-motherboard-phillips-hex-flange-washer-head-mounting-screw-6-32x6mm-diy-computer-b/"),
        note="Head dimensions and Phillips recess are visualization choices. Flange bearing face is smooth."))
    ddict_parts.append(dict(
        cell="1.2", marking="#6-32x6", quantity=30, title="Hex flange case screw",
        finish=black, taxonomy=("screw", "hex_flange_head", "philips", black, UNC, "6_mm_length"),
        parameters=dict(head_style="hex_flange", length_mm=6, diameter_mm=UNC_DIAMETER,
                        pitch_mm=UNC_PITCH, head_diameter_mm=6.7, head_height_mm=2.6,
                        head_across_flats_mm=5.5, flange_thickness_mm=.6),
        reference=("Comparable Phillips hex flange screw", "https://www.sinoning.com/product/25pcs-pc-case-power-supply-psu-hard-drive-motherboard-phillips-hex-flange-washer-head-mounting-screw-6-32x6mm-diy-computer-b/"),
        related=dict(label="Same size in the other finish",
                     target="../hardware_computer_screw_hex_flange_head_philips_metal_number_6_32_unc_6_mm_length/README.md"),
        note="Head dimensions and Phillips recess are visualization choices. Flange bearing face is smooth."))
    ddict_parts.append(dict(
        cell="1.3", marking="M3x6+6", quantity=20, title="M3 stud-to-tapped hex standoff",
        finish=black, taxonomy=("standoff", "m3", "stud_to_tapped", "hexagon", black,
                                "6_mm_across_flats", "6_mm_stud_length", "6_mm_depth"),
        parameters=dict(component="standoff", across_flats_mm=6, body_depth_mm=6, stud_length_mm=6,
                        stud_diameter_mm=3, stud_pitch_mm=.5, tapped_diameter_mm=3,
                        tapped_pitch_mm=.5, tapped_depth_mm=5),
        related=dict(label="Related white nylon standoff", target=STANDOFF_REPO + NYLON_M3 + "/README.md"),
        note="6 mm across flats follows the sibling catalogue. Blind tapping depth of 5 mm is illustrative. The white nylon record is a related material variant."))
    ddict_parts.append(dict(
        cell="1.3", marking="M3x6+6", quantity=20, title="M3 stud-to-tapped hex standoff",
        finish=metal, taxonomy=("standoff", "m3", "stud_to_tapped", "hexagon", metal,
                                "6_mm_across_flats", "6_mm_stud_length", "6_mm_depth"),
        parameters=dict(component="standoff", across_flats_mm=6, body_depth_mm=6, stud_length_mm=6,
                        stud_diameter_mm=3, stud_pitch_mm=.5, tapped_diameter_mm=3,
                        tapped_pitch_mm=.5, tapped_depth_mm=5),
        related=dict(label="Related white nylon standoff", target=STANDOFF_REPO + NYLON_M3 + "/README.md"),
        note="6 mm across flats follows the sibling catalogue. Blind tapping depth of 5 mm is illustrative. Metal alloy and plating are unverified. The white nylon record is a related material variant."))
    ddict_parts.append(dict(
        cell="1.4", marking="M3x6+#6-32x4", quantity=20, title="M3 tapped / #6-32 stud hex standoff",
        finish=metal, taxonomy=("standoff", "m3_tapped_number_6_32_unc_stud", "stud_to_tapped", "hexagon",
                                metal, "5_6_mm_across_flats", "4_mm_stud_length", "6_mm_depth"),
        parameters=dict(component="standoff", across_flats_mm=5.6, body_depth_mm=6, stud_length_mm=4,
                        stud_diameter_mm=UNC_DIAMETER, stud_pitch_mm=UNC_PITCH,
                        tapped_diameter_mm=3, tapped_pitch_mm=.5, tapped_depth_mm=5),
        reference=("InLine mixed-thread reference", "https://www.intos.de/files/Dokumente/Datenblatt%20Corporate%20Design/InLine_77787_Datasheet.pdf"),
        note="Provisional 5.6 mm across flats comes from the comparable InLine part. The kit width has not been measured. Blind tapping depth of 5 mm is illustrative."))
    ddict_parts.append(dict(
        cell="1.4", marking="M3x6+#6-32x4", quantity=20, title="M3 tapped / #6-32 stud hex standoff",
        finish=black, taxonomy=("standoff", "m3_tapped_number_6_32_unc_stud", "stud_to_tapped", "hexagon",
                                black, "5_6_mm_across_flats", "4_mm_stud_length", "6_mm_depth"),
        parameters=dict(component="standoff", across_flats_mm=5.6, body_depth_mm=6, stud_length_mm=4,
                        stud_diameter_mm=UNC_DIAMETER, stud_pitch_mm=UNC_PITCH,
                        tapped_diameter_mm=3, tapped_pitch_mm=.5, tapped_depth_mm=5),
        reference=("InLine mixed-thread reference", "https://www.intos.de/files/Dokumente/Datenblatt%20Corporate%20Design/InLine_77787_Datasheet.pdf"),
        related=dict(label="Same size in the other finish",
                     target="../hardware_computer_standoff_m3_tapped_number_6_32_unc_stud_stud_to_tapped_hexagon_metal_5_6_mm_across_flats_4_mm_stud_length_6_mm_depth/README.md"),
        note="Provisional 5.6 mm across flats comes from the comparable InLine part. The kit width has not been measured. Blind tapping depth of 5 mm is illustrative."))
    ddict_parts.append(dict(
        cell="2.1", marking="M5x10", quantity=30, title="Countersunk self-tapping fan screw",
        finish=black, taxonomy=("screw", "self_tapping", "countersunk", "philips", black,
                                "m5_diameter", "10_mm_length"),
        parameters=dict(head_style="countersunk", length_mm=10, diameter_mm=5, pitch_mm=2.1,
                        head_diameter_mm=7.5, head_height_mm=1.6, countersink_angle_deg=90,
                        head_rim_mm=.25, thread_profile="self_tapping_visualization",
                        thread_minor_diameter_mm=3.2, thread_flank_angle_deg=45,
                        thread_crest_fraction=.055, thread_runout_pitch_fraction=.5,
                        point_length_diameters=.18, tip_diameter_mm=3),
        reference=("Comparable M5x10 case-fan screw size", "https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/4895/SCW-296PC.pdf"),
        note="M5 is the kit’s nominal size. Coarse tapping pitch, head, core and blunt lead are visualization estimates."))
    ddict_parts.append(dict(
        cell="2.1", marking="M5x10", quantity=30, title="Countersunk self-tapping fan screw",
        finish=metal, taxonomy=("screw", "self_tapping", "countersunk", "philips", metal,
                                "m5_diameter", "10_mm_length"),
        parameters=dict(head_style="countersunk", length_mm=10, diameter_mm=5, pitch_mm=2.1,
                        head_diameter_mm=7.5, head_height_mm=1.6, countersink_angle_deg=90,
                        head_rim_mm=.25, thread_profile="self_tapping_visualization",
                        thread_minor_diameter_mm=3.2, thread_flank_angle_deg=45,
                        thread_crest_fraction=.055, thread_runout_pitch_fraction=.5,
                        point_length_diameters=.18, tip_diameter_mm=3),
        reference=("Comparable M5x10 case-fan screw size", "https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/4895/SCW-296PC.pdf"),
        related=dict(label="Same size in the other finish",
                     target="../hardware_computer_screw_self_tapping_countersunk_philips_black_m5_diameter_10_mm_length/README.md"),
        note="M5 is the kit’s nominal size. Coarse tapping pitch, head, core and blunt lead are visualization estimates."))
    ddict_parts.append(dict(
        cell="2.2", marking="M3x5x7", quantity=50, title="Wide flange motherboard screw",
        finish=black, taxonomy=("screw", "flange_head", "philips", black, "m3_diameter",
                                "5_mm_length", "7_mm_head_diameter"),
        parameters=dict(head_style="button", length_mm=5, diameter_mm=3, pitch_mm=.5,
                        head_diameter_mm=7, head_height_mm=1.55, head_rim_mm=.35,
                        head_crown_diameter_mm=4.0, recess_depth_mm=.85),
        reference=("Comparable M3x5x7 Phillips wide head", "https://www.castleit.com.my/product/m3x5x7-flat-head-screw-black-steel-motherboard-ssd-hdd-laptop-desktop"),
        note="7 mm head diameter follows the marking. Crown height, rim and recess are catalogue estimates."))
    ddict_parts.append(dict(
        cell="2.2", marking="M3x5x7", quantity=50, title="Wide flange motherboard screw",
        finish=metal, taxonomy=("screw", "flange_head", "philips", metal, "m3_diameter",
                                "5_mm_length", "7_mm_head_diameter"),
        parameters=dict(head_style="button", length_mm=5, diameter_mm=3, pitch_mm=.5,
                        head_diameter_mm=7, head_height_mm=1.55, head_rim_mm=.35,
                        head_crown_diameter_mm=4.0, recess_depth_mm=.85),
        reference=("Comparable M3x5x7 Phillips wide head in black", "https://www.castleit.com.my/product/m3x5x7-flat-head-screw-black-steel-motherboard-ssd-hdd-laptop-desktop"),
        related=dict(label="Same size in the other finish",
                     target="../hardware_computer_screw_flange_head_philips_black_m3_diameter_5_mm_length_7_mm_head_diameter/README.md"),
        note="7 mm head diameter follows the marking. Crown height, rim and recess are catalogue estimates."))
    ddict_parts.append(dict(
        cell="2.3", marking="M3x4x7", quantity=50, title="Wide flange motherboard screw",
        finish=black, taxonomy=("screw", "flange_head", "philips", black, "m3_diameter",
                                "4_mm_length", "7_mm_head_diameter"),
        parameters=dict(head_style="button", length_mm=4, diameter_mm=3, pitch_mm=.5,
                        head_diameter_mm=7, head_height_mm=1.55, head_rim_mm=.35,
                        head_crown_diameter_mm=4.0, recess_depth_mm=.85),
        reference=("Akyga case hardware with the same M3x4x7 marking", "https://www.mediaexpert.pl/products/files/12/1288957/instrukcja-obslugi-AKYGA-AK-101-01BK.pdf#page=3"),
        related=dict(label="Related 5 mm long screw with the same head diameter",
                     target="../hardware_computer_screw_flange_head_philips_black_m3_diameter_5_mm_length_7_mm_head_diameter/README.md"),
        note="7 mm head diameter follows the marking. Crown height, rim and recess follow the provisional 5 mm screw model."))
    ddict_parts.append(dict(
        cell="2.3", marking="M3x4x7", quantity=50, title="Wide flange motherboard screw",
        finish=metal, taxonomy=("screw", "flange_head", "philips", metal, "m3_diameter",
                                "4_mm_length", "7_mm_head_diameter"),
        parameters=dict(head_style="button", length_mm=4, diameter_mm=3, pitch_mm=.5,
                        head_diameter_mm=7, head_height_mm=1.55, head_rim_mm=.35,
                        head_crown_diameter_mm=4.0, recess_depth_mm=.85),
        reference=("Akyga case hardware with the same M3x4x7 marking", "https://www.mediaexpert.pl/products/files/12/1288957/instrukcja-obslugi-AKYGA-AK-101-01BK.pdf#page=3"),
        related=dict(label="Related 5 mm long screw with the same head diameter",
                     target="../hardware_computer_screw_flange_head_philips_metal_m3_diameter_5_mm_length_7_mm_head_diameter/README.md"),
        note="7 mm head diameter follows the marking. Crown height, rim and recess follow the provisional 5 mm screw model."))
    ddict_parts.append(dict(
        cell="2.4", marking="#6-32x5", quantity=50, title="Pan-head drive screw",
        finish=black, taxonomy=("screw", "pan_head", "philips", black, UNC, "5_mm_length"),
        parameters=dict(head_style="pan", length_mm=5, diameter_mm=UNC_DIAMETER,
                        pitch_mm=UNC_PITCH, head_diameter_mm=5.8, head_height_mm=1.75,
                        head_crown_radius_mm=6, head_crown_flat_diameter_mm=2.7),
        note="Pan-head dimensions, Phillips recess and finish appearance are visualization estimates."))
    ddict_parts.append(dict(
        cell="2.4", marking="#6-32x5", quantity=50, title="Pan-head drive screw",
        finish=metal, taxonomy=("screw", "pan_head", "philips", metal, UNC, "5_mm_length"),
        parameters=dict(head_style="pan", length_mm=5, diameter_mm=UNC_DIAMETER,
                        pitch_mm=UNC_PITCH, head_diameter_mm=5.8, head_height_mm=1.75,
                        head_crown_radius_mm=6, head_crown_flat_diameter_mm=2.7),
        related=dict(label="Same size in the other finish",
                     target="../hardware_computer_screw_pan_head_philips_black_number_6_32_unc_5_mm_length/README.md"),
        note="Pan-head dimensions, Phillips recess and finish appearance are visualization estimates."))
    ddict_parts.append(dict(
        cell="3.1", marking="#6-32x6", quantity=50, title="Countersunk Phillips screw",
        finish=black, taxonomy=("screw", "flat_head", "philips", black, UNC, "6_mm_length"),
        parameters=dict(head_style="countersunk", length_mm=6, diameter_mm=UNC_DIAMETER,
                        pitch_mm=UNC_PITCH, head_diameter_mm=6.35, head_height_mm=1.95,
                        countersink_angle_deg=82, head_rim_mm=.25),
        reference=("Comparable #6-32 x 1/4 inch Phillips flat-head screw", "https://cdefasteners.com/order-online/phillips-flat-machine-screw-fully-threaded-black-oxide/270276"),
        note="6 mm nominal length includes the head. The 82 degree countersink and 6.35 mm head diameter use a comparable 1/4 inch screw as a guide. Head height, rim and recess are provisional."))
    ddict_parts.append(dict(
        cell="3.1", marking="#6-32x6", quantity=50, title="Countersunk Phillips screw",
        finish=metal, taxonomy=("screw", "flat_head", "philips", metal, UNC, "6_mm_length"),
        parameters=dict(head_style="countersunk", length_mm=6, diameter_mm=UNC_DIAMETER,
                        pitch_mm=UNC_PITCH, head_diameter_mm=6.35, head_height_mm=1.95,
                        countersink_angle_deg=82, head_rim_mm=.25),
        reference=("Comparable #6-32 x 1/4 inch Phillips flat-head screw", "https://www.kljack.com/products/6c25mxfz"),
        note="6 mm nominal length includes the head. The 82 degree countersink and 6.35 mm head diameter use a comparable 1/4 inch screw as a guide. Head height, rim and recess are provisional."))
    ddict_parts.append(dict(
        cell="3.2", marking="M3x5", quantity=50, title="Countersunk Phillips screw",
        finish=black, taxonomy=("screw", "flat_head", "philips", black, "m3_diameter", "5_mm_length"),
        parameters=dict(catalogue_model="flat_head_m3"),
        related=dict(label="Catalogue duplicate by nominal designation", target=f"../{FLAT_M3}/README.md"),
        note="Same nominal style, drive, finish and size as the linked screw. Uses its DIN 965 model recipe. Gorffy manufacturing tolerances are unknown."))
    ddict_parts.append(dict(
        cell="3.2", marking="M3x5", quantity=50, title="Countersunk Phillips screw",
        finish=metal, taxonomy=("screw", "flat_head", "philips", metal, "m3_diameter", "5_mm_length"),
        parameters=dict(catalogue_model="flat_head_m3"),
        related=dict(label="Same nominal screw in a different finish", target=f"../{FLAT_M3}/README.md"),
        note="Same nominal style, drive and size as the linked black screw. Uses its DIN 965 model recipe. Gorffy manufacturing tolerances are unknown."))
    ddict_parts.append(dict(
        cell="3.3", marking="M2x4+5", quantity=50, title="Wafer-head laptop screw",
        finish=black, taxonomy=("screw", "wafer_head", "philips", black, "m2_diameter",
                                "4_mm_length", "5_mm_head_diameter"),
        parameters=dict(head_style="cylindrical", length_mm=4, diameter_mm=2, pitch_mm=.4,
                        head_diameter_mm=5, head_height_mm=.65, head_edge_chamfer_mm=.13,
                        recess_depth_mm=.43, recess_diameter_mm=2.3),
        reference=("Comparable M2x4 with 5 mm head", "https://www.moddiy.com/products/Computer-Notebook-Laptop-Screw-Set-Kits-M2-M2.3-M3-800pcs.html"),
        note="5 mm head diameter is inferred from the marking and comparable listing. Head height and recess are visualization estimates."))
    ddict_parts.append(dict(
        cell="3.3", marking="M2x4+5", quantity=50, title="Wafer-head laptop screw",
        finish=metal, taxonomy=("screw", "wafer_head", "philips", metal, "m2_diameter",
                                "4_mm_length", "5_mm_head_diameter"),
        parameters=dict(head_style="cylindrical", length_mm=4, diameter_mm=2, pitch_mm=.4,
                        head_diameter_mm=5, head_height_mm=.65, head_edge_chamfer_mm=.13,
                        recess_depth_mm=.43, recess_diameter_mm=2.3),
        reference=("Comparable M2x4 with 5 mm head", "https://www.moddiy.com/products/Computer-Notebook-Laptop-Screw-Set-Kits-M2-M2.3-M3-800pcs.html"),
        related=dict(label="Same size in the other finish",
                     target="../hardware_computer_screw_wafer_head_philips_black_m2_diameter_4_mm_length_5_mm_head_diameter/README.md"),
        note="5 mm head diameter is inferred from the marking and comparable listing. Head height and recess are visualization estimates."))
    ddict_parts.append(dict(
        cell="3.4", marking="M3x3+5", quantity=50, title="Wafer-head laptop screw",
        finish=black, taxonomy=("screw", "wafer_head", "philips", black, "m3_diameter",
                                "3_mm_length", "5_mm_head_diameter"),
        parameters=dict(head_style="cylindrical", length_mm=3, diameter_mm=3, pitch_mm=.5,
                        head_diameter_mm=5, head_height_mm=.65, head_edge_chamfer_mm=.13,
                        recess_depth_mm=.43, recess_diameter_mm=2.3,
                        recess_wing_width_mm=.42, recess_core_width_mm=.48),
        related=dict(label="Related M2 wafer-head screw with the same head diameter",
                     target="../hardware_computer_screw_wafer_head_philips_black_m2_diameter_4_mm_length_5_mm_head_diameter/README.md"),
        note="5 mm head diameter is interpreted from the marking. The provisional .65 mm head and .43 mm deep cross recess follow the M2 wafer model."))
    ddict_parts.append(dict(
        cell="3.4", marking="M3x3+5", quantity=50, title="Wafer-head laptop screw",
        finish=metal, taxonomy=("screw", "wafer_head", "philips", metal, "m3_diameter",
                                "3_mm_length", "5_mm_head_diameter"),
        parameters=dict(head_style="cylindrical", length_mm=3, diameter_mm=3, pitch_mm=.5,
                        head_diameter_mm=5, head_height_mm=.65, head_edge_chamfer_mm=.13,
                        recess_depth_mm=.43, recess_diameter_mm=2.3,
                        recess_wing_width_mm=.42, recess_core_width_mm=.48),
        related=dict(label="Related M2 wafer-head screw with the same head diameter",
                     target="../hardware_computer_screw_wafer_head_philips_metal_m2_diameter_4_mm_length_5_mm_head_diameter/README.md"),
        note="5 mm head diameter is interpreted from the marking. The provisional .65 mm head and .43 mm deep cross recess follow the M2 wafer model."))
    ddict_parts.append(dict(
        cell="3.5", marking="M3x8", quantity=60, title="Flat motherboard washer",
        finish=black, taxonomy=("washer", "flat", black, "m3_clearance", "8_mm_outer_diameter"),
        parameters=dict(component="washer", outer_diameter_mm=8, bore_mm=3.2, body_depth_mm=.6),
        reference=("Comparable M3x8 insulating washer", "https://www.open-electronics.org/product/plastic-box-with-assorted-pc-mounting-screws-10-different-types-300-pieces/"),
        note="8 mm is interpreted as outside diameter. The bore, thickness and insulating material appearance are provisional."))
    ddict_parts.append(dict(
        cell="3.5", marking="M3x8", quantity=60, title="Flat motherboard washer",
        finish=metal, taxonomy=("washer", "flat", metal, "m3_clearance", "8_mm_outer_diameter"),
        parameters=dict(component="washer", outer_diameter_mm=8, bore_mm=3.2, body_depth_mm=.6),
        reference=("Comparable metal M3 washer with 3.2 mm bore and 8 mm OD", "https://www.skdin.com/products/productid-1249FA00240"),
        related=dict(label="Related black insulating washer",
                     target="../hardware_computer_washer_flat_black_m3_clearance_8_mm_outer_diameter/README.md"),
        note="Conductive metal counterpart to the black insulating kit washer. The 3.2 mm bore and .6 mm thickness match the provisional kit model. Alloy and plating are unspecified."))
    return ddict_parts


def model_recipe(**kwargs):
    kwargs.setdefault("rim_fillet_mm", .06)
    row = kwargs["row"]
    finish = row["finish"]
    p = copy.deepcopy(row["parameters"])
    if p.pop("catalogue_model", None) == "flat_head_m3":
        from screw_model_catalogue import definition
        recipe = definition(dict(oobb_details=dict(screw_style="flat_head", drive_style="philips",
            screw_colour=finish, thread_size="m3_diameter", length="5_mm_length")))
    else:
        p["finish"] = finish
        if "head_style" in p:
            diameter = p["diameter_mm"]
            p.setdefault("underhead_fillet_mm", kwargs["rim_fillet_mm"])
            p.setdefault("tip_chamfer_mm", p["pitch_mm"]*.42)
            p.setdefault("thread_coverage", "full")
            p.setdefault("partial_thread_from_length_mm", None)
            p.setdefault("thread_length_reference_mm", None)
            p.setdefault("handedness", "right")
            p.setdefault("thread_starts", 1)
            p.setdefault("recess_type", "H")
            p.setdefault("recess_diameter_mm", diameter*.9)
            p.setdefault("recess_depth_mm", diameter*.27)
            p.setdefault("recess_wing_width_mm", diameter*.21)
            p.setdefault("recess_core_width_mm", diameter*.24)
            p.setdefault("recess_floor_angle_deg", 24)
            p.setdefault("recess_outer_slope_deg", 18)
            p.setdefault("recess_wall_taper_deg", 5)
        recipe = dict(schema_version=1, generator="computer_hardware", output_folder="three_d_model",
            units="mm", standard="Gorffy kit label and catalogue visualization",
            length_status="label_interpreted", family=row["taxonomy"][0], parameters=p,
            variants=dict(full=dict(angular_segments=96, samples_per_pitch=32, fillet_segments=12),
                          display=dict(angular_segments=48, samples_per_pitch=1, fillet_segments=4)),
            views=["isometric", "front", "back", "left", "right", "top", "bottom"],
            model_formats=["stl", "glb"], sources=[])
        recipe.update(presentation_defaults(finish))
    recipe["dimension_status"] = "image_based_visualization"
    recipe["note"] = row["note"]
    recipe.setdefault("modelling_choices", {})["kit_evidence"] = f"Cell {row['cell']}, label {row['marking']}. {row['note']}"
    if row.get("reference"):
        title, url = row["reference"]
        recipe["sources"].append(dict(title=title, url=url))
    if p.get("component") == "washer":
        recipe["studio"]["poses"]["product"].update(orientation="flat on the floor", support="Flat bearing face")
        if finish == "black":
            recipe["material"].update(name="Black insulating washer", base_colour_srgb=[.09, .095, .10],
                metallic=0, roughness=.58, coat_weight=0,
                note="Visual approximation of an insulating washer. Material grade is unknown.")
    return recipe


def generate(**kwargs):
    kwargs.setdefault("photo_filename", "PXL_20261209_171248043.jpg")

    ddict_parts = []
    for row in pilot_rows(**kwargs):
        option = dict(taxonomy_1="hardware", taxonomy_2="computer")
        option.update({f"taxonomy_{number}": token for number, token in enumerate(row["taxonomy"], 3)})
        option["computer_hardware"] = dict(title=row["title"], cell=row["cell"], marking=row["marking"],
            kit_quantity=row["quantity"], kit="Gorffy 525 PCS", photo_filename=kwargs["photo_filename"],
            finish=row["finish"], note=row["note"])
        if row.get("related"):
            option["computer_hardware"]["related"] = row["related"]
        option["three_d_model_details"] = model_recipe(row=row)
        option["svg_details"] = dict(svg_name="computer_hardware_drawing", stylesheet="project_bolt")
        ddict_parts.append(option)
    return ddict_parts
