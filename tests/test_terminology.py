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

    def test_english_fields_follow_chinese(self):
        # 英文与中文一一对应：中文有哪几件，英文就该有哪几件。
        # 辨析不是必有的（作者 2026-12-09 定），中文没有辨析时英文也应为空。
        # 尚未翻译的词条（三个英文字段全空）不在此限——译文是逐条推进的。
        pairs = (("definition", "definition_en"),
                 ("editor_note", "editor_note_en"),
                 ("disambiguation", "disambiguation_en"))
        for c in self.kb.concepts:
            if not any((c.get(en) or "").strip() for _, en in pairs):
                continue
            for zh, en in pairs:
                zh_v = (c.get(zh) or "").strip()
                en_v = (c.get(en) or "").strip()
                if zh_v:
                    self.assertTrue(en_v, f"{c.get('term')} 缺 {en}")
                else:
                    self.assertFalse(en_v, f"{c.get('term')} 的 {zh} 为空，{en} 也该为空")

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

    def test_short_definition_row_not_rendered(self):
        # 短定义由生成逻辑从定义开头截出，永远与定义重复 → 页面不再展示这一行（作者 2026-12-09 定）
        kb = self._kb_with_en("序生")
        html = site.render_concept(kb, kb.by_term["序生"])
        self.assertNotIn("一句话定义", html)
        target = next(c for c in self.kb.concepts if (c.get("short_definition") or "").strip())
        html2 = site.render_concept(kb, kb.by_term[target["term"]])
        self.assertNotIn("一句话定义", html2)


if __name__ == "__main__":
    unittest.main()
