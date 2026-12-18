"""Offline tests for the planning board and diagnostics, with synthetic records."""
import copy
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import board
import coverage_v3 as cov
import evidence_check as ev


def write(path, data):
    path.write_text(json.dumps(data), encoding="utf-8")


def example():
    fields = {k: "a" * 64 for k in ev.REQUIRED | {"pc"}}
    policy = {k: "b" * 64 for k in ev.IDENTITY}
    policy.update(schema=ev.SCHEMA, permitted=sorted(ev.AXIOMS),
                  cases=[dict(id=c * 64, fields=fields.copy()) for c in "12"])
    run = copy.deepcopy(policy)
    run.update(executed=policy["binary"], clean=True, full_check=True,
               project_assumptions=[], used=["Prim.Axiom.lem"])
    return policy, run


class Evidence(unittest.TestCase):
    def test_order_independent(self):
        p, r = example()
        r["cases"].reverse()
        self.assertEqual(ev.compare(p, r)["status"], "shadow_match")

    def test_field_difference(self):
        p, r = example()
        r["cases"][1]["fields"]["cu"] = "0" * 64
        self.assertEqual(ev.compare(p, r)["differences"], [{"id": "2"*64, "field": "cu"}])

    def test_identity(self):
        for key in ev.IDENTITY | {"executed"}:
            p, r = example()
            r[key] = "f" * 64
            with self.subTest(key=key), self.assertRaises(ValueError):
                ev.compare(p, r)

    def test_missing_or_changed_checks(self):
        for change in ({"clean": 1}, {"full_check": False}, {"used": ["other"]},
                       {"permitted": []}, {"project_assumptions": ["P1"]},
                       {"schema": "new"}, {"status": "passed"}, {"used": None}):
            p, r = example()
            with self.subTest(change=change), self.assertRaises(ValueError):
                ev.compare(p, dict(r, **change))

    def test_population(self):
        p, r = example()
        for cases in ([], r["cases"][:1], r["cases"][:1]*2,
                      [r["cases"][0], dict(r["cases"][1], id="4"*64)]):
            with self.assertRaises(ValueError):
                ev.compare(p, dict(r, cases=cases))
        with self.assertRaises(ValueError):
            ev.compare(dict(p, cases=[]), dict(r, cases=[]))

    def test_mask(self):
        for field in ("pc", "cu"):
            p, r = example()
            del r["cases"][0]["fields"][field]
            with self.assertRaises(ValueError):
                ev.compare(p, r)

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            a, b = Path(tmp)/"expected", Path(tmp)/"observed"
            p, r = example()
            write(a, p)
            write(b, r)
            self.assertEqual(ev.main([str(a), str(b)]), 0)
            r["cases"][0]["fields"]["r0"] = "e" * 64
            write(b, r)
            self.assertEqual(ev.main([str(a), str(b)]), 1)
            b.write_text('{"id":1,"id":1}', encoding="utf-8")
            self.assertEqual(ev.main([str(a), str(b)]), 2)


class Census(unittest.TestCase):
    def test_empty_or_bad(self):
        for line in ("# comment", "$ op=111 : ok", "$ op=07 op=05 : ok",
                     "$ op=07 : unknown", "garbage"):
            with self.assertRaises(ValueError):
                cov.count_rows(line)

    def test_pin(self):
        with self.assertRaises(ValueError):
            cov.inspect(b"$ op=07 : ok")

    def test_coverage(self):
        rows = cov.count_rows("$ op=16 : ok # op=95\n$ op=9D : vfy")
        self.assertEqual((rows["direct"], rows["including_alternate_exit"]), (0, 1))
        self.assertEqual(cov.count_rows("$ op=0F : err")["direct"], 1)


class Planning(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.base = self.root / "board"
        (self.base/"submissions").mkdir(parents=True)
        (self.base/"reviews").mkdir()
        (self.root/"PINS").write_text("test pin", encoding="utf-8")
        self.plan = board.read(board.ROOT/"board/contracts.json")
        write(self.base/"contracts.json", self.plan)

    def report(self):
        return board.evaluate(self.root)

    def submit(self, key="P0-01", state="submitted"):
        row = next(x for x in self.report()["contracts"] if x["id"] == key)
        data = board.template(row)
        data.update(commit="b"*40, state=state, summary="synthetic", checks=["mock"],
                    artifacts=["example"], limitations="synthetic", cost="example")
        write(self.base/"submissions"/(key+".json"), data)
        return data

    def review(self, data, decision):
        key = data["id"]
        write(self.base/"reviews"/(key+".json"),
              dict(id=key, decision=decision, reason="test", submission=board.fingerprint(data)))

    def test_order_and_independence(self):
        self.assertEqual(self.report()["next"], "P0-01")
        self.submit(state="blocked")
        self.assertEqual(self.report()["next"], "P0-02")
        self.assertEqual(self.report()["contracts"][2]["state"], "waiting")

    def test_review_and_resubmit(self):
        item = self.submit()
        self.assertEqual(self.report()["review_queue"], ["P0-01"])
        self.review(item, "changes")
        self.assertEqual(self.report()["next"], "P0-01")
        self.review(item, "accepted")
        self.assertEqual(self.report()["contracts"][0]["state"], "accepted")
        self.submit("P0-03")
        item["summary"] = "updated"
        write(self.base/"submissions/P0-01.json", item)
        rows = self.report()["contracts"]
        self.assertEqual((rows[0]["state"], rows[2]["state"]), ("submitted", "stale"))

    def test_parent_approval(self):
        parent = self.submit()
        child = self.submit("P0-03")
        self.review(child, "accepted")
        self.assertEqual(self.report()["contracts"][2]["state"], "submitted")
        self.review(parent, "accepted")
        self.assertEqual(self.report()["contracts"][2]["state"], "accepted")

    def test_pin_drift(self):
        self.review(self.submit(), "accepted")
        (self.root/"PINS").write_text("different", encoding="utf-8")
        self.assertEqual(self.report()["contracts"][0]["state"], "stale")

    def test_unauthorized_acceptance(self):
        self.submit(state="accepted")
        with self.assertRaises(ValueError):
            self.report()

    def test_stop(self):
        self.submit(state="stop")
        self.assertTrue(self.report()["stop"])
        self.assertIsNone(self.report()["next"])

    def test_hold_survives_resubmission(self):
        self.review(self.submit(), "hold")
        self.submit(state="blocked")
        self.assertTrue(self.report()["stop"])

    def test_report_stops(self):
        (self.root/"notes").mkdir()
        (self.root/"notes/phase0-report.md").touch()
        self.assertIsNone(self.report()["next"])

    def test_bad_graph(self):
        self.plan["contracts"][0]["needs"] = ["P0-09"]
        with self.assertRaises(ValueError):
            board.cards(self.plan)

    def test_whole_plan_terminates(self):
        for card in self.plan["contracts"]:
            self.assertEqual(self.report()["next"], card["id"])
            self.review(self.submit(card["id"]), "accepted")
        self.assertTrue(self.report()["stop"])
        self.assertIsNone(self.report()["next"])


if __name__ == "__main__":
    unittest.main()
