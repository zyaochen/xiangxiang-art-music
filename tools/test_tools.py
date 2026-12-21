import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestArtsData(unittest.TestCase):
    def test_paintings_schema_and_counts(self) -> None:
        arts = json.loads((ROOT / "data" / "arts.json").read_text(encoding="utf-8"))
        paintings = arts["paintings"]
        self.assertEqual(len(paintings), 48)
        for p in paintings:
            for k in (
                "id",
                "code",
                "name",
                "artist",
                "year_label",
                "country",
                "category",
                "age3",
                "age4",
                "age5",
                "fun_fact",
                "interaction",
                "color_word",
                "wiki_query",
            ):
                self.assertTrue(p.get(k), f"Missing {k} in {p.get('id')}")
            self.assertTrue(p["code"].startswith("P"), f"Bad code {p['code']}")

    def test_music_schema_and_counts(self) -> None:
        arts = json.loads((ROOT / "data" / "arts.json").read_text(encoding="utf-8"))
        music = arts["music"]
        self.assertEqual(len(music), 36)
        for m in music:
            for k in (
                "id",
                "code",
                "name",
                "composer",
                "year_label",
                "region",
                "instrument",
                "category",
                "age3",
                "age4",
                "age5",
                "fun_fact",
                "interaction",
                "wiki_query",
                "duration_hint",
            ):
                self.assertTrue(m.get(k), f"Missing {k} in {m.get('id')}")
            self.assertTrue(m["code"].startswith("M"), f"Bad code {m['code']}")


if __name__ == "__main__":
    unittest.main()
