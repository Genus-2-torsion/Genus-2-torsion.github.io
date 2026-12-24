#!/usr/bin/env python3
"""Contract tests of the Python layer (no Magma needed; run by CI).

  python3 pipeline/tests/test_pipeline.py
"""

from __future__ import annotations

import csv
import math
import sys
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))

import gsplit  # noqa: E402
import knowledge  # noqa: E402
import qsplit  # noqa: E402
import verify  # noqa: E402
from common import (CLASSES, CURVES_DIR, KNOWLEDGE_DIR, coeffs_to_strings, group_bracket, group_key, group_sort_key, is_invariant_factors,  # noqa: E402
                    key_to_group, parse_poly, poly_to_string, read_json)


class PolyTests(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(coeffs_to_strings(parse_poly("x^5 - 8*x^4 + 16*x^3 - x")), ["0", "-1", "0", "16", "-8", "1"])
        self.assertEqual(coeffs_to_strings(parse_poly("(3/2)*x^2 - x/2 + 1")), ["1", "-1/2", "3/2"])
        self.assertEqual(coeffs_to_strings(parse_poly("0")), ["0"])
        self.assertEqual(coeffs_to_strings(parse_poly("-x^6+x")), ["0", "1", "0", "0", "0", "0", "-1"])
        for bad in ("x^2*x", "x^2 x", "x +", "2**x", "y^2", "x^2; quit", "eval(1)"):
            with self.assertRaises(ValueError, msg=bad):
                parse_poly(bad)

    def test_roundtrip(self):
        s = "x^6 - 7*x^5 + 8*x^4 + 16*x^3 - 5*x^2 - 5*x"
        self.assertEqual(poly_to_string(coeffs_to_strings(parse_poly(s))), s)


class GroupTests(unittest.TestCase):
    def test_keys(self):
        self.assertEqual(group_key([2, 2, 12]), "2.2.12")
        self.assertEqual(group_key([]), "1")
        self.assertEqual(key_to_group("2.2.12"), [2, 2, 12])
        self.assertEqual(key_to_group("1"), [])
        self.assertTrue(is_invariant_factors([2, 2, 12]) and is_invariant_factors([]) and is_invariant_factors([31]))
        self.assertFalse(is_invariant_factors([2, 3]) or is_invariant_factors([1, 2]) or is_invariant_factors([2, 2, 2, 2, 2]))
        self.assertLess(group_sort_key([40]), group_sort_key([2, 2]))


class ValidateTests(unittest.TestCase):
    def test_accepts(self):
        v = verify.validate({"f": "x^5 - 8*x^4 + 16*x^3 - x", "h": "x", "group": [2, 4], "class": "simple"})
        self.assertEqual((v["f"], v["h"], v["group"], v["class"]), (["0", "-1", "0", "16", "-8", "1"], ["0", "1"], [2, 4], "simple"))
        v = verify.validate({"coeffs": [[0, -1, 0, 16, -8, 1], [0, 1]], "group": "[2,4]", "class": "geometrically split"})
        self.assertEqual(v["class"], "split")
        v = verify.validate({"f": "x^5+1", "cover": {"cremona": "19a1", "p": [1, 2], "q": [3], "hh": [1]}})
        self.assertEqual(v["cover"]["cremona"], "19a1")

    def test_lmfdb_conductor_override(self):
        ogg = {"conductor": "793600", "conductor_note": "the exponent of 2 in the conductor was computed with Ogg's formula, ..."}
        self.assertEqual(verify.lmfdb_conductor_override(ogg, {"label": "775.a.1"}), "775")
        self.assertEqual(verify.lmfdb_conductor_override(ogg, {"label": ""}), "")
        self.assertEqual(verify.lmfdb_conductor_override(ogg, {"label": "777.a.1"}), "")        # odd parts differ
        self.assertEqual(verify.lmfdb_conductor_override({"conductor": "793600", "conductor_note": ""}, {"label": "775.a.1"}), "")
        self.assertEqual(verify.lmfdb_conductor_override(None, {"label": "775.a.1"}), "")
        self.assertEqual(verify._factor_str(176400), "2^4 * 3^2 * 5^2 * 7^2")

    def test_apply_conductor_weil_restriction(self):
        """A Jacobian isogenous over Q to a Weil restriction Res_{K/Q} E gets the rigorous conductor d_K^2 N(f_E)
        (Milne 1972, Prop. 1), also when Magma's genus-2 Conductor fails (2026-11-15)."""
        wres = {"field": "Q(sqrt(-11))", "field_discriminant": "-11", "conductor_norm": "12497190300", "conductor": "1512160026300"}
        why = verify.conductor_missing_reason(False, "Fibre blowups over number fields not yet implemented")
        curve = {}
        verify.apply_conductor(curve, None, {}, None, why, None, wres)
        self.assertEqual((curve["conductor"], curve["conductor_source"], curve["conductor_factored"]),
                         ("1512160026300", "Weil restriction of an elliptic curve", "2^2 * 3^4 * 5^2 * 7^2 * 11^2 * 23 * 37^2"))
        self.assertIn("d_K^2 N(f_E) = (-11)^2 * 12497190300", curve["conductor_note"])
        self.assertIn("Fibre blowups", curve["conductor_note"])
        # a different Magma value (Ogg's formula at 2) is recorded, and the rigorous value is used
        cond = {"minimal_model": None, "minimal_discriminant": "", "minimal_discriminant_factored": "",
                "conductor": "6048640105200", "conductor_factored": "", "conductor_note": ""}
        curve = {}
        verify.apply_conductor(curve, cond, {}, None, "", None, wres)
        self.assertEqual((curve["conductor"], curve["conductor_magma"]), ("1512160026300", "6048640105200"))
        self.assertIn("no correctness guarantee", curve["conductor_note"])
        # an isogenous product over Q takes precedence
        prod = {"ainvs": [["0", "1", "1", "-9", "-15"], ["0", "1", "1", "1", "0"]], "conductors": ["19", "19"], "conductor": "361"}
        curve = {}
        verify.apply_conductor(curve, None, {}, prod, why, None, wres)
        self.assertEqual(curve["conductor_source"], "isogenous product of elliptic curves")
        # the census curve 2.12.c, on which Magma's genus-2 Conductor fails
        cert = read_json(ROOT / "data" / "curves" / "2.12.c.json")
        self.assertEqual((cert["curve"]["conductor"], cert["curve"]["conductor_source"]),
                         ("1512160026300", "Weil restriction of an elliptic curve"))
        self.assertEqual(cert["split"]["weil_restriction"]["conductor_norm"], "12497190300")
        # re-verified 2026-11-15: 11.b gets its first conductor; 16.c's Ogg-formula value was too large by 2^10;
        # 4.c and 2.2.2.4.c agree with their LMFDB labels
        expected = {"11.b": "11712800", "16.c": "329188827413836153764", "4.c": "775", "2.2.2.4.c": "176400",
                    "2.2.2.2.b": "784", "2.2.4.c": "4752", "2.2.6.c": "6912", "2.8.c": "979254391500", "4.4.c": "48384",
                    "8.c": "2560"}
        for cid, n in expected.items():
            c = read_json(ROOT / "data" / "curves" / f"{cid}.json")
            self.assertEqual((c["curve"]["conductor"], c["curve"]["conductor_source"]), (n, "Weil restriction of an elliptic curve"), cid)
        self.assertEqual(read_json(ROOT / "data" / "curves" / "16.c.json")["curve"]["conductor_magma"], "337089359271768221454336")

    def test_apply_conductor_without_magma_conductor(self):
        """When Magma's conductor fails, the minimal model it wrote first is kept, the note says why, and an
        isogenous product's conductor is not described as agreeing with a Magma value that does not exist (2026-10-20)."""
        partial = {"ok": False, "minimal_model": {"f": ["-2"], "h": []}, "minimal_discriminant": "-28768731136",
                   "minimal_discriminant_factored": "-1 * 2^22 * 19^3"}
        why = verify.conductor_missing_reason(False, "Fibre blowups over number fields not yet implemented")
        curve = {}
        verify.apply_conductor(curve, None, {"label": "1521.d.2"}, None, why, partial)
        self.assertEqual((curve["minimal_discriminant"], curve["conductor"], curve["conductor_factored"], curve["conductor_source"]),
                         ("-28768731136", "1521", "3^2 * 13^2", "lmfdb label"))
        self.assertIn("failed on this curve: Fibre blowups", curve["conductor_note"])
        prod = {"ainvs": [["0", "1", "1", "-9", "-15"], ["0", "1", "1", "1", "0"]], "conductors": ["19", "19"], "conductor": "361"}
        curve = {}
        verify.apply_conductor(curve, None, {"label": "361.a.1"}, prod, why, partial)
        self.assertEqual((curve["conductor"], curve["conductor_source"]), ("361", "isogenous product of elliptic curves"))
        self.assertNotIn("Magma", curve["conductor_note"])
        curve = {}
        verify.apply_conductor(curve, None, {}, None, verify.conductor_missing_reason(True, ""), None)
        self.assertEqual((curve["minimal_model"], curve["conductor"]), (None, ""))
        self.assertIn("time limit", curve["conductor_note"])
        # a job that logged its marker after an error (Magma carries on) left only the minimal model: not a result
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            cfile = Path(d) / "conductor.json"
            cfile.write_text('{"ok":false,"minimal_model":{"f":["1"],"h":[]},"minimal_discriminant":"1","minimal_discriminant_factored":"1"}')
            self.assertIsNone(verify.conductor_result(cfile, "MINIMAL_MODEL_DONE\nCONDUCTOR_DONE"))
            cfile.write_text('{"ok":true,"minimal_model":{"f":["1"],"h":[]},"conductor":"361","conductor_factored":"19^2","conductor_note":"","cputime":1}')
            self.assertEqual(verify.conductor_result(cfile, "CONDUCTOR_DONE")["conductor"], "361")
            out = Path(d) / "conductor.stdout"
            out.write_text("System Error: User memory limit has been reached\n")
            self.assertEqual(verify.magma_error(out), "User memory limit has been reached")
        # every census curve has a minimal model (the ten missing ones were filled by fill_conductors.py on 2026-10-20)
        for p in sorted(CURVES_DIR.glob("*.json")):
            self.assertTrue(read_json(p)["curve"].get("minimal_model"), p.name)

    def test_rejects(self):
        for bad in ({"f": "x^7 + 1"}, {"f": "x^5 + 1; quit"}, {"f": "x^5+1", "group": [2, 3]}, {"f": "x^5+1", "class": "cm"},
                    {"f": "x^5+1", "cover": {"p": [1], "q": [1], "hh": [1]}}, {"f": "0"}):
            with self.assertRaises(verify.Reject, msg=str(bad)):
                verify.validate(bad)


class KnowledgeTests(unittest.TestCase):
    def test_exact_44_for_geometrically_split_q_simple_jacobians(self):
        combined = knowledge.infinite_record("split", "4.4")
        self.assertEqual(combined["grade"], "exact")
        self.assertIn("ThisSite", combined["sources"])
        rec = combined["by_class"]["gsplit"]
        self.assertEqual(rec["grade"], "exact")
        self.assertEqual(rec["proof_url"], knowledge.SOURCES[rec["sources"][0]]["url"])
        self.assertTrue((ROOT / rec["proof_url"]).is_file())
        self.assertIn(rec["proof_url"], (ROOT / "candidates.html").read_text(encoding="utf-8"))
        self.assertNotIn("by_class", knowledge.infinite_record("simple", "4.4"))

    def test_sources_exist(self):
        for side in ("simple", "split"):
            for key in list(knowledge._SIMPLE_EXACT) + list(knowledge._SIMPLE_FAMILY) + list(knowledge._SPLIT_FAMILY) + list(knowledge._SPLIT_EXACT):
                rec = knowledge.infinite_record(side, key)
                self.assertIn(rec["grade"], ("exact", "family", "open", "finite", "impossible"))
                for s in rec["sources"]:
                    self.assertIn(s, knowledge.SOURCES, f"{side} {key}: unknown source {s}")

    def test_tables_covered(self):
        """Every group of the paper's Table 1 has an explicit record on the simple side (exact, family, or an
        open note), and the record's 72 nontrivial groups plus the trivial group are exactly Table 1."""
        import ast
        t1 = []
        for line in (KNOWLEDGE_DIR / "sources" / "table1.txt").read_text().splitlines():
            if line and not line.startswith("#"):
                t1.append(group_key(ast.literal_eval(line.split("|")[0])))
        self.assertEqual(len(t1), 73)
        recorded = set(knowledge._SIMPLE_EXACT) | set(knowledge._SIMPLE_FAMILY) | set(knowledge._SIMPLE_OPEN_NOTES)
        # groups first realized for simple Jacobians after the paper, with a family certified here
        after_paper = {"3.12", "2.2.16"}   # [2,2,16]: first simple curve 2.2.16.b (Sutherland, November 2026)
        self.assertTrue(recorded <= set(t1) | after_paper, recorded - set(t1) - after_paper)
        # 39 of the record, minus [15] (containment only) and [4,8] (no certificate), plus the trivial group and
        # the groups certified here: [2,2,2,12], [3,12], [19], and the residue-class families of 2026-10-13
        # [13], [15], [16], [17], [24], [25], [26], [2,14], [2,16], [2,2,8], [2,2,14], [2,4,4] (2026-10-14),
        # and [3,6], [2,2,6], [2,2,12] (2026-10-18), [3,9], [4,8], [2,4,8], [28] (2026-10-19)
        self.assertEqual(len(knowledge._SIMPLE_EXACT), 64)
        self.assertEqual(knowledge.infinite_record("simple", "2.18")["grade"], "exact")   # rational family of 2026-11-16
        self.assertEqual(knowledge.infinite_record("simple", "40")["grade"], "exact")   # relation-lattice family of 2026-11-14
        self.assertEqual(knowledge.infinite_record("simple", "6.6")["grade"], "exact")   # BFT family of 2026-11-14
        self.assertEqual(knowledge.infinite_record("simple", "2.2.16")["grade"], "exact")   # family of 2026-11-14
        self.assertEqual(knowledge.infinite_record("simple", "28")["grade"], "exact")   # Platonov–Fedorov 2018
        self.assertEqual(knowledge.infinite_record("simple", "2.4.8")["grade"], "exact")
        self.assertEqual(knowledge.infinite_record("simple", "3.9")["grade"], "exact")
        self.assertEqual(len(knowledge._SIMPLE_FAMILY), 0)
        for key in ("13", "15", "16", "17", "19", "24", "25", "26", "2.14", "2.16", "2.2.8", "2.2.14", "2.2.2.12", "2.4.4"):
            self.assertEqual(knowledge.infinite_record("simple", key)["grade"], "exact", key)
        self.assertEqual(knowledge.infinite_record("simple", "4.8")["grade"], "exact")   # open 2026-10-13 .. 2026-10-19
        # every simple-side exact grade names a residue-class certificate log present here (audit of 2026-10-18)
        import re
        for key, (note, _src) in knowledge._SIMPLE_EXACT.items():
            logs = re.findall(r"family_[A-Za-z0-9_]+_certificate\.log", note)
            self.assertTrue(logs, key)
            for name in logs:
                self.assertTrue((KNOWLEDGE_DIR / "sources" / name).exists(), (key, name))
        t2 = []
        for line in (KNOWLEDGE_DIR / "sources" / "table2.txt").read_text().splitlines():
            if line and not line.startswith("#"):
                t2.append(group_key(ast.literal_eval(line.split("|")[0])))
        self.assertEqual(len(t2), 77)
        self.assertTrue(set(knowledge._SPLIT_FAMILY) <= set(t2))
        hlp_open = [k for k in knowledge._SPLIT_OPEN_NOTES
                    if "HLP2000" in knowledge.infinite_record("split", k)["sources"]]
        self.assertEqual(len(knowledge._SPLIT_FAMILY) + len(hlp_open), 20)   # HLP Table 1
        # split [11] (2026-10-20): open, with a remark on why the construction of 11.b gives no family
        rec = knowledge.infinite_record("split", "11")
        self.assertEqual((rec["grade"], rec["sources"]), ("open", ["BNSS2026", "ThisSite"]))
        self.assertIn("split_11_remark.log", rec["note"])
        self.assertTrue((KNOWLEDGE_DIR / "sources" / "split_11_remark.log").exists())
        self.assertEqual(knowledge.infinite_record("split", "7.7")["sources"], ["HLP2000"])
        self.assertEqual(list(knowledge._SPLIT_FAMILY_OTHER), ["48"])                             # Howe 2015
        self.assertEqual(knowledge.infinite_record("split", "48")["grade"], "exact")             # Howe 2015 family, certified 2026-10-19
        self.assertEqual([k for k in knowledge._recorded_keys("split") if knowledge.infinite_record("split", k)["grade"] == "family"], [])
        # split side: [8,8], [2,2,2,16] and (2026-10-18) [14], [2,10], [2,14], [2,2,10], [2,2,2,6], [4,12], [18], [2,18] certified here (family_*_split_certificate.log)
        self.assertEqual(list(knowledge._SPLIT_EXACT)[:10], ["8.8", "2.2.2.16", "14", "2.10", "2.14", "2.2.10", "2.2.2.6", "4.12", "18", "2.18"])
        # the split-side sweep of 2026-10-19: 58 more, among them [3,24], [2,30], [2,48], [27], [36] (graded open before)
        self.assertEqual(len(knowledge._SPLIT_EXACT), 70)   # with [48] (Howe 2015) and [4,16] (2026-10-20)
        for key, (note, _src) in knowledge._SPLIT_EXACT.items():
            logs = re.findall(r"family_[A-Za-z0-9_]+_certificate\.log", note)
            self.assertTrue(logs, key)
            for name in logs:
                self.assertTrue((KNOWLEDGE_DIR / "sources" / name).exists(), (key, name))
        self.assertEqual(knowledge.infinite_record("split", "8.8")["grade"], "exact")
        # simple side: since 2026-10-18 no group is graded "family" (the last three got their own families)
        for key in ["3.6", "2.2.6", "2.2.12"]:
            self.assertEqual(knowledge.infinite_record("simple", key)["grade"], "exact")
        self.assertEqual(knowledge.infinite_record("split", "2.2.2.16")["grade"], "exact")
        names = {"2.4.4": "family_244_certificate.log", "8.8": "family_88_split_certificate.log", "2.2.2.16": "family_22216_split_certificate.log",
                 "14": "family_14_split_certificate.log", "2.10": "family_210_split_certificate.log", "2.14": "family_214_split_certificate.log",
                 "2.2.10": "family_2210_split_certificate.log", "2.2.2.6": "family_2226_split_certificate.log",
                 "4.12": "family_412_split_certificate.log", "18": "family_18_split_certificate.log",
                 "2.18": "family_218_split_certificate.log"}
        for key in names:
            side = "simple" if key == "2.4.4" else "split"
            name = names[key]
            self.assertIn(name, knowledge.infinite_record(side, key)["note"])
            self.assertTrue((KNOWLEDGE_DIR / "sources" / name).exists(), name)

    def test_exclusions(self):
        """The census groups excluded in each class, with the proof page of each exclusion (2026-10-21)."""
        keys = [e["key"] for e in read_json(ROOT / "data" / "groups.json")["groups"]]
        found = {cls: {} for cls in ("qsplit", "gsplit")}
        for key in keys:
            for cls, ex in knowledge.exclusions_record(key).items():
                found[cls][key] = ex["sources"][0]
                self.assertTrue((ROOT / ex["proof_url"]).exists(), ex["proof_url"])
                for s in ex["sources"]:
                    self.assertIn(s, knowledge.SOURCES, (key, cls, s))
        mazur = ["11", "13", "17", "19", "22", "23", "26", "29", "31", "33", "34", "39", "55", "2.22", "2.26"]
        self.assertEqual(found["qsplit"], {**{k: "QSplitPrimeObstruction" for k in mazur},
                                           "3.15": "Geometric315Obstruction",
                                           "2.2.14": "QSplitTwoRankObstruction", "2.2.2.10": "QSplitTwoRankObstruction"})
        self.assertEqual(found["gsplit"], {
            "3.15": "Geometric315Obstruction",
            "22": "Geometric22Obstruction", "2.22": "Geometric22Obstruction",
            "23": "Geometric2329Obstruction", "29": "Geometric2329Obstruction",
            "26": "Geometric2639Obstruction", "2.26": "Geometric2639Obstruction", "39": "Geometric2639Obstruction",
            "17": "Geometric17Obstruction",
            "31": "Geometric31Obstruction", "33": "Geometric3334Obstruction", "34": "Geometric3334Obstruction",
            "13": "QSimple13Obstruction",
            "30": "QSimple30Obstruction", "60": "QSimple30Obstruction", "2.30": "QSimple30Obstruction",
            "35": "QSimple35Obstruction", "70": "QSimple35Obstruction",
            "63": "QSimple63Obstruction",
            "45": "QSimple45Obstruction",
            "54": "GeometricPrimary3",
            "8.8": "QSimple88Obstruction",
            "55": "Geometric11MixedObstruction",
            "2.2.14": "QSimple2214Obstruction",
            "2.28": "QSimple228Obstruction",
            "28": "QSimple28Obstruction", "2.14": "QSimple28Obstruction",
            "6.12": "QSimple612Obstruction", "3.24": "QSimple612Obstruction", "2.6.6": "QSimple612Obstruction",
            "2.48": "QSimple96Obstruction", "2.2.24": "QSimple96Obstruction", "2.2.2.12": "QSimple96Obstruction",
            "2.2.10": "QSimple2210Obstruction", "2.2.20": "QSimple2210Obstruction",
            "2.2.2.10": "QSimple2210Obstruction",
            "40": "QSimple40Obstruction", "2.20": "QSimple40Obstruction",
            "5.5": "QSimpleRankTwoObstruction", "5.10": "QSimpleRankTwoObstruction", "7.7": "QSimpleRankTwoObstruction"})
        impossible = sorted(k for k in keys if knowledge.infinite_record("split", k)["grade"] == "impossible")
        self.assertEqual(impossible, sorted(["13", "17", "22", "23", "26", "29", "31", "33", "34", "39", "55", "2.22", "2.26", "2.2.14",
                                             "2.2.2.10", "3.15"]))
        # [17] has its own proof; [34] keeps the earlier proof for orders 33 and 34
        self.assertEqual(knowledge.infinite_record("split", "17")["proof_url"], "proofs/geometric-17-obstruction.html")
        rec = knowledge.infinite_record("split", "13")
        self.assertIn("Mazur1977", rec["sources"])
        self.assertTrue(rec["note"].startswith(knowledge.exclusions_record("13")["qsplit"]["reason"]))

    def test_qsplit_candidates(self):
        self.assertEqual(set(qsplit.extensions((2,), (2,))), {(2, 2), (4,)})
        possible = {group_key(t) for t in qsplit.candidates()}
        self.assertEqual(len(possible), 149)
        excluded = {k for k in possible if "qsplit" in knowledge.exclusions_record(k)}
        seven = {"4.20", "2.80", "4.40", "2.96", "4.48", "8.24", "2.2.48"}
        self.assertEqual(excluded, seven | knowledge.QSPLIT_ORDER256_EXCLUSIONS)
        for key in seven:
            rec = knowledge.exclusions_record(key)
            self.assertEqual(set(rec), {"qsplit", "gsplit"})
            self.assertEqual(rec["qsplit"]["sources"][0], "GeometricSevenExclusions")
            self.assertTrue((ROOT / rec["qsplit"]["proof_url"]).is_file())
        self.assertEqual(len(possible - excluded), 136)
        self.check_candidates_csv("qsplit", "split_over_Q", [key_to_group(k) for k in possible - excluded])

    def test_gsplit_candidates(self):
        # Independently enumerate invariant factors up to the proved order bound.
        def types(bound=256, multiple=1, rank=4):
            yield ()
            if rank:
                for d in range(max(2, multiple), bound + 1, multiple):
                    for rest in types(bound // d, d, rank - 1):
                        yield (d,) + rest

        def allowed(t):
            # Apply the prime list, Weil pairing, 5-primary bound, order-75
            # theorem and order-19 rigidity alongside the recorded exclusions.
            order = math.prod(t)
            for p in (2, 3, 5, 7, 11, 19):
                while order % p == 0:
                    order //= p
            if order != 1 or any(sum(d % m == 0 for d in t) > 2 for m in (4, 3, 5, 7, 11, 19)):
                return False
            if math.prod(t) % 125 == 0 or (t and t[-1] % 75 == 0):
                return False
            if t and t[-1] % 19 == 0 and t != (19,):
                return False
            return "gsplit" not in knowledge.exclusions_record(group_key(t))

        possible = gsplit.candidates()
        self.assertEqual(possible, {t for t in types() if allowed(t)})
        self.assertEqual(len(possible), 82)
        self.assertEqual(max(map(math.prod, possible)), 256)
        self.assertEqual({t for t in possible if math.prod(t) == 256}, {(2, 4, 32), (2, 2, 2, 32)})
        self.check_candidates_csv("gsplit", "simple_over_Q_geometrically_split", possible)

    def check_candidates_csv(self, cls, column, possible):
        groups = {g["bracket"]: g for g in read_json(ROOT / "data/groups.json")["groups"]}
        with (ROOT / f"data/{cls}.csv").open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual([row["group"] for row in rows],
                         [group_bracket(t) for t in sorted(possible, key=group_sort_key)])
        for row in rows:
            g = groups.get(row["group"])
            self.assertEqual(row["census_key"], g["key"] if g else "")
            ids = [c["id"] for c in g["classes"][cls]] if g else []
            self.assertEqual(row[column], "realized" if ids else "open")
            self.assertEqual(row["example_" + column], ids[0] if ids else "")
        self.assertEqual({g["bracket"] for g in groups.values() if cls not in g["exclusions"]},
                         {row["group"] for row in rows if row["census_key"]})

    def test_order_98_and_cuboid_criteria(self):
        proof = "Geometric98Obstruction"
        for key in ("98", "147", "7.14", "2.98", "196", "7.7.7"):
            self.assertEqual(set(knowledge.exclusions_record(key)), {"qsplit", "gsplit"}, key)
            self.assertEqual(knowledge.infinite_record("split", key)["grade"], "impossible", key)
        for cls in ("qsplit", "gsplit"):
            self.assertEqual(knowledge.exclusions_record("98")[cls]["sources"][0], proof)
        self.assertNotIn(proof, knowledge.QSIMPLE_ONLY)
        self.assertNotIn("qsplit", knowledge.exclusions_record("7.7"))
        self.assertEqual(knowledge.exclusions_record("49"), {})
        self.assertEqual(set(knowledge.exclusions_record("42")), {"gsplit"})
        self.assertEqual(knowledge.exclusions_record("42")["gsplit"]["sources"][0], proof)
        groups = {g["key"]: g for g in read_json(ROOT / "data" / "groups.json")["groups"]}
        for key in ("2.2.4.4", "2.2.4.8"):
            self.assertNotIn("gsplit", knowledge.exclusions_record(key))
            self.assertTrue(groups[key]["known"]["qsplit"])
            self.assertEqual(groups[key]["infinite"]["split"]["grade"], "exact")
        base = KNOWLEDGE_DIR / "sources"
        for src, stem in ((proof, "order98"), ("QSimpleCuboid", "cuboid")):
            page = (ROOT / knowledge.SOURCES[src]["url"]).read_text()
            with zipfile.ZipFile(base / f"{stem}-verification.zip") as archive:
                self.assertIsNone(archive.testzip())
                for suffix in ("pdf", "tex"):
                    name = f"{stem}.{suffix}"
                    self.assertIn(name, page)
                    self.assertEqual(archive.read(f"{stem}/{name}"), (base / name).read_bytes())
                if stem == "order98":
                    self.assertIn(b"Rank upper bound 1", archive.read("order98/rank.log"))
                    self.assertIn(b"909 909", archive.read("order98/classes.log"))
                else:
                    self.assertIn(b"ALL CHECKS PASSED", archive.read("cuboid/cuboid-check.log"))

    def test_qsimple_exact_432(self):
        proof = "QSimple432Obstruction"
        self.assertIn(proof, knowledge.QSIMPLE_ONLY)
        rec = knowledge.exclusions_record("4.32")
        self.assertEqual(set(rec), {"gsplit"})
        self.assertEqual(rec["gsplit"]["sources"][0], proof)
        self.assertTrue(set(rec["gsplit"]["sources"]) <= set(knowledge.SOURCES))
        self.assertEqual(rec["gsplit"]["proof_url"], knowledge.SOURCES[proof]["url"])
        self.assertNotEqual(knowledge.infinite_record("split", "4.32")["grade"], "impossible")
        for key in ("2.4.32", "2.2.2.32", "2.2.32", "4.16", "2.32", "32"):
            self.assertNotIn("gsplit", knowledge.exclusions_record(key), key)
        page = (ROOT / rec["gsplit"]["proof_url"]).read_text()
        base = KNOWLEDGE_DIR / "sources"
        with zipfile.ZipFile(base / "split-432-verification.zip") as archive:
            self.assertIsNone(archive.testzip())
            for name in ("split-432.pdf", "split-432.tex", "check432.py", "check432.m",
                         "check432.log", "check432-python.log"):
                self.assertIn(name, page)
                self.assertEqual(archive.read(name), (base / name).read_bytes())
                if name.endswith(".log"):
                    self.assertTrue(archive.read(name).rstrip().endswith(b"ALL CHECKS PASSED"))

    def test_qsimple_eight_pair(self):
        proof = "QSimple88Obstruction"
        self.assertIn(proof, knowledge.QSIMPLE_ONLY)
        group = next(g for g in read_json(ROOT / "data" / "groups.json")["groups"] if g["key"] == "8.8")
        self.assertTrue(group["known"]["qsplit"])
        self.assertEqual(group["infinite"]["split"]["grade"], "exact")
        self.assertEqual(group["exclusions"], knowledge.exclusions_record("8.8"))
        for key in ("8.8", "8.16", "2.8.8", "2.2.8.8", "2.2.4.16", "2.2.4.32"):
            rec = knowledge.exclusions_record(key)
            self.assertEqual(set(rec), {"gsplit"}, key)
            self.assertEqual(rec["gsplit"]["sources"][0], proof)
            self.assertEqual(rec["gsplit"]["proof_url"], knowledge.SOURCES[proof]["url"])
        for key in ("4.8", "2.4.8", "2.4.16", "2.2.4.8", "2.2.2.16", "2.4.32", "2.2.2.32"):
            self.assertNotIn("gsplit", knowledge.exclusions_record(key), key)
        sources = KNOWLEDGE_DIR / "sources"
        for name in ("split-88.pdf", "split-88.tex", "split-88-verification.zip", "check88.m", "check88.py"):
            self.assertTrue((sources / name).is_file(), name)
        for log in ("check88.log", "check88-python.log"):
            self.assertTrue((sources / log).read_text().rstrip().endswith("ALL CHECKS PASSED"))

    def test_geometric_primary_three(self):
        """The class-specific exclusion for [54] and the two lists of Corollary 7."""
        proof = "GeometricPrimary3"
        groups = {g["key"]: g for g in read_json(ROOT / "data" / "groups.json")["groups"]}
        group = groups["54"]
        self.assertTrue(group["known"]["simple"])
        self.assertEqual(set(group["exclusions"]), {"gsplit"})
        self.assertEqual(group["exclusions"]["gsplit"]["proof_url"], knowledge.SOURCES[proof]["url"])
        self.assertEqual(group["infinite"]["split"]["grade"], "open")
        self.assertEqual(group["infinite"]["split"]["sources"], [proof])
        self.assertIn("25,000", group["infinite"]["split"]["note"])
        for key in ("54", "108", "2.54", "3.27", "9.9"):
            rec = knowledge.exclusions_record(key)
            self.assertEqual(set(rec), {"gsplit"}, key)
            self.assertEqual(rec["gsplit"]["sources"][0], proof)
            self.assertNotEqual(knowledge.infinite_record("split", key)["grade"], "impossible")
        for key in ("27", "81", "3.9", "2.2.18"):
            self.assertEqual(knowledge.exclusions_record(key), {}, key)
        for key in ("162", "243", "3.54", "9.18", "2.108", "3.3.9"):
            rec = knowledge.exclusions_record(key)
            self.assertEqual(set(rec), {"gsplit", "qsplit"}, key)
            self.assertEqual(knowledge.infinite_record("split", key)["grade"], "impossible")
        sources = KNOWLEDGE_DIR / "sources"
        for name in ("split-54.pdf", "split-54.tex", "split-54-verification.zip", "check54.cpp", "identities54.m"):
            self.assertTrue((sources / name).is_file(), name)
        self.assertTrue((sources / "identities54.log").read_text().rstrip().endswith("ALL CHECKS PASSED"))
        self.assertTrue((sources / "check54.log").read_text().rstrip().endswith("Survivors = 0"))

    def test_geometric_eleven_torsion(self):
        for key in ("55", "77", "1331"):
            with self.subTest(key=key):
                self.assertEqual(knowledge.exclusions_record(key)["gsplit"]["sources"][0],
                                 "Geometric11MixedObstruction")
                self.assertEqual(knowledge.infinite_record("split", key)["grade"], "impossible")
        for key in ("11", "121"):
            self.assertNotIn("gsplit", knowledge.exclusions_record(key), key)

    def test_qsimple_seven_two_primary_bound(self):
        """The principal-polarization bound changes only the Q-simple split class."""
        # [112] is also impossible over ℚ since 12 December 2026 (test_geometric_8l_splitting)
        for key in ("2.28", "56", "2.56"):
            with self.subTest(key=key):
                rec = knowledge.exclusions_record(key)
                self.assertEqual(set(rec), {"gsplit"})
                self.assertEqual(rec["gsplit"]["sources"][0], "QSimple228Obstruction")
                self.assertTrue((ROOT / rec["gsplit"]["proof_url"]).exists())
                self.assertIn("principal", rec["gsplit"]["reason"])
                self.assertIn("QSimple228Obstruction", knowledge.QSIMPLE_ONLY)
                self.assertNotEqual(knowledge.infinite_record("split", key)["grade"], "impossible")
        # [28] and [2,14] fall to the sharper bound of 14 November 2026 (test_qsimple_seven_two_primary_sharp)
        for key in ("7", "14", "21", "49"):
            self.assertNotIn("gsplit", knowledge.exclusions_record(key), key)
        # Keep the older proof for groups that already had an exclusion.
        self.assertEqual(knowledge.exclusions_record("2.2.14")["gsplit"]["sources"][0], "QSimple2214Obstruction")
        groups = read_json(ROOT / "data" / "groups.json")["groups"]
        group = next(g for g in groups if g["key"] == "2.28")
        self.assertTrue(group["known"]["simple"])
        self.assertFalse(group["known"]["qsplit"])
        self.assertFalse(group["known"]["gsplit"])
        self.assertEqual(group["infinite"]["split"]["grade"], "open")
        self.assertEqual(group["exclusions"], knowledge.exclusions_record("2.28"))
        log = (KNOWLEDGE_DIR / "sources" / "qsimple_228_checks.log").read_text()
        self.assertTrue(log.rstrip().endswith("VERIFIED_228_MODULAR_CERTIFICATE_DONE"))
        for bad in ("Runtime error", "Assertion failed", "User error", "Internal error"):
            self.assertNotIn(bad, log)
        for suffix in ("md", "tex", "pdf"):
            self.assertTrue((KNOWLEDGE_DIR / "sources" / f"qsimple_228_obstruction.{suffix}").exists())

    def test_qsimple_seven_two_primary_sharp(self):
        """Rational 7-torsion forces at most two rational 2-power torsion points on principally polarized, Q-simple,
        geometrically split abelian surfaces (2026-11-14)."""
        for key in ("28", "2.14", "84", "2.42"):
            with self.subTest(key=key):
                rec = knowledge.exclusions_record(key)
                self.assertEqual(set(rec), {"gsplit"})
                self.assertEqual(rec["gsplit"]["sources"][0], "QSimple28Obstruction")
                self.assertTrue((ROOT / rec["gsplit"]["proof_url"]).exists())
                self.assertIn("principal", rec["gsplit"]["reason"])
        self.assertIn("QSimple28Obstruction", knowledge.QSIMPLE_ONLY)
        # Corollary 2 of the order-98 proof gives the full candidate list.
        for key in ("7", "14", "21", "49"):
            self.assertNotIn("gsplit", knowledge.exclusions_record(key), key)
        # keep the older proofs for groups that already had an exclusion
        for key, proof in (("2.28", "QSimple228Obstruction"), ("56", "QSimple228Obstruction"),
                           ("2.2.14", "QSimple2214Obstruction"), ("63", "QSimple63Obstruction"),
                           ("70", "QSimple35Obstruction")):
            self.assertEqual(knowledge.exclusions_record(key)["gsplit"]["sources"][0], proof, key)
        groups = {g["key"]: g for g in read_json(ROOT / "data" / "groups.json")["groups"]}
        for key, grade in (("28", "open"), ("2.14", "exact")):
            self.assertTrue(groups[key]["known"]["qsplit"])
            self.assertFalse(groups[key]["known"]["gsplit"])
            self.assertEqual(groups[key]["infinite"]["split"]["grade"], grade)
            self.assertEqual(groups[key]["exclusions"], knowledge.exclusions_record(key))
        log = (KNOWLEDGE_DIR / "sources" / "qsimple_28_checks.log").read_text()
        self.assertTrue(log.rstrip().endswith("ALL_28_CHECKS_PASSED"))
        for bad in ("Runtime error", "Assertion failed", "User error", "Internal error"):
            self.assertNotIn(bad, log)
        for suffix in ("tex", "pdf"):
            self.assertTrue((KNOWLEDGE_DIR / "sources" / f"qsimple_28_obstruction.{suffix}").exists())

    def test_qsimple_three_rank_two_primary(self):
        """Rational (Z/3)^2 forces at most four rational 2-power torsion points on principally polarized, Q-simple,
        geometrically split abelian surfaces (2026-11-15)."""
        for key in ("6.12", "3.24", "2.6.6", "6.24", "12.12", "2.6.12"):
            with self.subTest(key=key):
                rec = knowledge.exclusions_record(key)
                self.assertEqual(set(rec), {"gsplit"})
                self.assertEqual(rec["gsplit"]["sources"][0], "QSimple612Obstruction")
                self.assertTrue((ROOT / rec["gsplit"]["proof_url"]).exists())
                self.assertIn("principal", rec["gsplit"]["reason"])
        self.assertIn("QSimple612Obstruction", knowledge.QSIMPLE_ONLY)
        # groups with (Z/3)^2 and 2-primary part of order at most 4 stay open or known in this class
        for key in ("3.3", "3.6", "6.6", "3.12", "3.9"):
            self.assertNotIn("gsplit", knowledge.exclusions_record(key), key)
        groups = {g["key"]: g for g in read_json(ROOT / "data" / "groups.json")["groups"]}
        for key in ("6.12", "3.24", "2.6.6"):
            self.assertTrue(groups[key]["known"]["qsplit"])
            self.assertFalse(groups[key]["known"]["gsplit"])
            self.assertEqual(groups[key]["infinite"]["split"]["grade"], "exact")
            self.assertEqual(groups[key]["exclusions"], knowledge.exclusions_record(key))
        log = (KNOWLEDGE_DIR / "sources" / "qsimple_612_checks.log").read_text()
        self.assertTrue(log.rstrip().endswith("ALL_612_CHECKS_PASSED"))
        for bad in ("Runtime error", "Assertion failed", "User error", "Internal error"):
            self.assertNotIn(bad, log)
        for suffix in ("tex", "pdf"):
            self.assertTrue((KNOWLEDGE_DIR / "sources" / f"qsimple_612_obstruction.{suffix}").exists())

    def test_qsimple_three_two_primary(self):
        """A rational point of order 3 forces at most 16 rational 2-power torsion points on Q-simple, geometrically
        split abelian surfaces, with no polarization hypothesis (2026-11-15)."""
        for key in ("2.48", "2.2.24", "2.2.2.12", "96", "4.24", "8.12", "2.2.2.24"):
            with self.subTest(key=key):
                rec = knowledge.exclusions_record(key)
                self.assertEqual(set(rec), {"gsplit"})
                self.assertEqual(rec["gsplit"]["sources"][0], "QSimple96Obstruction")
                self.assertTrue((ROOT / rec["gsplit"]["proof_url"]).exists())
                self.assertNotIn("principal", rec["gsplit"]["reason"])
        self.assertIn("QSimple96Obstruction", knowledge.QSIMPLE_ONLY)
        # groups with 3-torsion and 2-primary part of order at most 16 stay open or known in this class
        for key in ("3", "6", "12", "24", "48", "2.24", "4.12", "2.2.12", "2.2.2.6"):
            self.assertNotIn("gsplit", knowledge.exclusions_record(key), key)
        # groups without 3-torsion are not affected
        for key in ("32", "2.2.8", "2.4.4", "2.2.2.4", "2.2.2.8", "2.2.4.4"):
            self.assertNotIn("gsplit", knowledge.exclusions_record(key), key)
        # keep the older proof for groups that already had an exclusion
        self.assertEqual(knowledge.exclusions_record("6.48")["gsplit"]["sources"][0], "QSimple612Obstruction")
        groups = {g["key"]: g for g in read_json(ROOT / "data" / "groups.json")["groups"]}
        for key, cls, grade in (("2.48", "qsplit", "exact"), ("2.2.24", "qsplit", "exact"),
                                ("2.2.2.12", "simple", "open")):
            self.assertTrue(groups[key]["known"][cls])
            self.assertFalse(groups[key]["known"]["gsplit"])
            self.assertEqual(groups[key]["infinite"]["split"]["grade"], grade)
            self.assertEqual(groups[key]["exclusions"], knowledge.exclusions_record(key))
        self.assertFalse(groups["2.2.2.12"]["known"]["qsplit"])
        # the bound 16 is attained in the class
        self.assertTrue(groups["2.2.2.6"]["known"]["gsplit"])
        for name, marker in (("qsimple_96_checks.log", "ALL_CHECKS_PASSED"), ("qsimple_96_validation.log", "VAL_DONE"),
                             ("qsimple_96_lmfdb.log", "LMFDB_CHECK_OK")):
            log = (KNOWLEDGE_DIR / "sources" / name).read_text()
            self.assertTrue(log.rstrip().endswith(marker), name)
            for bad in ("Runtime error", "Assertion failed", "User error", "Internal error", "Traceback"):
                self.assertNotIn(bad, log, name)
        for name in ("qsimple_96_obstruction.tex", "qsimple_96_obstruction.pdf", "qsimple_96_checks.m",
                     "qsimple_96_validation.m", "qsimple_96_lmfdb.py"):
            self.assertTrue((KNOWLEDGE_DIR / "sources" / name).exists(), name)

    def test_qsplit_necessary_conditions(self):
        """Proved necessary conditions, shown as notes, for the five groups with neither an example nor an exclusion
        in the split-over-Q class (2026-11-15). They are not exclusions."""
        keys = ("25", "32", "2.28", "2.2.20", "2.2.2.12")
        self.assertEqual(knowledge.QSPLIT_CONDITION_KEYS, frozenset(keys))
        groups = {g["key"]: g for g in read_json(ROOT / "data" / "groups.json")["groups"]}
        for key in keys:
            with self.subTest(key=key):
                rec = knowledge.infinite_record("split", key)
                self.assertEqual(rec["grade"], "open")
                self.assertEqual(rec["sources"], ["QSplitConditions"])
                self.assertIn("genus-2 Jacobian", rec["note"])
                self.assertNotIn("qsplit", knowledge.exclusions_record(key))
                self.assertFalse(groups[key]["known"]["qsplit"])
                self.assertEqual(groups[key]["infinite"]["split"]["note"], rec["note"])
        self.assertTrue((ROOT / knowledge.SOURCES["QSplitConditions"]["url"]).exists())
        log = (KNOWLEDGE_DIR / "sources" / "qsplit_conditions_checks.log").read_text()
        self.assertTrue(log.rstrip().endswith("ALL_QSPLIT_CONDITIONS_CHECKS_PASSED"))
        for bad in ("Runtime error", "Assertion failed", "User error", "Internal error"):
            self.assertNotIn(bad, log)
        for suffix in ("tex", "pdf"):
            self.assertTrue((KNOWLEDGE_DIR / "sources" / f"qsplit_necessary_conditions.{suffix}").exists())

    def test_geometric_nineteen_unique(self):
        """The geometrically split side of [19] is one curve, 19.b = X_1(13) (2026-11-27): grade finite."""
        rec = knowledge.infinite_record("split", "19")
        self.assertEqual(rec["grade"], "finite")
        self.assertEqual((rec["count"], rec["curves"]), (1, ["19.b"]))
        self.assertEqual(rec["proof_url"], "proofs/geometric-19-unique.html")
        self.assertTrue((ROOT / rec["proof_url"]).exists())
        self.assertEqual(rec["sources"], ["Geometric19Unique", "QSplitPrimeObstruction"])
        for phrase in ("exactly one curve", "19.b", "X₁(13)", "proofs/geometric-19-unique.html",
                       "proofs/qsplit-prime-obstruction.html"):
            self.assertIn(phrase, rec["note"])
        self.assertNotIn("19", knowledge._SPLIT_OPEN_NOTES)
        self.assertEqual(knowledge.infinite_record("simple", "19")["grade"], "exact")
        self.assertEqual(knowledge.exclusions_record("19")["qsplit"]["sources"][0], "QSplitPrimeObstruction")
        self.assertNotIn("gsplit", knowledge.exclusions_record("19"))
        group = next(g for g in read_json(ROOT / "data" / "groups.json")["groups"] if g["key"] == "19")
        self.assertEqual(group["infinite"]["split"], rec)
        self.assertFalse(group["known"]["qsplit"])
        self.assertEqual([c["id"] for c in group["classes"]["gsplit"]], ["19.b"])
        self.assertEqual([c["id"] for c in group["classes"]["undecided"]], [])
        self.assertTrue((ROOT / knowledge.SOURCES["Geometric19Unique"]["url"]).exists())
        log = (KNOWLEDGE_DIR / "sources" / "qsimple_19_unique_checks.log").read_text()
        self.assertTrue(log.rstrip().endswith("ALL_CHECKS_PASSED"))
        for bad in ("Runtime error", "Assertion failed", "User error", "Internal error", "error"):
            self.assertNotIn(bad, log)
        for name in ("qsimple_19_unique.tex", "qsimple_19_unique.pdf", "qsimple_19_unique_checks.m"):
            self.assertTrue((KNOWLEDGE_DIR / "sources" / name).exists(), name)

    def test_finite_grade(self):
        """A finite class lists all its curves: they are exactly the census curves with the group on that side,
        the class has no recorded or inherited family, and no impossibility proof; the labels know the grade."""
        data = read_json(ROOT / "data" / "groups.json")
        self.assertEqual(data["conventions"]["infinite"]["labels"]["finite"], "= n")
        self.assertIn("finite", data["conventions"]["infinite"]["grades"])
        seen = []
        for group in data["groups"]:
            for side in ("simple", "split"):
                rec = group["infinite"][side]
                table = knowledge._SIMPLE_FINITE if side == "simple" else knowledge._SPLIT_FINITE
                self.assertEqual(rec["grade"] == "finite", group["key"] in table, (side, group["key"]))
                if rec["grade"] != "finite":
                    self.assertNotIn("count", rec)
                    continue
                seen.append((side, group["key"]))
                self.assertEqual(rec, knowledge.infinite_record(side, group["key"]))
                self.assertEqual(rec["count"], len(rec["curves"]))
                self.assertGreater(rec["count"], 0)
                self.assertIsNone(rec["inherited_from"])
                self.assertTrue((ROOT / rec["proof_url"]).exists())
                for s in rec["sources"]:
                    self.assertIn(s, knowledge.SOURCES)
                classes = group["classes"]
                if side == "simple":
                    ids = [c["id"] for c in classes["simple"]]
                else:
                    ids = [c["id"] for cls in ("qsplit", "gsplit") for c in classes[cls]]
                    ids += [c["id"] for c in classes["undecided"] if c["class"] == "split_undecided_over_Q"]
                self.assertEqual(sorted(ids), sorted(rec["curves"]))
                self.assertIsNone(knowledge._direct_record(side, group["key"]))
        self.assertEqual(seen, [("split", "19")])
        self.assertEqual(data["n_infinite"]["split"]["finite"], 1)
        self.assertEqual(data["n_infinite"]["simple"]["finite"], 0)
        # a finite key with a recorded family must be refused
        knowledge._SPLIT_FINITE["2.2"] = (["x"], "", [], "proofs/geometric-19-unique.html")
        try:
            with self.assertRaises(ValueError):
                knowledge.infinite_record("split", "2.2")
        finally:
            del knowledge._SPLIT_FINITE["2.2"]

    def test_qsimple_five_two_rank(self):
        """Rational 5-torsion forces 2-rank at most 2 on Q-simple, geometrically split Jacobians (2026-11-11)."""
        for key in ("2.2.10", "2.2.20", "2.2.2.10", "2.2.40", "2.10.10"):
            with self.subTest(key=key):
                rec = knowledge.exclusions_record(key)
                self.assertEqual(rec["gsplit"]["sources"][0], "QSimple2210Obstruction")
                self.assertTrue((ROOT / rec["gsplit"]["proof_url"]).exists())
                self.assertIn("principal", rec["gsplit"]["reason"])
        self.assertIn("QSimple2210Obstruction", knowledge.QSIMPLE_ONLY)

    def test_qsimple_five_two_primary(self):
        """Rational 5-torsion forces at most four rational 2-power torsion points on Q-simple, geometrically split
        abelian surfaces, with no polarization hypothesis (2026-11-14)."""
        for key in ("40", "2.20", "80", "2.40", "4.20"):
            with self.subTest(key=key):
                rec = knowledge.exclusions_record(key)
                self.assertEqual(set(rec), {"gsplit", "qsplit"} if key == "4.20" else {"gsplit"})
                self.assertEqual(rec["gsplit"]["sources"][0], "QSimple40Obstruction")
                self.assertTrue((ROOT / rec["gsplit"]["proof_url"]).exists())
                self.assertNotIn("principal", rec["gsplit"]["reason"])
        self.assertIn("QSimple40Obstruction", knowledge.QSIMPLE_ONLY)
        # groups with 5-torsion and 2-primary part of order at most 4 stay open or known in this class
        for key in ("5", "10", "15", "20", "25", "2.10"):
            self.assertNotIn("gsplit", knowledge.exclusions_record(key), key)
        # keep the older proof for groups that already had an exclusion
        self.assertEqual(knowledge.exclusions_record("2.2.10")["gsplit"]["sources"][0], "QSimple2210Obstruction")
        groups = {g["key"]: g for g in read_json(ROOT / "data" / "groups.json")["groups"]}
        for key, grade in (("40", "exact"), ("2.20", "open")):
            self.assertTrue(groups[key]["known"]["qsplit"])
            self.assertEqual(groups[key]["infinite"]["split"]["grade"], grade)
            self.assertEqual(groups[key]["exclusions"], knowledge.exclusions_record(key))
        log = (KNOWLEDGE_DIR / "sources" / "qsimple_40_checks.log").read_text()
        self.assertTrue(log.rstrip().endswith("ALL_T5SQ_CHECKS_PASSED"))
        for bad in ("Runtime error", "Assertion failed", "User error", "Internal error"):
            self.assertNotIn(bad, log)
        for suffix in ("tex", "pdf"):
            self.assertTrue((KNOWLEDGE_DIR / "sources" / f"qsimple_40_obstruction.{suffix}").exists())
    def test_qsimple_45(self):
        """No rational point of order 45 on a principally polarized, Q-simple, geometrically split abelian surface
        (2026-11-14)."""
        for key in ("45", "3.45"):
            with self.subTest(key=key):
                rec = knowledge.exclusions_record(key)
                self.assertEqual(set(rec), {"gsplit", "qsplit"} if key == "3.45" else {"gsplit"})
                self.assertEqual(rec["gsplit"]["sources"][0], "QSimple45Obstruction")
                self.assertTrue((ROOT / rec["gsplit"]["proof_url"]).exists())
                self.assertIn("principal", rec["gsplit"]["reason"])
        self.assertIn("QSimple45Obstruction", knowledge.QSIMPLE_ONLY)
        for key in ("9", "15", "3.9"):
            self.assertNotIn("gsplit", knowledge.exclusions_record(key), key)
        for key in ("3.15", "3.21"):
            for cls in ("qsplit", "gsplit"):
                self.assertEqual(knowledge.exclusions_record(key)[cls]["sources"][0], "Geometric315Obstruction")
        self.assertEqual(knowledge.exclusions_record("6.30")["qsplit"]["sources"][0], "Geometric315Obstruction")
        self.assertEqual(knowledge.exclusions_record("6.30")["gsplit"]["sources"][0], "QSimple30Obstruction")
        # keep the older proof for groups that already had an exclusion
        self.assertEqual(knowledge.exclusions_record("90")["gsplit"]["sources"][0], "QSimple30Obstruction")
        group = next(g for g in read_json(ROOT / "data" / "groups.json")["groups"] if g["key"] == "45")
        self.assertTrue(group["known"]["qsplit"])
        self.assertEqual(group["infinite"]["split"]["grade"], "exact")
        self.assertEqual(group["exclusions"], knowledge.exclusions_record("45"))
        log = (KNOWLEDGE_DIR / "sources" / "qsimple_45_checks.log").read_text()
        self.assertTrue(log.rstrip().endswith("ALL_CHECKS_PASSED"))
        for bad in ("Runtime error", "Assertion failed", "User error", "Internal error"):
            self.assertNotIn(bad, log)
        for suffix in ("tex", "pdf"):
            self.assertTrue((KNOWLEDGE_DIR / "sources" / f"qsimple_45_obstruction.{suffix}").exists())
        # 2-rank at most 2, or no 5-torsion: no exclusion from this proof
        for key in ("5", "10", "20", "40", "2.10", "2.20", "2.2.2", "2.2.8"):
            with self.subTest(key=key):
                rec = knowledge.exclusions_record(key)
                self.assertNotEqual(rec.get("gsplit", {}).get("sources", [None])[0], "QSimple2210Obstruction")
        # groups that already had a gsplit exclusion keep their proof
        self.assertEqual(knowledge.exclusions_record("2.2.30")["gsplit"]["sources"][0], "QSimple30Obstruction")
        # combined split grades: [2,2,2,10] is impossible (qsplit by the 2-rank obstruction); the others keep theirs
        rec = knowledge.infinite_record("split", "2.2.2.10")
        self.assertEqual(rec["grade"], "impossible")
        self.assertEqual(rec["proof_url"], "proofs/qsimple-2210-obstruction.html")
        self.assertTrue(rec["note"].startswith(knowledge.exclusions_record("2.2.2.10")["qsplit"]["reason"]))
        self.assertEqual(knowledge.infinite_record("split", "2.2.10")["grade"], "exact")
        self.assertEqual(knowledge.infinite_record("split", "2.2.20")["grade"], "open")
        groups = {g["key"]: g for g in read_json(ROOT / "data" / "groups.json")["groups"]}
        for key in ("2.2.10", "2.2.20", "2.2.2.10"):
            self.assertFalse(groups[key]["known"]["gsplit"], key)
            self.assertEqual(groups[key]["exclusions"], knowledge.exclusions_record(key))
        self.assertTrue(groups["2.2.10"]["known"]["qsplit"])
        self.assertEqual(groups["2.2.2.10"]["infinite"]["split"]["grade"], "impossible")
        log = (KNOWLEDGE_DIR / "sources" / "qsimple_2210_checks.log").read_text()
        self.assertTrue(log.rstrip().endswith("ALL_CHECKS_PASSED"))
        for bad in ("Runtime error", "Assertion failed", "User error", "Internal error"):
            self.assertNotIn(bad, log)
        vlog = (KNOWLEDGE_DIR / "sources" / "qsimple_2210_validation.log").read_text()
        self.assertTrue(vlog.rstrip().endswith("VAL_DONE"))
        for name in ("qsimple_2210_obstruction.tex", "qsimple_2210_obstruction.pdf", "qsimple_2210_checks.m",
                     "qsimple_2210_validation.m"):
            self.assertTrue((KNOWLEDGE_DIR / "sources" / name).exists(), name)

    def test_qsimple_five_two_rank_future_entries_rejected(self):
        """The build rejects future Q-simple split examples with 5-torsion and 2-rank at least three."""
        import build
        import copy
        import json
        import tempfile
        from unittest.mock import patch
        template = next(read_json(p) for p in sorted(CURVES_DIR.glob("*.json"))
                        if read_json(p)["class"] == "gsplit")
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "future.json"
            for key in ("2.2.10", "2.2.20", "2.2.40"):
                c = copy.deepcopy(template)
                c.update(id=f"{key}.future", group_key=key, group=[int(n) for n in key.split(".")])
                c["torsion"]["invariants"] = c["group"]
                path.write_text(json.dumps(c))
                with self.subTest(key=key), patch.object(build, "CURVES_DIR", Path(d)):
                    with self.assertRaisesRegex(ValueError, "recorded gsplit example contradicts"):
                        build.build()

    def test_finite_class_future_entry_rejected(self):
        """The build rejects a geometrically split curve with torsion [19] other than the listed one."""
        import build
        import copy
        import json
        import tempfile
        from unittest.mock import patch
        template = next(read_json(p) for p in sorted(CURVES_DIR.glob("*.json"))
                        if read_json(p)["class"] == "gsplit")
        with tempfile.TemporaryDirectory() as d:
            c = copy.deepcopy(template)
            c.update(id="19.future", group_key="19", group=[19])
            c["torsion"]["invariants"] = c["group"]
            (Path(d) / "future.json").write_text(json.dumps(c))
            with patch.object(build, "CURVES_DIR", Path(d)):
                with self.assertRaisesRegex(ValueError, "contradict the complete list .* of its finiteness proof"):
                    build.build()

    def test_qsimple_seven_two_primary_future_entries_rejected(self):
        """The build rejects future contradictory Q-simple split examples."""
        import build
        import copy
        import json
        import tempfile
        from unittest.mock import patch
        template = next(read_json(p) for p in sorted(CURVES_DIR.glob("*.json"))
                        if read_json(p)["class"] == "gsplit")
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "future.json"
            for key in ("2.28", "56", "112", "2.56"):
                c = copy.deepcopy(template)
                c.update(id=f"{key}.future", group_key=key, group=[int(n) for n in key.split(".")])
                c["torsion"]["invariants"] = c["group"]
                path.write_text(json.dumps(c))
                with self.subTest(key=key), patch.object(build, "CURVES_DIR", Path(d)):
                    with self.assertRaisesRegex(ValueError, "recorded gsplit example contradicts"):
                        build.build()

    def test_order256_exclusions_beyond_census(self):
        """The order-256 exact-group exclusions apply without census rows; since 12 December 2026 five of
        them also hold in the Q-simple geometrically split class, while [2,4,32] stays qsplit only."""
        excluded = {"4.64", "8.32", "16.16", "2.2.64", "2.4.32", "2.8.16"}
        self.assertEqual(knowledge.QSPLIT_ORDER256_EXCLUSIONS, excluded)
        for key in excluded:
            with self.subTest(key=key):
                rec = knowledge.exclusions_record(key)
                self.assertEqual(set(rec), {"qsplit"} if key == "2.4.32" else {"qsplit", "gsplit"})
                self.assertEqual(rec["qsplit"]["sources"][0], "QSplitOrder256Obstruction")
                self.assertTrue((ROOT / rec["qsplit"]["proof_url"]).exists())
                self.assertTrue(set(rec["qsplit"]["sources"]) <= set(knowledge.SOURCES))
                grade = knowledge.infinite_record("split", key)["grade"]
                self.assertEqual(grade == "impossible", key != "2.4.32")
        # The theorem does not settle these rank-four groups, or proper subgroups.
        for key in ("2.2.2.32", "2.2.4.16", "2.2.8.8", "4.32", "8.16", "2.4.16"):
            self.assertNotIn("qsplit", knowledge.exclusions_record(key), key)
        log = (KNOWLEDGE_DIR / "sources" / "qsplit_order256_matrix_checks.log").read_text()
        self.assertTrue(log.rstrip().endswith("ORDER256_TRACE_CERTIFICATE_DONE"))
        for suffix in ("md", "tex", "pdf"):
            self.assertTrue((KNOWLEDGE_DIR / "sources" / f"qsplit_order256_obstruction.{suffix}").exists())

    def test_geometric_128_192_256_exclusions(self):
        """The two proofs of 12 December 2026: [16,16], [8,32], [2,8,16] (Q-simple half new), [2,2,64], [4,64]
        (Q-simple half new), [128] (both halves new), [2,2,4,12] (qsplit half new), and every group with a
        point of order 64 other than [64] and [2,64]."""
        expect = {"16.16": ("QSplitOrder256Obstruction", "Geometric256Obstruction"),
                  "8.32": ("QSplitOrder256Obstruction", "Geometric256Obstruction"),
                  "2.8.16": ("QSplitOrder256Obstruction", "Geometric256Obstruction"),
                  "2.2.64": ("QSplitOrder256Obstruction", "GeometricExponent64Obstruction"),
                  "4.64": ("QSplitOrder256Obstruction", "GeometricExponent64Obstruction"),
                  "128": ("GeometricExponent64Obstruction", "GeometricExponent64Obstruction"),
                  "2.128": ("GeometricExponent64Obstruction", "GeometricExponent64Obstruction"),
                  "2.2.4.12": ("Geometric256Obstruction", "QSimple96Obstruction")}
        for key, (q, g) in expect.items():
            with self.subTest(key=key):
                rec = knowledge.exclusions_record(key)
                self.assertEqual((rec["qsplit"]["sources"][0], rec["gsplit"]["sources"][0]), (q, g))
                for c in ("qsplit", "gsplit"):
                    self.assertTrue((ROOT / rec[c]["proof_url"]).exists())
                    self.assertTrue(set(rec[c]["sources"]) <= set(knowledge.SOURCES))
                self.assertEqual(knowledge.infinite_record("split", key)["grade"], "impossible")
        self.assertNotIn("Geometric256Obstruction", knowledge.QSIMPLE_ONLY)
        self.assertNotIn("GeometricExponent64Obstruction", knowledge.QSIMPLE_ONLY)
        # [2,2,4,16] and [2,2,8,8] are covered by the [8,8] theorem.
        # Exact [4,32] now has a separate exclusion in the Q-simple class.
        for key in ("64", "2.64", "2.2.2.32"):
            self.assertEqual(knowledge.exclusions_record(key), {}, key)
        self.assertNotIn("gsplit", knowledge.exclusions_record("2.4.32"))
        sources = KNOWLEDGE_DIR / "sources"
        for name in ("geometric_order256_obstruction", "geometric_exponent64_obstruction"):
            for suffix in ("tex", "pdf"):
                self.assertTrue((sources / f"{name}.{suffix}").exists())
        self.assertTrue((sources / "geometric_exponent64_checks.log").read_text().rstrip().endswith("All checks passed."))
        log = (sources / "geometric_exponent64_twist_checks.log").read_text()
        self.assertTrue(log.rstrip().endswith("TWIST_CHECKS_DONE"))
        for bad in ("Runtime error", "Assertion failed", "User error", "Internal error"):
            self.assertNotIn(bad, log)

    def test_geometric_8l_splitting(self):
        """The proof of 12 December 2026 on 8ℓ-torsion: on a geometrically split surface, 56 | #torsion forces
        splitting over Q and torsion [56], [2,28] or [2,56]. New are the split-over-Q exclusions (no census rows);
        in the Q-simple class it is a second proof, recorded as an extra source."""
        new = ("112", "4.28", "2.84", "168", "7.56", "14.28", "2.112", "4.56", "8.56")
        for key in new:
            with self.subTest(key=key):
                rec = knowledge.exclusions_record(key)
                self.assertEqual(rec["qsplit"]["sources"][0], "GeometricLargePrimeSplitting")
                self.assertTrue((ROOT / rec["qsplit"]["proof_url"]).exists())
                self.assertIn("gsplit", rec)
                self.assertEqual(knowledge.infinite_record("split", key)["grade"], "impossible")
        for key in sorted(knowledge.QSPLIT_56_ALLOWED):
            self.assertNotIn("qsplit", knowledge.exclusions_record(key), key)
            self.assertNotEqual(knowledge.infinite_record("split", key)["grade"], "impossible")
        # earlier records keep their primary proofs; the new proof is an extra source for the Q-simple class
        rec = knowledge.exclusions_record("2.2.14")
        self.assertEqual((rec["qsplit"]["sources"][0], rec["gsplit"]["sources"][0]),
                         ("QSplitTwoRankObstruction", "QSimple2214Obstruction"))
        self.assertIn("GeometricLargePrimeSplitting", rec["gsplit"]["sources"])
        self.assertIn("GeometricLargePrimeSplitting", knowledge.exclusions_record("2.28")["gsplit"]["sources"])
        self.assertEqual(knowledge.exclusions_record("896")["qsplit"]["sources"][0], "GeometricExponent64Obstruction")
        self.assertEqual(knowledge.exclusions_record("4.4.28")["qsplit"]["sources"][0], "QSplitTwoRankObstruction")
        self.assertEqual(knowledge.exclusions_record("88")["qsplit"]["sources"][0], "QSplitPrimeObstruction")
        # groups with 7-torsion and 2-primary order at most four are untouched over Q
        for key in ("7", "14", "21", "28", "2.14", "84", "2.42"):
            self.assertNotIn("qsplit", knowledge.exclusions_record(key), key)
        self.assertNotIn("GeometricLargePrimeSplitting", knowledge.QSIMPLE_ONLY)
        for suffix in ("tex", "pdf"):
            self.assertTrue((KNOWLEDGE_DIR / "sources" / f"geometric_8l_splitting.{suffix}").exists())

    def test_geometric_128_256_future_gsplit_entries_rejected(self):
        """The build catches a future Q-simple geometrically split entry with one of the new groups."""
        import build
        import copy
        import json
        import tempfile
        from unittest.mock import patch
        template = next(read_json(p) for p in sorted(CURVES_DIR.glob("*.json"))
                        if read_json(p)["class"] == "gsplit")
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "future.json"
            for key in ("16.16", "8.32", "2.8.16", "2.2.64", "4.64", "128"):
                c = copy.deepcopy(template)
                c.update(id=f"{key}.future", group_key=key, group=[int(n) for n in key.split(".")])
                c["torsion"]["invariants"] = c["group"]
                path.write_text(json.dumps(c))
                with self.subTest(key=key), patch.object(build, "CURVES_DIR", Path(d)):
                    with self.assertRaisesRegex(ValueError, "recorded gsplit example contradicts"):
                        build.build()

    def test_order256_future_qsplit_entries_rejected(self):
        """The build catches each future contradiction even when its group is currently absent."""
        import build
        import copy
        import json
        import tempfile
        from unittest.mock import patch
        template = next(read_json(p) for p in sorted(CURVES_DIR.glob("*.json"))
                        if read_json(p)["class"] == "qsplit")
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "future.json"
            for key in ("4.64", "8.32", "16.16", "2.2.64", "2.4.32", "2.8.16"):
                c = copy.deepcopy(template)
                c.update(id=f"{key}.future", group_key=key, group=[int(n) for n in key.split(".")])
                c["torsion"]["invariants"] = c["group"]
                path.write_text(json.dumps(c))
                with self.subTest(key=key), patch.object(build, "CURVES_DIR", Path(d)):
                    with self.assertRaisesRegex(ValueError, "recorded qsplit example contradicts"):
                        build.build()

    def test_certificate_logs_complete(self):
        # every certificate log ends in its CERTIFIED marker and records no Magma error (a failed assert stops
        # `magma -b script.m` before the marker, but the exit status is 0, so the log is what must be checked)
        logs = sorted((KNOWLEDGE_DIR / "sources").glob("*certificate*.log"))
        self.assertGreater(len(logs), 100)
        for p in logs:
            text = p.read_text(errors="replace")
            self.assertIn("CERTIFIED", text, p.name)
            for bad in ("Runtime error", "Assertion failed", "User error", "Internal error"):
                self.assertNotIn(bad, text, p.name)

    def test_subgroups(self):
        self.assertTrue(knowledge.is_subgroup([16], [32]) and knowledge.is_subgroup([2, 2, 6], [2, 2, 2, 6]) and knowledge.is_subgroup([], [2]))
        self.assertFalse(knowledge.is_subgroup([3, 3, 3], [3, 3]) or knowledge.is_subgroup([4], [2, 2]) or knowledge.is_subgroup([2, 2, 2, 2, 2], [2, 2, 2, 2]))

    def test_cite_parsing(self):
        self.assertEqual(knowledge.parse_source_column(r"\cite{BookerSutherland}, new"), (["BookerSutherland", "BNSS2026"], False))
        self.assertEqual(knowledge.parse_source_column(r"\cite{costa}$^{\text{RM}}$"), (["costa"], True))


class AcceptanceTests(unittest.TestCase):
    def curve(self, key, cls, cond):
        return {"group_key": key, "class": cls, "curve": {"conductor": cond}, "id": f"{key}.{cls[:1]}"}

    def test_rule(self):
        C = [self.curve("2.4", "simple", "997"), self.curve("2.4", "qsplit", "225"), self.curve("5", "simple", "")]
        acc = lambda cls, cert, inv, cond, hist=False: verify.acceptance(cls, cert, inv, cond, C, hist)[0]
        self.assertTrue(acc("simple", True, [2, 6], "5000"))          # new group
        self.assertTrue(acc("gsplit", True, [2, 4], "5000"))          # new for this class
        self.assertTrue(acc("simple", True, [2, 4], "996"))           # smaller conductor
        self.assertFalse(acc("simple", True, [2, 4], "997"))          # not smaller
        self.assertFalse(acc("simple", True, [2, 4], ""))             # conductor unknown, cannot compare
        self.assertTrue(acc("simple", True, [2, 4], "", True))        # historical flag
        self.assertTrue(acc("simple", True, [5], "12345"))            # known curve has no conductor
        self.assertFalse(acc("undecided", False, [2, 4], "10"))       # uncertified class, group known
        self.assertTrue(acc("undecided", False, [7], "10"))           # uncertified class, group new
        self.assertFalse(acc("split_undecided_over_Q", False, [2, 4], "10"))
        self.assertTrue(acc("split_undecided_over_Q", False, [5], "10"))

    def test_generators_validation(self):
        v = verify.validate({"f": "x^5+1", "generators": [["x", "0", 1], ["x^2 - 4*x + 1", "x", 2]]})
        self.assertEqual(v["generators"], [["x", "0", 1], ["x^2-4*x+1", "x", 2]])
        for bad in ([["x", "0", 3]], [["x", "0"]], [["x; quit", "0", 1]], [["x", "0", 1]] * 5):
            with self.assertRaises(verify.Reject):
                verify.validate({"f": "x^5+1", "generators": bad})


class CreditTests(unittest.TestCase):
    def test_seed_credit_matches_import(self):
        """The seed certificates carry the sources and the curve credit that import_paper.py assigns
        (the Source(s) column dates the group; discovery.by credits the curve: errata of 2026-10-14)."""
        import import_paper
        keys = {}
        for table, fn in (("t1", "table1.txt"), ("t2", "table2.txt")):
            for i, (_, parts) in enumerate(import_paper.rows(fn), 1):
                keys[f"paper-{table}-{i:03d}"] = knowledge.parse_source_column(parts[4].strip())[0]
        for name in list(import_paper.CURVE_CREDIT) + list(import_paper.SOURCES_OVERRIDE):
            self.assertIn(name, keys)
        for k in [k for v in list(import_paper.CURVE_CREDIT.values()) + list(import_paper.SOURCES_OVERRIDE.values()) for k in v]:
            self.assertIn(k, knowledge.SOURCES)
        n = 0
        for p in sorted(CURVES_DIR.glob("*.json")):
            c = read_json(p)
            src = c.get("source") or {}
            if src.get("kind") != "import":
                continue
            n += 1
            sources, who = import_paper.credit(src["name"], keys[src["name"]])
            self.assertEqual((c["sources"], c["discovery"]["by"]), (sources, who), c["id"])
        self.assertEqual(n, 150)
        # 27.b is Howe's curve, not Leprévost's C27 (which is the Q-split 27.c)
        self.assertEqual(read_json(CURVES_DIR / "27.b.json")["sources"], ["Howe2015"])
        self.assertNotIn("Leprévost", read_json(CURVES_DIR / "24.b.json")["discovery"]["by"])

    def test_credit_differs_flags_corrected_rows(self):
        """The pages show the curve's own credit next to the group's sources exactly for the seed rows
        whose curve credit was corrected (CURVE_CREDIT); everywhere else the sources credit the curve."""
        import build
        import import_paper
        flagged, corrected = set(), set()
        for p in sorted(CURVES_DIR.glob("*.json")):
            c = read_json(p)
            if build.credit_differs(c):
                flagged.add(c["id"])
            if (c.get("source") or {}).get("name") in import_paper.CURVE_CREDIT:
                corrected.add(c["id"])
        self.assertEqual(flagged, corrected)
        self.assertEqual(len(flagged), 55)   # 19 corrected on 2026-10-14; 33 + 4 (Leprévost's notes) - 1 (3.9.a) on 2026-10-20
        self.assertIn("35.a", flagged)
        self.assertNotIn("27.b", flagged)   # its sources were replaced as well (SOURCES_OVERRIDE)
        self.assertNotIn("2.28.a", flagged)   # likewise: Platonov–Petrunin 2015's f28,2 (2026-10-20)
        self.assertNotIn("3.9.a", flagged)    # likewise: the first geometrically simple [3,9] in the census

    def test_seed_database_credits_match_production_check(self):
        """A seed curve credited to the production LMFDB database is isomorphic over Q to a production curve,
        and one credited to the extended database is not (seed_production_check.log, 2026-10-20)."""
        import re
        hits = {}
        for line in (KNOWLEDGE_DIR / "sources" / "seed_production_check.log").read_text().splitlines():
            m = re.match(r"ISO (\S+) (\S+) cands=\d+ \[(.*)\]$", line)
            if m:
                hits[m.group(1)] = [h.strip().strip('"') for h in m.group(3).split(",") if h.strip()]
        self.assertEqual(len(hits), 150)
        bssvy, bs = knowledge.credit_text(["BSSVY"]), knowledge.credit_text(["BookerSutherland"])
        n = 0
        for p in sorted(CURVES_DIR.glob("*.json")):
            c = read_json(p)
            if (c.get("source") or {}).get("kind") != "import":
                continue
            if c["discovery"]["by"] == bssvy:
                self.assertTrue(hits[c["id"]], c["id"]); n += 1
            if c["discovery"]["by"] == bs:
                self.assertEqual(hits[c["id"]], [], c["id"]); n += 1
        self.assertEqual(n, 107)   # 38 production, 69 extended
        self.assertTrue((KNOWLEDGE_DIR / "sources" / "seed_credit_check.log").read_text().rstrip().endswith("SEED_CREDIT_CHECK_DONE"))
        c = read_json(CURVES_DIR / "3.9.c.json")   # Leprévost 1995's C_3 (p. 303)
        self.assertEqual((c["sources"], c["discovery"]["by"], c["discovery"]["year"]), (["Leprevost1995"], "Leprévost 1995", 1995))

    def test_leprevost_3_9_family_is_geometrically_split(self):
        """Every member of Leprévost 1995's [3,9] family covers an elliptic curve (leprevost_3_9_split.log), so the
        geometrically simple [3,9] is dated by the database curve 3.9.a, not by Leprévost 1995 (2026-10-20)."""
        log = (KNOWLEDGE_DIR / "sources" / "leprevost_3_9_split.log").read_text()
        self.assertTrue(log.rstrip().endswith("is geometrically split"))
        self.assertIn("LEPREVOST_3_9_SPLIT_DONE", log)
        self.assertEqual(read_json(CURVES_DIR / "3.9.a.json")["sources"], ["BookerSutherland"])
        g = {e["key"]: e for e in read_json(ROOT / "data" / "groups.json")["groups"]}["3.9"]
        self.assertEqual(g["first_source"]["simple"], "BookerSutherland")
        self.assertEqual(g["first_source"]["gsplit"], "Leprevost1995")
        self.assertTrue((KNOWLEDGE_DIR / "sources" / "leprevost_notes_check.log").read_text().rstrip().endswith("LEPREVOST_NOTES_CHECK_DONE"))
        for i in ("15.a", "19.a", "22.a", "24.a", "26.a"):   # not curves of Leprévost's C. R. notes (leprevost_notes_check.log)
            self.assertNotIn("Leprévost", read_json(CURVES_DIR / f"{i}.json")["discovery"]["by"], i)


class CertificateTests(unittest.TestCase):
    def test_certificates_consistent(self):
        """Every certificate in data/curves/ is internally consistent."""
        for p in sorted(CURVES_DIR.glob("*.json")):
            c = read_json(p)
            self.assertEqual(c["id"], p.stem)
            self.assertEqual(c["group_key"], group_key(c["group"]))
            self.assertEqual(c["torsion"]["invariants"], c["group"])
            self.assertEqual(c["class_certified"], c["class"] in CLASSES)
            self.assertEqual(c["status"], "certified" if c["class_certified"] else "verified")
            if c["class"] == "simple":
                self.assertTrue(c["simplicity"]["geometrically_simple"] and not c["split"]["geometrically_split"])
            if c["class"] == "qsplit":
                self.assertTrue(c["split"]["split_over_Q"] and not c["q_simple"]["certified"])
                if c["split"].get("isogenous_product"):
                    self.assertEqual(c["curve"]["conductor"], c["split"]["isogenous_product"]["conductor"])
                    self.assertEqual(c["curve"]["conductor_source"], "isogenous product of elliptic curves")
            if c["class"] == "gsplit":
                self.assertTrue(c["split"]["geometrically_split"] and c["q_simple"]["certified"] and not c["split"]["split_over_Q"])
            self.assertTrue((ROOT / c["verification"]["log"]).exists(), c["verification"]["log"])
            self.assertIn("VERIFY_DONE", (ROOT / c["verification"]["log"]).read_text())

    def test_no_curve_left_undecided(self):
        """Every census curve has a certified class; the last undecided one, 2.2.2.2.b, was certified simple over Q
        by the elliptic product test on 2026-11-14."""
        for p in sorted(CURVES_DIR.glob("*.json")):
            c = read_json(p)
            self.assertIn(c["class"], CLASSES, c["id"])
        groups = read_json(ROOT / "data" / "groups.json")
        self.assertEqual(groups["n_verified"], 0)
        self.assertEqual([g["key"] for g in groups["groups"] if g["classes"]["undecided"]], [])

    def test_2222b_simple_over_Q(self):
        """2.2.2.2.b (784.c.1) is (2,2)-isogenous over Q to the Weil restriction of an elliptic curve over Q(sqrt(7)), and
        every chi_p is reducible; chi_5 = (T^2 - 5)^2 is not (T^2 - aT + 5)(T^2 - bT + 5) with integers a, b, so the
        Jacobian is simple over Q.  Re-verified with `verify.py --reverify 2.2.2.2.b` on 2026-11-14."""
        c = read_json(CURVES_DIR / "2.2.2.2.b.json")
        self.assertEqual((c["class"], c["class_certified"], c["status"]), ("gsplit", True, "certified"))
        self.assertTrue(c["split"]["geometrically_split"])
        self.assertFalse(c["split"]["split_over_Q"])
        self.assertIn("Weil restriction of an elliptic curve E over Q(sqrt(7))", c["split"]["certificate"]["detail"])
        self.assertEqual(c["simplicity"]["reducible_chi"], c["simplicity"]["admissible_primes"])
        qs = c["q_simple"]
        self.assertEqual((qs["certified"], qs["prime"], qs["chi"], qs["method"]),
                         (True, 5, "T^4 - 10*T^2 + 25", "chi_not_elliptic_product"))
        self.assertEqual(qs["detail"], "chi_5 = T^4 - 10*T^2 + 25 is not of the form (T^2 - a*T + 5)*(T^2 - b*T + 5) "
                                       "with integers a, b (s1 = 0, s2 = -10: s1^2 - 4*(s2 - 2*p) = 80 is not a square)")
        log = (ROOT / c["verification"]["log"]).read_text()
        self.assertIn("Q-simple: " + qs["detail"], log)
        self.assertIn("class: gsplit", log)
        # the curated fields and the acceptance record survive the re-verification
        self.assertEqual((c["sources"], c["discovery"]["by"], c["lmfdb"]["label"], c["accepted_because"], c["dates"]["submitted"]),
                         (["BookerSutherland"], "Booker–Sutherland (extended database)", "784.c.1", "new for this class", "2026-08-30"))
        g = {e["key"]: e for e in read_json(ROOT / "data" / "groups.json")["groups"]}["2.2.2.2"]
        row = next(s for s in g["classes"]["gsplit"] if s["id"] == "2.2.2.2.b")
        self.assertIn("simple over ℚ: χ_5 = T^4 - 10*T^2 + 25 is not of the form", row["certificate"])

    def test_elliptic_product_certificates(self):
        """Every certificate of simplicity over Q by the elliptic product test is rechecked: p is a good prime of the
        even model, chi_p = T^4 - s1 T^3 + s2 T^2 - p s1 T + p^2, and s1^2 - 4(s2 - 2p) is not a perfect square, so no
        integers a, b give chi_p = (T^2 - aT + p)(T^2 - bT + p), as they would at every good prime if J ~ E x E' over Q."""
        import math
        n = 0
        for p in sorted(CURVES_DIR.glob("*.json")):
            c = read_json(p)
            qs = c["q_simple"]
            if "method" not in qs:
                continue   # an irreducible chi_p (the certificates verified before 2026-11-14 have no "method")
            n += 1
            self.assertEqual((qs["method"], qs["certified"]), ("chi_not_elliptic_product", True), c["id"])
            q = qs["prime"]
            disc_g, g = int(c["curve"]["discriminant"]), [int(a) for a in c["curve"]["g"]]
            self.assertTrue(q % 2 and disc_g % q and g[-1] % q and len(g) in (6, 7), c["id"])
            cs = [int(a) for a in coeffs_to_strings(parse_poly(qs["chi"].replace("T", "x")))]
            self.assertEqual((len(cs), cs[4], cs[1], cs[0]), (5, 1, q * cs[3], q * q), c["id"])
            s1, s2 = -cs[3], cs[2]
            disc = s1 * s1 - 4 * (s2 - 2 * q)
            self.assertFalse(disc >= 0 and math.isqrt(disc) ** 2 == disc, c["id"])
            self.assertFalse(any(a * (s1 - a) == s2 - 2 * q for a in range(-4 * q, 4 * q + 1)), c["id"])
            self.assertIn(f"chi_{q} = {qs['chi']} is not of the form", qs["detail"])
            self.assertIn(f"(s1 = {s1}, s2 = {s2}: s1^2 - 4*(s2 - 2*p) = {disc} is not a square)", qs["detail"])
            self.assertNotEqual(c["class"], "qsplit", c["id"])
        self.assertGreaterEqual(n, 1)


class ReverifyTests(unittest.TestCase):
    def test_reverify_finds_every_submission(self):
        """`verify.py --reverify ID` finds the accepted submission of every census curve by its equation, keeps its Magma
        inputs and takes the curated fields from the certificate (61 certificates had their credits or notes corrected
        after their submission was processed)."""
        for p in sorted(CURVES_DIR.glob("*.json")):
            c = read_json(p)
            path, sub, cert = verify.reverify_submission(c["id"])
            self.assertEqual(cert["id"], c["id"])
            self.assertTrue(path.name.endswith(".accepted.json"), path.name)
            v = verify.validate(sub)
            self.assertEqual((v["f"], v["h"], v.get("group"), v.get("cover")),
                             (c["submitted"]["f"], c["submitted"]["h"], c["submitted"]["claimed_group"], c["submitted"]["cover"]), c["id"])
            self.assertEqual((v.get("sources", []), v.get("discoverer", ""), v.get("year"), v["historical"], v.get("notes", ""),
                              v.get("reference", ""), v.get("date", ""), v.get("lmfdb_label", "")),
                             (c["sources"], c["discovery"]["by"], c["discovery"]["year"], c["discovery"]["historical"], c["notes"],
                              c["reference"], c["dates"]["submitted"], c["submitted"]["lmfdb_label_given"]), c["id"])
        self.assertEqual(verify.reverify_submission("2.2.2.2.b")[0].name, "paper-t2-072.accepted.json")
        with self.assertRaises(SystemExit):
            verify.reverify_submission("2.2.2.2.zz")


if __name__ == "__main__":
    unittest.main(verbosity=1)
