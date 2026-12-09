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
