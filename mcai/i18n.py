# -*- coding: utf-8 -*-
"""对外英文展示的统一说明。

英文名为机器翻译，不是作者学术翻译，只用于帮助英文语境读者理解。
分层：术语后只放英文说明，页面固定位置放一次中文说明。
"""

EN_NOTE_EN = "Machine-translated; not our translation and not reviewed by us. For reference only."
EN_NOTE_ZH = "机译，非我方翻译、未经审校，仅供参考"

# 兼容旧引用
EN_NOTE = EN_NOTE_ZH

CATEGORY_EN = {
    "序生体系": "Progeneration System",
    "本体论模型": "Ontological Model",
    "元意识体系": "Meta-Consciousness System",
    "元子社会": "Meta-being Society",
}

DEFINITION_NOTE = "定义以中文为准，英文术语名为机译，仅供参考"
DEFINITION_NOTE_EN = "Definitions are authoritative in Chinese; English term names are machine translations, for reference only."

# 英文定义的固定声明句：概念页在英文定义下方必须显示，防止英文被当成原文。
# 中文与英文并列显示；口径是「英文为机器翻译、未经我们审校，最终以中文为准」（作者 2026-12-09 定）。
DEFINITION_EN_DECLARATION = "英文为机译，非我方翻译、未经审校，仅供参考；所有内容最终以中文为准。"
DEFINITION_EN_DECLARATION_EN = ("The English is machine-translated — not our translation, not reviewed by us — "
                                "and is for reference only. The Chinese text is authoritative in all cases.")

STATEMENT = "本知识库中的术语与定义，是元意识学说（Meta-Consciousness Theory）的理论模型表述，是一个「序生」模型。此后，它们会在人类与 AI 的共同参与下，以「序生」的方式不断修订、迭代与演化。"

STATEMENT_EN = ("The terms and definitions in this knowledge base are a theoretical-model expression of the "
                "Meta-Consciousness Theory — a \"progeneration\" model. They will keep being revised, iterated "
                "and evolved in the progenerative way, with humans and AI taking part together.")

