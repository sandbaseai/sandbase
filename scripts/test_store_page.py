import unittest

from build_catalog import build_record, store_page


class StorePageTests(unittest.TestCase):
    def test_free_llm_uses_store_slug_without_changing_request_id(self):
        for variant in ("", "-1214"):
            name = f"deepseek/deepseek-v4.1-flash{variant}:free"
            slug = f"deepseek-v4.1-flash{variant}-free"
            raw = dict(name=name, type="llm", vendor_slug="deepseek", model_slug=slug)
            record = build_record(raw, {"flags": {}, "dropped_outputs": 0})
            self.assertEqual(record["name"], name)
            self.assertEqual(record["page_url"], f"https://www.sandbase.ai/models/deepseek/{slug}")

    def test_use_supplied_slug_even_when_not_derived_from_name(self):
        raw = dict(name="vendor/alias:free", type="llm", vendor_slug="brand", model_slug="series/model")
        self.assertEqual(store_page(raw), "https://www.sandbase.ai/models/brand/series/model")

    def test_legacy_and_api_routes(self):
        for raw in (dict(name="v/m:free", type="llm"), dict(name="v/m", type="api", vendor_slug="v", model_slug="m")):
            self.assertEqual(store_page(raw), "https://www.sandbase.ai/model/" + raw["name"])
