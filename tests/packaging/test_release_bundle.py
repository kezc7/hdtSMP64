import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree as ET

from scripts import release_bundle as bundle


class BundleTests(unittest.TestCase):
    def setUp(self):
        self.files = {"fomod/ModuleConfig.xml": (bundle.ROOT / "fomod tree/fomod/ModuleConfig.xml").read_bytes(),
                      "shared/SKSE/Plugins/Settle.ini": b"settings"}
        for variant in bundle.VARIANTS:
            for filename in bundle.BINARIES:
                self.files[f"variants/{variant}/SKSE/Plugins/{filename}"] = b"test"
        for name in ("configs.json", "configsPresets/Default.json", "localization/en.json"):
            self.files[f"shared/SKSE/Plugins/hdtSkinnedMeshConfigs/{name}"] = b"{}"

    def test_overlay(self):
        bundle.verify_overlay(self.files)
        info = ET.parse(bundle.ROOT / "fomod tree/fomod/info.xml")
        self.assertEqual(info.findtext("Version"), (bundle.ROOT / "VERSION").read_text().strip())
        self.assertEqual(info.findtext("Name"), "FSMP Community Edition")

    def test_variant_missing_companion(self):
        del self.files["variants/avx2/SKSE/Plugins/Settle.dll"]
        with self.assertRaisesRegex(ValueError, "avx2"):
            bundle.verify_overlay(self.files)

    def test_duplicate_variant(self):
        name = "fomod/ModuleConfig.xml"
        self.files[name] = self.files[name].replace(b"variants/avx512", b"variants/avx2")
        with self.assertRaisesRegex(ValueError, "duplicated"):
            bundle.verify_overlay(self.files)

    def test_bad_destination(self):
        name = "fomod/ModuleConfig.xml"
        self.files[name] = self.files[name].replace(b'destination=""', b'destination="../"')
        with self.assertRaisesRegex(ValueError, "data root"):
            bundle.verify_overlay(self.files)

    def test_archive_paths(self):
        for name in ("/etc/test", "dir/../secret", "dir\\file", "A:/test", ".git/config", "bad./path"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                bundle.safe_name(name)
        with TemporaryDirectory() as tmp, self.assertRaisesRegex(ValueError, "duplicate"):
            bundle.write_zip(Path(tmp) / "files.zip", {"Settle.dll": b"a", "settle.dll": b"b"})

    def test_symbol_identity(self):
        import struct
        pdb = bytearray(4 * 512)
        pdb[:24] = b"Microsoft C/C++ MSF 7.00"
        struct.pack_into("<6I", pdb, 32, 512, 0, 4, 16, 0, 1)
        struct.pack_into("<I", pdb, 512, 2)
        struct.pack_into("<4I", pdb, 1024, 2, 0, 28, 3)
        struct.pack_into("<I16s", pdb, 1536 + 8, 2, b"x" * 16)
        dll = b"RSDS" + b"x" * 16 + struct.pack("<I", 2) + b"Settle.pdb\0"
        bundle.verify_symbols(dll, pdb, "Settle.pdb")
        for bad in (dll.replace(b"Settle", b"%%%Settle"), dll.replace(b"xxx", b"yyy")):
            with self.assertRaisesRegex(ValueError, "identity"):
                bundle.verify_symbols(bad, pdb, "Settle.pdb")

    def test_path_scan(self):
        for encoding in ("ascii", "utf-16-le"):
            with self.assertRaises(ValueError):
                bundle.scan_paths("symbols", "C:/Users/example/build".encode(encoding))
            bundle.scan_paths("symbols", "C:/Users/runneradmin/build".encode(encoding))

    def test_shipped_configs(self):
        configs = bundle.ROOT / "configs"
        template = json.loads((configs / "localization/en.json").read_text(encoding="utf-8-sig"))
        for file in configs.rglob("*.json"):
            data = json.loads(file.read_text(encoding="utf-8-sig"))
            if file.parent.name == "localization":
                self.assertFalse(data.keys() - template.keys(), file.name)

    def test_font_and_notice(self):
        fonts = bundle.ROOT / "configs/fonts"
        data = (fonts / "FSMPMono.ttf").read_bytes()
        self.assertEqual(bundle.sha256(data), "af0bff7599c3df3831755c16e39b3c496df74b8c8d8a1161b14dc8461be17cb4")
        self.assertIn("SIL Open Font License".encode("utf-16-be"), data)
        notice = (fonts / "FSMPMono.LICENSE.txt").read_text(encoding="utf-8")
        self.assertIn("Copyright 2015 The Roboto Mono Project Authors", notice)
        self.assertIn("SIL OPEN FONT LICENSE Version 1.1", notice)

    def test_workflow(self):
        workflow = (bundle.ROOT / ".github/workflows/build.yml").read_text()
        options = re.findall(r"option\((BUILD_[A-Z_]+_TESTS)", (bundle.ROOT / "CMakeLists.txt").read_text())
        self.assertTrue(options)
        for option in options:
            self.assertIn(f"-D{option}=ON", workflow)
        for path in (bundle.ROOT / ".github/workflows").glob("*.yml"):
            content = path.read_text(encoding="utf-8")
            self.assertNotRegex(content.lower(), r"nexus|contents: write|gh release|git push|gh pr merge")
            for action in re.findall(r"uses: (\S+)", content):
                self.assertRegex(action, r"@[0-9a-f]{40}$")
