"""Offline regression tests for integration proposals, run by the integrations workflow."""
from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import yaml

import validate_integrations as validator

from validate_integrations import check_unit


class ProposalPathTests(unittest.TestCase):
    def test_explicit_paths_report_errors_and_continue(self):
        with TemporaryDirectory() as folder, patch.object(validator, "ROOT", Path(folder).resolve()):
            base = validator.ROOT / "integrations"
            template = base / "_template/integration.yaml"
            template.parent.mkdir(parents=True)
            template.touch()
            with redirect_stdout(StringIO()):
                self.assertEqual(validator.main([]), 0)
            bad = base / "bad.yaml"
            bad.write_bytes(bytes([255]))
            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(validator.main([str(template), str(base / "missing.yaml"),
                                                 str(base), str(bad), str(validator.ROOT)]), 1)
            for message in ("Copy the template", "not found", "file path", "UTF-8", "inside integrations"):
                self.assertIn(message, output.getvalue())


class DiagnosticTests(unittest.TestCase):
    def test_invalid_values_stay_out_of_diagnostics(self):
        sample = "synthetic-private-value-123456"
        with TemporaryDirectory() as folder:
            path = Path(folder) / "integration.yaml"
            for raw, hint in [
                (f"description: [{sample}", "line 1, column"),
                (f"execution: {{status_map: {{{sample}: invalid, 200: invalid}}}}", "execution/status_map/*"),
                (f"request: {sample}", "request: expected type object"),
                (f"request: {{method: {sample}}}", "request/method: choose one of GET, POST"),
                (f"token: {sample}\nrequest: [", "credential"),
            ]:
                with self.subTest(hint=hint):
                    path.write_text(raw, encoding="utf-8")
                    errors = "\n".join(validator.check(path, set()))
                    self.assertIn(hint, errors)
                    self.assertNotIn(sample, errors)


class RoutingTests(unittest.TestCase):
    def test_reserved_model_is_only_a_top_level_input_constraint(self):
        template = validator.ROOT / "integrations/_template/integration.yaml"
        doc = yaml.safe_load(template.read_text(encoding="utf-8"))
        inputs = doc["input_schema"]
        inputs["properties"]["metadata"] = {"type": "object", "properties": {"model": {"type": "string"}}}
        doc["output_example"]["model"] = "qwen-image"
        schema = validator.Draft202012Validator(validator.SCHEMA)
        with TemporaryDirectory() as folder, patch.object(validator, "ROOT", Path(folder)):
            path = validator.ROOT / "integrations" / doc["id"] / "integration.yaml"
            path.parent.mkdir(parents=True)
            for key in (None, "properties", "required"):
                with self.subTest(key=key):
                    proposal = deepcopy(doc)
                    if key == "properties":
                        proposal["input_schema"][key]["model"] = {"const": "qwen-image"}
                    elif key == "required":
                        proposal["input_schema"][key].append("model")
                    path.write_text(yaml.safe_dump(proposal), encoding="utf-8")
                    self.assertEqual(schema.is_valid(proposal), key is None)
                    errors = validator.check(path, set())
                    if key is None:
                        self.assertEqual(errors, [])
                    else:
                        self.assertEqual(len(errors), 1)
                        self.assertIn("reserved for SandBase routing", errors[0])


class PricingTests(unittest.TestCase):
    def test_editor_pricing_schema(self):
        schema = validator.SCHEMA["properties"]["pricing"]
        validator.Draft202012Validator.check_schema(schema)
        valid = validator.Draft202012Validator(schema).is_valid
        base = dict(source_url="https://example.org/pricing")
        self.assertTrue(valid(dict(base, model="free")))
        self.assertFalse(valid(dict(base, model="per_call")))
        self.assertTrue(valid(dict(base, model="per_call", usd=0.01)))
        usage = dict(base, model="per_unit", usd=0.01, unit="second", unit_field="billed_seconds")
        self.assertTrue(valid(usage))
        for key in ("usd", "unit", "unit_field"):
            with self.subTest(key=key):
                self.assertFalse(valid({k: v for k, v in usage.items() if k != key}))
                self.assertFalse(valid({**usage, key: "  "}))

    def test_proposal_validation(self):
        template = validator.ROOT / "integrations/_template/integration.yaml"
        doc = yaml.safe_load(template.read_text(encoding="utf-8"))
        doc["pricing"].update(model="per_unit", unit="hour", unit_field="duration_ms")
        with TemporaryDirectory() as folder, patch.object(validator, "ROOT", Path(folder)):
            path = validator.ROOT / "integrations" / doc["id"] / "integration.yaml"
            path.parent.mkdir(parents=True)
            path.write_text(yaml.safe_dump(doc), encoding="utf-8")
            errors = validator.check(path, set())
            self.assertEqual(len(errors), 1, errors)
            self.assertIn("milliseconds", errors[0])
            doc["pricing"]["unit_field"] = "billed_hours"
            path.write_text(yaml.safe_dump(doc), encoding="utf-8")
            self.assertEqual(validator.check(path, set()), [])

    def test_explicit_duration_mismatch(self):
        for field in ("duration_ms", "usage.durationMs", "usage.elapsedMS", "elapsed_milliseconds"):
            with self.subTest(field=field):
                errors = check_unit(dict(model="per_unit", unit="hour", unit_field=field))
                self.assertIn("milliseconds", errors[0])
                self.assertIn("hours", errors[0])

    def test_equivalent_units_and_custom_counters(self):
        for unit, field in (("ms", "duration_ms"), ("Hours", "usage.billed_hours"),
                            ("second", "elapsedSecs"), ("minute", "time_mins"),
                            ("result", "results.length"), ("hour", "usage.quantity"),
                            ("1k characters", "text.length")):
            with self.subTest(field=field):
                self.assertEqual(check_unit(dict(model="per_unit", unit=unit, unit_field=field)), [])

    def test_required_fields(self):
        for key in ("unit", "unit_field"):
            pricing = dict(model="per_unit", unit="hour", unit_field="billed_hours")
            pricing[key] = " "
            self.assertTrue(check_unit(pricing))
            del pricing[key]
            self.assertTrue(check_unit(pricing))

    def test_other_pricing_models(self):
        for model in ("free", "per_call"):
            self.assertEqual(check_unit(dict(model=model)), [])


if __name__ == "__main__":
    unittest.main()
