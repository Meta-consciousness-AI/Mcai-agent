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

    def test_definition_type_tracks_editorial_text(self):
        # 作者 2026-12-09 定：不再按「是否逐字引文」一刀切；
        # 经编者整理的定义标 editor，原文未改的才是 quote。
        editors = {
            "元子社会的风险清单", "元子社会的刚性底线", "元子社会", "元子", "心识",
            "元知社会", "元态能量", "元识主义", "元时空", "绝对实在",
            "序生智能体", "意义互联网", "势差空间", "本体", "不可穿透性", "新有", "广义元知",
        }
        actual = {c["term"] for c in self.kb.concepts if c.get("definition_type") == "editor"}
        self.assertEqual(actual, editors)
        self.assertEqual(sum(c.get("definition_type") == "quote" for c in self.kb.concepts), 48)
        self.assertEqual({c.get("definition_type") for c in self.kb.concepts}, {"quote", "editor"})

    def test_editor_note_allowed_but_not_a_copy(self):
        # editor_note 允许非空（作者 2026-12-09 启用），但不得是定义的复制。
        for c in self.kb.concepts:
            note = (c.get("editor_note") or "").strip()
            if note:
                self.assertNotEqual(note, (c.get("definition") or "").strip(), c.get("term"))


class ModuleOneLeftoversTest(unittest.TestCase):
    """0.5.1 收口：引证错位与来源旧句已清，不能再被重建或回归带回。"""

    @classmethod
    def setUpClass(cls):
        cls.kb = load(ROOT)

    def test_misattached_evidence_removed(self):
        con = self.kb.by_term["意识"]
        self.assertEqual(con.get("evidence"), [])
        state = self.kb.by_term["元态"]
        self.assertEqual(len(state.get("evidence") or []), 1)
        self.assertEqual(state["evidence"][0].get("location"), "p16")
        self.assertTrue(state["evidence"][0].get("quote", "").startswith("元态："))
        self.assertEqual(sum(len(c.get("evidence") or []) for c in self.kb.concepts), 152)

    def test_curated_source_quotes_match_current_definitions(self):
        for term in ("元知社会", "元识主义", "绝对实在"):
            c = self.kb.by_term[term]
            source = c["sources"][0]
            self.assertEqual(source.get("origin"), "curated", term)
            self.assertEqual(source.get("quote"), c["definition"], term)
            self.assertEqual(source.get("quote_en"), c["definition_en"], term)
            self.assertEqual(c.get("definition_type"), "editor", term)


class EnglishFieldsTest(unittest.TestCase):
    """英文三件套：定义 / 编者释义 / 辨析。以中文为准，英文只作对照。"""

    @classmethod
    def setUpClass(cls):
        cls.kb = load(ROOT)

    def test_english_never_orphaned(self):
        # 译文必须在中文之后：有英文而中文为空 → 一定出错。
        # 反向（中文有、英文还没灌）在分批推进期间允许存在，由构建时的「待译清单」统计，
        # 等 563 项清零后自然全部对应（作者 2026-12-09 定：英文分批机译、不审校）。
        pairs = (("definition", "definition_en"),
                 ("editor_note", "editor_note_en"),
                 ("disambiguation", "disambiguation_en"))
        for c in self.kb.concepts:
            for zh, en in pairs:
                zh_v = (c.get(zh) or "").strip()
                en_v = (c.get(en) or "").strip()
                if en_v:
                    self.assertTrue(zh_v, f"{c.get('term')} 有 {en} 却没有 {zh}")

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


class BilingualUiTest(unittest.TestCase):
    """界面文案双语：中文 / English 并列，中文在前；页脚四行都要有英文。"""

    @classmethod
    def setUpClass(cls):
        cls.kb = load(ROOT)
        from mcai.pipeline import kb_from_payload
        cls.kbobj = kb_from_payload(cls.kb.payload)

    def test_ui_strings_are_bilingual(self):
        from mcai.i18n import UI, ui
        self.assertGreaterEqual(len(UI), 40)
        for key, (zh, en) in UI.items():
            self.assertTrue(zh, key)
            self.assertTrue(en, f"{key} 缺英文")
            self.assertEqual(ui(key), f"{zh} / {en}")

    def test_nav_and_footer_render_english(self):
        html = site.render_index(self.kbobj)
        for nav in ("概念 / Concepts", "提问 / Ask", "关于 / About", "数据集 / Dataset"):
            self.assertIn(nav, html)
        footer = html[html.index('<footer'):]
        self.assertIn("Meta-Consciousness AI (Chongqing) Co., Ltd.", footer)
        self.assertIn("crawled and cited by AI", footer)
        self.assertIn("CC BY-NC-SA 4.0", footer)
        self.assertIn("Dataset DOI", footer)
        self.assertIn("Preprint DOI", footer)

    def test_relation_types_have_english(self):
        from mcai.i18n import RELATION_TYPE_EN
        types = {r["type"] for c in self.kb.concepts for r in (c.get("relations") or [])}
        missing = sorted(t for t in types if not RELATION_TYPE_EN.get(t))
        self.assertFalse(missing, f"缺 type_en：{missing}")


class ReviewMarkTest(unittest.TestCase):
    """六档修订标记与两个库：文案与两份规范逐字一致，字段齐全。"""

    @classmethod
    def setUpClass(cls):
        cls.kb = load(ROOT)

    def test_every_concept_has_status_and_library(self):
        from mcai.i18n import REVIEW_STATUSES
        for c in self.kb.concepts:
            self.assertIn(c.get("review_status"), REVIEW_STATUSES, c.get("term"))
            self.assertIn(c.get("library"), ("mcai", "public"), c.get("term"))

    def test_six_labels_match_spec(self):
        from mcai.i18n import review_label
        expect = {
            "final": "本轮已定稿 / Finalized in this round",
            "revised": "本轮已修订 / Revised in this round",
            "new": "本轮新增 / Added in this round",
            "unreviewed": "上一版内容，待复核 / From the previous edition — pending review",
            "archived": "本轮起归入公共元知库 / Moved into the public meta-knowledge base from this round",
        }
        for status, text in expect.items():
            self.assertEqual(review_label(status), text)
        self.assertEqual(review_label("replaced", "新词"),
                         "本轮改用「新词」 / Replaced by “新词” in this round")

    def test_legend_and_library_statements(self):
        from mcai.i18n import UI, LIBRARY_MCAI_ZH, LIBRARY_PUBLIC_ZH
        legend_zh, legend_en = UI["review.legend"]
        self.assertTrue(legend_zh.startswith("修订标记说明："))
        self.assertTrue(legend_en.startswith("About the edition marks:"))
        self.assertIn("本条已归入公共元知库，可自由使用与再发布；使用时注明来源即可。",
                      UI["library.public"][0])
        self.assertTrue(UI["library.mcai"][0].startswith(f"本条属于 {LIBRARY_MCAI_ZH}，未归入{LIBRARY_PUBLIC_ZH}。"))
        self.assertIn("公共元知库部分可自由使用（注明来源）", UI["library.footer"][0])


if __name__ == "__main__":
    unittest.main()