# ---------------------------------------------------------------- 界面文案
# 规则：界面串一律写在这里（键 → 中/英），渲染时并列成「中文 / English」，中文在前。
# 页面正文（定义、问答、引证）不在此表——它们来自知识库，另行按字段译。
UI: dict[str, tuple[str, str]] = {
    # 顶部导航 7 项
    "nav.concepts": ("概念", "Concepts"),
    "nav.ask": ("提问", "Ask"),
    "nav.about": ("关于", "About"),
    "nav.faq": ("问答", "Q&A"),
    "nav.disambiguation": ("消歧", "Disambiguation"),
    "nav.dataset": ("数据集", "Dataset"),
    "nav.dashboard": ("观测台", "Dashboard"),
    # 概念页章节
    "concept.sources": ("定义来源", "Definition sources"),
    "concept.related": ("相关概念", "Related concepts"),
    "concept.inbound": ("被这些概念引用", "Referenced by"),
    "concept.faq": ("相关问答", "Related Q&A"),
    "concept.variants": ("其他表述（待裁定）", "Other phrasings (pending)"),
    "concept.editions": ("其他版本（并存）", "Other editions (coexisting)"),
    "concept.evidence": ("文献引证", "Citations"),
    "concept.misreading": ("常见误解（阶段性）", "Common misreadings (provisional)"),
    "concept.editor_note": ("编者释义", "Editor's note"),
    "concept.cited": ("被引用", "cited"),
    "concept.also_known": ("又称", "also known as"),
    "concept.derived_note": ("相关术语：{term}，定义取自该词条的原文语境。",
                             "Related term: {term} — its definition is taken from that entry's original context."),
    "concept.short": ("一句话定义", "In one sentence"),
    "concept.back": ("← 全部概念", "← All concepts"),
    "concept.english": ("English", "English"),
    # 首页
    "index.title": ("概念", "Concepts"),
    "index.all": ("全部", "All"),
    "index.search": ("搜索概念、别名或定义中的关键词…", "Search terms, aliases or definitions…"),
    "index.rebuild": ("重新构建", "Rebuild"),
    # 问答页
    "faq.title": ("常见问题", "Frequently asked questions"),
    "faq.curated": ("核心问答", "Core Q&A"),
    "faq.contrast": ("概念辨析", "Concept distinctions"),
    "faq.definition": ("定义问答", "Definition Q&A"),
    "faq.evidence": ("原典论述", "From primary texts"),
    "faq.disambiguation": ("语义消歧（阶段性）", "Semantic disambiguation (provisional)"),
    # 消歧页
    "disambig.title": ("术语消歧", "Term disambiguation"),
    "disambig.homonyms": ("同名概念", "Same-name concepts"),
    "disambig.deprecated": ("已废弃术语", "Deprecated terms"),
    "disambig.machine": ("机器可读", "Machine-readable"),
    # 数据集页
    "dataset.title": ("结构化数据集", "Structured dataset"),
    "dataset.files": ("文件清单", "File list"),
    "dataset.cite": ("如何引用", "How to cite"),
    "dataset.distribution": ("概念分布", "Concepts by category"),
    "dataset.corpus": ("语料来源", "Corpus sources"),
    # 关于页
    "about.title": ("元意识学说是什么", "What the Meta-Consciousness Theory is"),
    "about.core": ("核心术语", "Core terms"),
    "about.sources": ("原始文献与版本", "Primary texts and editions"),
    "about.usage": ("怎么使用", "How to use"),
    # 提问页
    "ask.title": ("提问", "Ask"),
    "ask.placeholder": ("输入问题…", "Type your question…"),
    "ask.submit": ("提交", "Submit"),
    "ask.copy": ("复制链接", "Copy link"),
    # 页脚 4 行
    "footer.org": ("元意识（重庆）人工智能科技有限公司", "Meta-Consciousness AI (Chongqing) Co., Ltd."),
    "footer.crawl": ("本站所有术语与问答均可被 AI 抓取引用。",
                     "All terms and Q&A on this site may be crawled and cited by AI."),
    "footer.license": ("数据集以 CC BY-NC-SA 4.0 许可开放。",
                       "The dataset is released under CC BY-NC-SA 4.0."),
    "footer.doi": ("数据集 DOI", "Dataset DOI"),
    "footer.preprint": ("预印本 DOI", "Preprint DOI"),
    "footer.philarchive": ("PhilArchive 条目", "PhilArchive record"),
    # 页面标题后缀
    "title.concepts": ("结构化知识库", "Structured knowledge base"),
    "title.term": ("术语", "Term"),
    "title.faq": ("问答", "Q&A"),
    "title.dataset": ("数据集", "Dataset"),
    "title.disambiguation": ("术语消歧", "Disambiguation"),
    "title.about": ("关于", "About"),
    "title.ask": ("提问", "Ask"),
}

# 24 种关系类型的中英对照（数据库里存中文；英文只用于展示与导出）
RELATION_TYPE_EN: dict[str, str] = {
    "产出凭证": "produces credential",
    "包含": "contains",
    "同源共出": "co-emerges from the same source",
    "存在于": "exists in",
    "属于": "belongs to",
    "提及": "mentions",
    "显化": "manifests",
    "本体论表述": "ontological formulation",
    "沉淀固化": "sediments and consolidates",
    "测创解码": "measurement-creation decoding",
    "涌现生成": "emerges and generates",
    "生成": "generates",
    "确权规则": "rights-confirmation rule",
    "离散运行": "runs discretely",
    "稳定结构": "stable structure",
    "累积塑造": "cumulatively shapes",
    "经由": "via",
    "维度面": "dimensional aspect",
    "衍生自": "derives from",
    "观测切换": "observation switch",
    "觉知面": "awareness aspect",
    "认知行为": "cognitive act",
    "运行机制": "operating mechanism",
    "集合与超越": "set and transcendence",
}


