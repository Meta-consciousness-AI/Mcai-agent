# 变更记录（`docs/变更记录/`）

> 知识库 `data/kb.json` 是唯一权威源。任何增 / 改 / 删都应通过 `mcai change` 完成，
> 由工具写库并追加一行到 `kb.jsonl`；不要直接编辑 json，否则不留痕。

## 一行一条（JSONL）

| 字段 | 含义 |
|---|---|
| `ts` | 变更时间（本地时区，ISO 8601） |
| `kind` | `term` / `faq` / `relation` |
| `action` | `add` / `update` / `delete` |
| `key` | 术语名、问答问题，或「源术语->目标术语」 |
| `field` | 改的是哪一列（仅 update） |
| `before` / `after` | 改前 / 改后（删除时 after 为 null，新增时 before 为 null） |
| `reason` | 变更理由（数量减少时必填） |
| `basis` | 依据：文稿名/章节，或「作者口述」（必填） |
| `counts_before` / `counts_after` | 变更前后的术语/问答/关系计数 |
| `applied` | 是否已落盘（`--dry-run` 时为 false） |

## 用法

```powershell
# 改定义（需要理由与依据）
mcai change --kind term --action update --key 元识 --field definition --value "……" --reason "……" --basis "《元意识学说极简版》……"

# 删关系（数量减少，必须给理由）
mcai change --kind relation --action delete --key "元识->元知" --reason "……" --basis "……"

# 只校验不落盘
mcai change --kind term --action update --key 元识 --value "……" --basis "作者口述" --dry-run
```

工具会拒绝：缺 `--basis`；数量减少但缺 `--reason`；对象不存在或已存在。拒绝时不写 kb、也不写日志。

## 术语可改字段（`--field`）

| 字段 | 含义 | 说明 |
|---|---|---|
| `definition` | 定义（原文） | 65 条现有定义一字不动；改它要走完整核定 |
| `short_definition` | 一句话定义 | 展示层与 `definition` 完全相同时不渲染那一行 |
| `editor_note` | **编者释义（非原文）** | 作者 2026-12-09 启用；站点显示为「编者释义（非原文）」；不得是 `definition` 的复制 |
| `definition_en` | **英文定义** | 中文定义的译文，**以中文为准**；概念页在英文对照块内显示，并带固定声明句 |
| `editor_note_en` | **英文编者释义** | `editor_note` 的译文，同一英文对照块 |
| `disambiguation_en` | **英文辨析** | `disambiguation`（阶段性消歧句）的译文，同一英文对照块 |
| `definition_type` | **定义性质** | `quote`＝原文未改；`editor`＝经编者整理（2026-12-20 口径） |
| `sources` | **定义来源** | 对象列表；`curated` 来源的 `quote`／`quote_en` 随定稿同步，原文来源不动 |
| `evidence` | **文献引证** | 对象列表；只保留真正论述该词条的引文，错位引证应移除 |
| `category` | 分类 | |
| `en` | 英文术语名 | 机译，非作者译 |

**英文三件套的一致性**：`definition_en` / `editor_note_en` / `disambiguation_en` 要么同时有值、要么同时为空——只有一个非空会被 `tests/test_terminology.py` 判失败。原因是概念页把它们排在同一块里，「只译一半」会让读者以为另一半不存在。

**声明句**：英文块末尾固定显示「英文定义由中文定义译出，以中文为准。」（`mcai/i18n.py` 的 `DEFINITION_EN_DECLARATION`），任何一处显示英文都必须带上它。
