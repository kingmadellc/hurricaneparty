import unittest

from hygiene import record_errors


class Records(unittest.TestCase):
    title = "CR-014 · Small icon"
    folder = "Records/CR-014/"
    progress = folder + "README.md"
    note = "2026-12-13 · CR-014 · Checked the icon."

    def errors(self, extra=None, prior=None, title=None):
        records = {self.progress: self.note, **(extra or {})}
        return list(record_errors(title or self.title, prior or set(), set(records),
                                  records.__getitem__))

    def test_normal_and_repeated_decision_ids(self):
        self.assertEqual(self.errors(), [])
        self.assertEqual(self.errors({self.folder + "decisions.md":
                                      self.note + "\n\n" + self.note + " Again."}), [])

    def test_every_shared_file_is_frozen(self):
        for path in ("DECISIONS.md", "progress.md", "Art/ASSET_LEDGER.md",
                     "Design/Creative-Index.md", "Progress.md"):
            with self.subTest(path=path):
                self.assertTrue(self.errors({path: self.note}))

    def test_missing_empty_and_wrong_folder(self):
        self.assertTrue(list(record_errors(self.title, set(), {"README.md"}, str)))
        for extra in ({self.progress: " "}, {"Records/CR-015/README.md": self.note},
                      {self.folder + "elsewhere.txt": "extra"},
                      {"records/CR-014/README.md": self.note}):
            self.assertTrue(self.errors(extra))

    def test_existing_id_and_past_records_are_immutable(self):
        self.assertTrue(self.errors(prior={self.progress}))
        self.assertTrue(self.errors({"Records/M0-004/README.md": self.note},
                                    prior={"Records/M0-004/README.md"}))

    def test_invalid_dates_and_missing_decision_fields(self):
        for text in ("2026-02-29 · D004 · Invalid", "2026-12-13 · D004 · ",
                     "undated", self.note + "\n12/13/2026 · D005 · Invalid"):
            with self.subTest(text=text):
                self.assertTrue(self.errors({self.folder + "decisions.md": text}))
        self.assertTrue(self.errors({self.progress: "2026-13-12 · CR-014 · Invalid"}))

    def test_assets(self):
        self.assertTrue(self.errors({"Art/Logo.png": "image"}))
        self.assertEqual(self.errors({"Art/Logo.png": "image",
                                      self.folder + "assets.md": "Logo provenance"}), [])

    def test_retired_id_and_revision(self):
        for key in ("CR-011", "CR-013-A-06"):
            p = f"Records/{key}/README.md"
            errors = list(record_errors(f"{key} · Update", set(), {p},
                                        lambda _: f"2026-12-13 · {key} · Update."))
            self.assertEqual(bool(errors), key == "CR-011")
