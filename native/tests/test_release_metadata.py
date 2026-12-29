# SPDX-License-Identifier: GPL-3.0-or-later
"""Keep generated player metadata aligned with the source mod declaration."""
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]


class ReleaseMetadataTest(unittest.TestCase):
    def test_player_package_matches_mod_declaration(self):
        package = json.loads((ROOT/'package.json').read_text(encoding='utf-8'))
        mod = ET.fromstring((ROOT/'mod.xml').read_bytes())
        for field in ('name', 'author', 'description', 'version'):
            self.assertEqual(package[field], mod.attrib[field], field)
        declaration = mod.find('cc2mce')
        self.assertIsNotNone(declaration, 'CC2X declaration missing from mod.xml')
        for field in ('id', 'api', 'lua_api'):
            self.assertEqual(str(package[field]), declaration.get(field), field)

    def test_package_matches_the_sdk_contract(self):
        package = json.loads((ROOT/'package.json').read_text(encoding='utf-8'))
        sdk = json.loads((ROOT/'cc2x-sdk.json').read_text(encoding='utf-8'))
        self.assertEqual(package['api'], sdk['api_version'])
        self.assertEqual(package['lua_api'], sdk['lua_api_version'])
        self.assertCountEqual(package['runtime_capabilities'], sdk['runtime_capabilities'])
