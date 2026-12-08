import json
import unittest
from pathlib import Path

from mcai.knowledge import load
from mcai import site
from mcai.i18n import DEFINITION_EN_DECLARATION
from mcai.pipeline import kb_from_payload

ROOT = Path(__file__).resolve().parent.parent


class TerminologyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kb = load(ROOT)

    def test_homonyms_registered(self):
        rows = self.kb.homonyms("元意识")
        self.assertTrue(rows)
        self.assertTrue(rows[0].get("other_sense"))

    def test_concept_answer_exposes_homonyms(self):
        data = self.kb.answer("什么是元意识")
        self.assertIn("homonyms", data)
        self.assertTrue(data["homonyms"])

    def test_deprecated_mapping(self):
        # 登记表存在且结构正确；当前没有废弃术语
        self.assertIsInstance(self.kb.terminology.get("deprecated"), list)


class RelationTierTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kb = load(ROOT)

    def test_relations_have_tier(self):
        concept = self.kb.resolve("元识")
        self.assertTrue(concept)
        self.assertTrue(all("tier" in r for r in concept["relations"]))

    def test_core_only_excludes_mentions(self):
        result = self.kb.related("元识", depth=1, include_mentions=False)
        self.assertTrue(result["ok"])
        self.assertTrue(all(e.get("tier") != "mention" for e in result["edges"]))

    def test_with_mentions_includes_them(self):
        result = self.kb.related("元识", depth=1, include_mentions=True)
        tiers = {e.get("tier") for e in result["edges"]}
        self.assertIn("mention", tiers)


class ConceptVersionLogTest(unittest.TestCase):
    def test_version_log_exists_after_build(self):
        path = ROOT / "data" / "concept_versions.jsonl"
        self.assertTrue(path.exists())
        first = json.loads(path.read_text(encoding="utf-8").splitlines()[0])
        self.assertIn("term", first)
        self.assertIn("hash", first)


class DefinitionLayeringTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kb = load(ROOT)

    def test_default_definition_type_is_quote(self):
        for c in self.kb.concepts:
            self.assertEqual(c.get("definition_type", "quote"), "quote")

    def test_editor_note_allowed_but_not_a_copy(self):
        # editor_note 允许非空（作者 2026-12-09 启用），但不得是定义的复制。
        for c in self.kb.concepts:
            note = (c.get("editor_note") or "").strip()
            if note:
                self.assertNotEqual(note, (c.get("definition") or "").strip(), c.get("term"))


class EnglishFieldsTest(unittest.TestCase):
    """英文三件套：定义 / 编者释义 / 辨析。以中文为准，英文只作对照。"""

    @classmethod
    def setUpClass(cls):
        cls.kb = load(ROOT)

    def test_english_fields_are_all_or_nothing(self):
        for c in self.kb.concepts:
            present = [k for k in ("definition_en", "editor_note_en", "disambiguation_en")
                       if (c.get(k) or "").strip()]
            if present:
                self.assertEqual(len(present), 3,
                                 f"{c.get('term')} 只给了 {present}，英文三件套必须同时有值")

    def _kb_with_en(self, term: str) -> object:
        payload = json.loads((ROOT / "data" / "kb.json").read_text(encoding="utf-8"))
        for c in payload["concepts"]:
            if c["term"] == term:
                c["definition_en"] = "Emerge and come forth from the sequence of cosmic evolution."
                c["editor_note_en"] = "Editor's gloss, not the author's words."
                c["disambiguation_en"] = "Not to be confused with 'order' as a static arrangement."
        return kb_from_payload(payload)

    def test_definition_en_renders_with_declaration(self):
        kb = self._kb_with_en("序生")
        html = site.render_concept(kb, kb.by_term["序生"])
        self.assertIn("Emerge and come forth", html)
        self.assertIn(DEFINITION_EN_DECLARATION, html)

    def test_short_definition_row_hidden_when_identical(self):
        # 序生：short_definition 与 definition 完全相同 → 不渲染「一句话定义」行
        kb = self._kb_with_en("序生")
        html = site.render_concept(kb, kb.by_term["序生"])
        self.assertNotIn("一句话定义", html)

    def test_short_definition_row_shown_when_different(self):
        target = next(c for c in self.kb.concepts
                      if (c.get("short_definition") or "").strip() != (c.get("definition") or "").strip())
        kb = self._kb_with_en("序生")
        html = site.render_concept(kb, kb.by_term[target["term"]])
        self.assertIn("一句话定义", html)


if __name__ == "__main__":
    unittest.main()
