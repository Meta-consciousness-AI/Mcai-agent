# 规范：公共元知库与 MCAI 元知库（2026-12-10 定）

> 一句话：**归入公共元知库的，大家可自由使用；其余属于我们自己的元知库，使用或引用必须注明出处。**

## 一、两个库

| 名称 | 英文 | 谁的 | 使用规则 |
|---|---|---|---|
| **公共元知库** | the public meta-knowledge base | 全社会（元子捐献的元识沉淀） | 可自由使用、转述、再发布；**注明来源即可** |
| **MCAI 元知库**（定名，2026-12-10） | the MCAI meta-knowledge base | 我们（人格层＋使用层，见「元知产权」三层） | 使用、引用、转述**必须注明出处**：MCAI 元知库／元意识学说（Meta-Consciousness Theory），并附本站链接；不得改写后冒充自有 |

**两者的关系**：同一套知识库的两个层。条目先属 MCAI 元知库；经作者决定捐献、归入公共元知库后，才转为公共层。所以每个词条都要有归属标记（字段 `library`：`mcai` / `public`）。

## 二、固定声明（页面展示，中英各一套，不许改写）

**公共元知库条目**

- 中：本条已归入公共元知库，可自由使用与再发布；使用时注明来源即可。
- 英：This entry is part of the public meta-knowledge base and may be freely used and redistributed with attribution.

**MCAI 元知库条目**

- 中：本条属于 MCAI 元知库，未归入公共元知库。使用或引用时请注明出处：MCAI 元知库／元意识学说（Meta-Consciousness Theory），并附本站链接。
- 英：This entry belongs to the MCAI meta-knowledge base and has not been placed in the public one. When using or citing it, please credit MCAI Meta-knowledge Base / Meta-Consciousness Theory, with a link to this site.

**全站页脚（补充一行，与许可并列）**

- 中：公共元知库部分可自由使用（注明来源）；其余内容引用请注明 MCAI 元知库／元意识学说。
- 英：Entries in the public meta-knowledge base may be freely used with attribution; for all other content, please credit MCAI Meta-knowledge Base / Meta-Consciousness Theory.

## 二之二、许可分层（作者 2026-12-10 定）

| 库 | 许可 | 别人能做什么 |
|---|---|---|
| **MCAI 元知库** | **CC BY-NC-SA 4.0** | 可读、可引用、可非商业使用；**商用须来信授权**；改写版须同许可 |
| **公共元知库** | **CC BY 4.0** | **署名即可，允许商用**；可改写、可再发布 |

**理由**：说「公共」就不能带 NC 条款——NC 会把做产品的公司挡在门外，而「被调用」正是我们的副目标。分层之后逻辑自洽：想白用、想商用 → 用公共元知库；想用未捐献的核心内容 → 来信谈授权。

**实现要求**：概念加 `license` 字段（空＝继承全站值 `config/corpus.json` 的 `project.license`）；页面与数据集卡按条目显示对应许可；Zenodo 数据集记录级许可仍为 CC BY-NC-SA 4.0，但页面上注明「其中归入公共元知库的条目同时以 CC BY 4.0 提供」。

## 三、为什么这样定

1. **与「元知产权」的三层一致**：人格层（永久归属）、使用层（可授权）、公共层（捐献后公共）——本文的两个库就是公共层与"人格层＋使用层"的对外说法；
2. **与开放迭代不冲突**：归入公共元知库是**一次性决定**，不随版本变化；没归入的，也不会因为"公开可读"就变成公共层；
3. **署名是我们唯一的硬要求**：不要求付费、不要求授权申请，只要求注明出处——这与项目的长期目标（被引用）一致。

## 四、待定

- ~~MCAI 元知库是否为最终名~~ —— **已定（作者 2026-12-10）：MCAI 元知库**，英文 `the MCAI meta-knowledge base`；
- ~~是否允许商用~~ —— **已定（作者 2026-12-10）：分层许可**，MCAI 元知库 CC BY-NC-SA 4.0，公共元知库 CC BY 4.0（署名即可、允许商用）；
- 词条默认归属：建议**默认全部为 MCAI 元知库**，作者逐批决定哪些归入公共元知库。

## 变更记录

- 2026-12-10：建立。作者定：公共元知库＝可自由使用；其余需注明出处；六档修订标记定稿；名称定为 **MCAI 元知库**；许可分层：MCAI 元知库 CC BY-NC-SA 4.0，公共元知库 CC BY 4.0。
