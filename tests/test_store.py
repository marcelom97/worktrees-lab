import json
import tempfile
import unittest
from pathlib import Path

from estimate import store

KITCHEN = json.loads((Path(__file__).parent.parent / "examples" / "kitchen.json").read_text(encoding="utf-8"))


class StoreTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self.tmp.name)
        self.write("kitchen", {"title": "Kitchen", "customer": "Demo A", "discount": 10, **KITCHEN})

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, data):
        (self.folder / f"{name}.json").write_text(json.dumps(data), encoding="utf-8")

    def test_load_computes_totals(self):
        e = store.load(self.folder, "kitchen")
        self.assertEqual(e["title"], "Kitchen")
        self.assertEqual(e["total_cents"], 178322)
        self.assertEqual(e["items"][0]["net_cents"], 21600)

    def test_title_and_customer_have_defaults(self):
        self.write("plain", KITCHEN)
        e = store.load(self.folder, "plain")
        self.assertEqual((e["title"], e["customer"], e["discount_percent"]), ("plain", "", 0))

    def test_list_all_summarises(self):
        self.assertEqual(
            [(e["id"], e["formatted"]["total"]) for e in store.list_all(self.folder)], [("kitchen", "1,783.22 EUR")]
        )

    def test_list_all_skips_files_that_are_not_estimate_ids(self):
        self.write("Bad Name", KITCHEN)
        self.write("_draft", KITCHEN)
        self.assertEqual([e["id"] for e in store.list_all(self.folder)], ["kitchen"])

    def test_missing_estimate_raises_key_error(self):
        with self.assertRaises(KeyError):
            store.load(self.folder, "nope")

    def test_path_outside_the_folder_is_refused(self):
        with self.assertRaises(KeyError):
            store.load(self.folder, "../kitchen")

    def test_sample_data_loads(self):
        self.assertEqual(len(store.list_all(store.DEFAULT_DIR)), 3)
