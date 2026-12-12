import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]


class Contracts(unittest.TestCase):
    def test_descriptor(self):
        project = json.loads((ROOT / "HurricaneParty.uproject").read_text())
        self.assertEqual(project["EngineAssociation"], "5.8")
        self.assertIn("Water", [p["Name"] for p in project["Plugins"] if p["Enabled"]])
        name = project["Modules"][0]["Name"]
        for file in (f"{name}.Target.cs", f"{name}Editor.Target.cs",
                     f"{name}/{name}.Build.cs", f"{name}/{name}.cpp"):
            self.assertIn(name, (ROOT / "Source" / file).read_text())

    def test_private_schema(self):
        schema = json.loads((ROOT / "Factory/telemetry.v0.json").read_text())
        self.assertFalse(schema["additionalProperties"])
        for key in ("consent", "expires", "seed", "tick", "build", "stateHash", "session"):
            self.assertIn(key, schema["required"])
            self.assertIn(key, schema["properties"])
        self.assertEqual(schema["properties"]["consent"]["const"], True)
