"""Confirmat population, supplier references and the non-metric thread."""
from unittest.mock import patch

import numpy as np
import pytest

import working_oomp_populate as populate
import working_three_d_model as models
from oomp_populate_helper import build_oomp_id
from screw_model_catalogue import definition
from screw_model_geometry import build_model, confirmat_thread_depth, resolve_thread, validate_parameters
from working_label_drawer import layout
from working_oomp_populate_confirmat import generate


def test_separate_sizes_with_supplier_codes_and_amazon_uk():
    with patch.object(populate, 'write_extras') as writer:
        populate.main(filter='hardware_screw_wood_mdf_confirmat_*')
    parts = writer.call_args.args[0]
    assert len(parts) == len({build_oomp_id(p) for p in parts}) == 7
    sizes = set()
    asins = set()
    for part in parts:
        p = part['three_d_model_details']['parameters']
        sizes.add((p['diameter_mm'], p['length_mm']))
        assert part['oobb_details']['length'] == part['taxonomy_8']
        assert layout(part)['thread'] == f"Ø{p['diameter_mm']:g}"
        assert part['svg_details']['thread_pitch_mm'] == p['pitch_mm']
        assert p['hex_key_mm'] == (3 if p['diameter_mm'] == 5 else 4)
        suppliers = part['supplier_data']
        assert len(suppliers) >= 2
        listing = suppliers['amazon_uk']
        asins.add(listing['supplier_id'])
        assert listing['supplier_website'] == 'https://www.amazon.co.uk/dp/'+listing['supplier_id']
        assert all(row['supplier_part_number'] for row in suppliers.values())
    assert sizes == {(5, 40), (5, 50), (6.3, 50), (6.4, 50), (7, 40), (7, 50), (7, 70)}
    assert len(asins) == 7


def test_screwfix_references_keep_both_diameters_separate_from_geometry():
    with patch.object(populate, 'write_extras') as writer:
        populate.main(filter='hardware_screw_wood_mdf_confirmat_*')
    matches = [part for part in writer.call_args.args[0] if 'screwfix' in part['supplier_data']]
    assert len(matches) == 1
    part = matches[0]
    p = part['three_d_model_details']['parameters']
    assert (p['diameter_mm'], p['length_mm']) == (7, 50)
    main = part['supplier_data']['screwfix']
    other, = main['additional_listings']
    assert (main['supplier_part_number'], main['product_diameter_mm']) == ('284YY', '7')
    assert (other['supplier_part_number'], other['product_diameter_mm']) == ('36633', '7.5')
    for item in (main, other):
        assert item['pack_size'] == '100'
        assert item['supplier_website'].endswith('/'+item['supplier_id'].lower())
        assert not any('price' in field for field in item)


@pytest.mark.parametrize('part', generate())
def test_confirmat_solids(part):
    recipe = definition(part)
    p = resolve_thread(recipe['parameters'])
    d, length = p['diameter_mm'], p['length_mm']
    head = p['head_diameter_mm']
    assert p['thread_end_z_mm'] == length-p['shoulder_length_mm']
    assert p['thread_mode'] == 'partial'
    assert p['shank_length_min_mm'] > 0
    assert confirmat_thread_depth(.06, p) > confirmat_thread_depth(-.06, p)
    for variant, quality in recipe['variants'].items():
        mesh = build_model(p, variant, quality)
        assert mesh.is_volume and mesh.body_count == 1
        np.testing.assert_allclose(mesh.extents, [head, head, length], atol=1e-5)
        z = mesh.vertices[:, 2]
        radii = np.linalg.norm(mesh.vertices[:, :2], axis=1)
        assert radii[z == 0].max() == pytest.approx(p['tip_diameter_mm']/2)
        assert radii[np.isclose(z, p['thread_end_z_mm'])].min() == pytest.approx(d/2)
        band = radii[(z > p['pitch_mm']) & (z < 3*p['pitch_mm'])]
        assert min(band) == pytest.approx((p['thread_minor_diameter_mm'] if variant == 'full' else d)/2)
        section = mesh.section(plane_origin=[0, 0, length-p['socket_depth_mm']/2], plane_normal=[0, 0, 1])
        assert len(section.discrete) == 2
        hole = min(section.discrete, key=lambda loop: np.linalg.norm(loop[:, :2], axis=1).max())
        assert min(np.ptp(hole[:, :2], axis=0)) == pytest.approx(p['socket_across_flats_mm'], abs=1e-5)
    with pytest.raises(ValueError, match='shoulder'):
        validate_parameters(resolve_thread(dict(p, shoulder_length_mm=1)))


def test_geometry_only_does_not_require_blender(tmp_path):
    recipe = definition(generate()[0])
    with patch('screw_model_render.blender_executable', side_effect=AssertionError), \
         patch('screw_model_render.render_studio', side_effect=AssertionError), \
         patch('screw_model_views.export_views'):
        assert models.generate_assets(recipe, tmp_path, geometry_only=True)
    assert (tmp_path/'three_d_model/model_full.glb').is_file()
    assert not models.assets_exist(recipe, tmp_path)