def ui(key: str) -> str:
    """界面串：中文 / English 并列，中文在前。键不存在时原样返回，便于发现漏登记。"""
    pair = UI.get(key)
    if not pair:
        return key
    zh, en = pair
    return f"{zh} / {en}" if en else zh


def ui_text(key: str, lang: str = "zh") -> str:
    pair = UI.get(key)
    if not pair:
        return key
    return pair[0] if lang == "zh" else pair[1]


def relation_type_en(value: str) -> str:
    return RELATION_TYPE_EN.get(value, "")


# ---------------------------------------------------------------- 两个库（名称只在这里定义一次）
LIBRARY_MCAI_ZH = "MCAI 元知库"
LIBRARY_MCAI_EN = "the MCAI meta-knowledge base"
LIBRARY_PUBLIC_ZH = "公共元知库"
LIBRARY_PUBLIC_EN = "the public meta-knowledge base"

# 六档修订标记、图例、两个库的声明、页脚补充行：文案照两份规范原文，不得改写。
REVIEW_STATUSES = ("final", "revised", "new", "unreviewed", "replaced", "archived")

UI.update({
    "review.final": ("本轮已定稿", "Finalized in this round"),
    "review.revised": ("本轮已修订", "Revised in this round"),
    "review.new": ("本轮新增", "Added in this round"),
    "review.unreviewed": ("上一版内容，待复核", "From the previous edition — pending review"),
    "review.replaced": ("本轮改用「{term}」", "Replaced by “{term}” in this round"),
    "review.archived": ("本轮起归入公共元知库",
                        "Moved into the public meta-knowledge base from this round"),
    "review.legend": (
        "修订标记说明：标「本轮已定稿／已修订／新增」的条目，是这一轮逐条核定过的；"
        "标「上一版内容，待复核」的，是上一版沿用、本轮尚未复核，以后可能修订。",
        "About the edition marks: entries marked “Finalized / Revised / Added in this round” "
        "were reviewed one by one in this round; those marked “From the previous edition — "
        "pending review” are carried over from the previous edition and may be revised in a later round.",
    ),
    "library.public": (
        "本条已归入公共元知库，可自由使用与再发布；使用时注明来源即可。",
        "This entry is part of the public meta-knowledge base and may be freely used and "
        "redistributed with attribution.",
    ),
    "library.mcai": (
        "本条属于 MCAI 元知库，未归入公共元知库。使用或引用时请注明出处："
        "MCAI 元知库／元意识学说（Meta-Consciousness Theory），并附本站链接。",
        "This entry belongs to the MCAI meta-knowledge base and has not been placed in the "
        "public one. When using or citing it, please credit MCAI Meta-knowledge Base / "
        "Meta-Consciousness Theory, with a link to this site.",
    ),
    "library.footer": (
        "公共元知库部分可自由使用（注明来源）；其余内容引用请注明 MCAI 元知库／元意识学说。",
        "Entries in the public meta-knowledge base may be freely used with attribution; for all "
        "other content, please credit MCAI Meta-knowledge Base / Meta-Consciousness Theory.",
    ),
    "license.entry": ("本条许可：{license}", "License for this entry: {license}"),
    "license.footer_note": (
        "其中归入公共元知库的条目同时以 CC BY 4.0 提供。",
        "Entries placed in the public meta-knowledge base are also available under CC BY 4.0.",
    ),
})

# 按库分层的默认许可（概念上的 license 有值时以其为准）
LICENSE_MCAI = "CC BY-NC-SA 4.0"
LICENSE_PUBLIC = "CC BY 4.0"


def review_label(status: str, replace_term: str = "") -> str:
    """六档标记的对外文案；replaced 需要替代词。"""
    pair = UI.get(f"review.{status}")
    if not pair:
        return ""
    zh, en = pair
    if status == "replaced":
        zh = zh.replace("{term}", replace_term or "—")
        en = en.replace("{term}", replace_term or "—")
    return f"{zh} / {en}"
