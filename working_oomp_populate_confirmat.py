"""Generic Confirmat cabinet connectors. Board ranges are catalogue guidance."""
from screw_model_catalogue import load_standard


def generate(**kwargs):
    kwargs.setdefault("confirmat_finish", "bright_zinc_plated")
    sizes = load_standard("confirmat.yaml")["sizes"]

    def part(diameter, length, board_min, board_max, use):
        row = sizes[diameter]
        return dict(
            taxonomy_3="wood_mdf", taxonomy_4="confirmat", taxonomy_5="hex_head",
            taxonomy_6=kwargs["confirmat_finish"],
            taxonomy_7=f"m{diameter.replace('.', '_')}_diameter",
            taxonomy_8=f"{length}_mm_length",
            confirmat_details=dict(
                recommended_board_thickness_min_mm=board_min,
                recommended_board_thickness_max_mm=board_max,
                typical_application=use, requires_pre_drilling=True,
                hex_drive_mm=row["hex_key_mm"], thread_pitch_mm=row["pitch_mm"],
                head_diameter_mm=row["head_diameter_mm"]))

    ddict_parts = []
    ddict_parts.append(part("5", 40, 12, 15, "Lightweight carcasses, drawers and compact units"))
    ddict_parts.append(part("5", 50, 15, 16, "Slimmer shelving and light flat-pack frames"))
    ddict_parts.append(part("6.3", 50, 16, 18, "Standard cabinet assembly and MDF joinery"))
    ddict_parts.append(part("6.4", 50, 16, 18, "Standard cabinet assembly and MDF joinery"))
    ddict_parts.append(part("7", 40, 15, 16, "Tight-clearance cabinet joints"))
    ddict_parts.append(part("7", 50, 16, 18, "Kitchen units and wardrobes"))
    ddict_parts.append(part("7", 70, 18, 25, "Heavy-duty shelving, tall wardrobes and thick panels"))
    return ddict_parts
