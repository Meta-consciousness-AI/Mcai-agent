"""静态站点生成：概念百科页、FAQ 页、数据集页，以及 sitemap / robots / llms.txt。"""
from __future__ import annotations

import html
import json
import shutil
from pathlib import Path

from . import guide, manifest, ordering, schema
from .ask_template import ASK_TEMPLATE
from .i18n import (EN_NOTE_EN, EN_NOTE_ZH, DEFINITION_EN_DECLARATION,
                   DEFINITION_EN_DECLARATION_EN, STATEMENT, STATEMENT_EN,
                   REVIEW_STATUSES, review_label, LICENSE_MCAI, LICENSE_PUBLIC,
                   ui, ui_text, relation_type_en)
from .extract import Concept, KnowledgeBase

DATASET_DOI = "10.5281/zenodo.23789330"
# 页面计数：复用远程 /r 端点（跨域、不导航、不阻塞）
TRACK_URL = "https://mcai-mcp-public-338698-11-1316838521.sh.run.tcloudbase.com/r"
PUBLIC_API_BASE = "https://mcai-mcp-public-338698-11-1316838521.sh.run.tcloudbase.com/api/v1"

CSS = """
:root{
  --paper:#faf8f4; --ink:#1c1b19; --muted:#6b665e; --line:#e3ddd2;
  --accent:#8a3324; --accent-soft:#f3e7e2; --card:#fffdf9; --tag:#efe9df;
}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);
  font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",system-ui,sans-serif;
  line-height:1.75;font-size:16px}
a{color:var(--accent);text-decoration:none;border-bottom:1px solid transparent}
a:hover{border-bottom-color:var(--accent)}
header.site{border-bottom:1px solid var(--line);background:rgba(255,253,249,.92);
  position:sticky;top:0;z-index:10;backdrop-filter:blur(6px)}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
.site-inner{display:flex;align-items:center;justify-content:space-between;height:64px;gap:16px}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;letter-spacing:.04em}
.brand .dot{width:10px;height:10px;border-radius:50%;background:var(--accent)}
.brand small{display:block;font-weight:400;color:var(--muted);font-size:11px;letter-spacing:.18em}
nav.site a{margin-left:18px;color:var(--muted);font-size:14px}
nav.site a:hover{color:var(--ink)}
.hero{padding:64px 0 40px;border-bottom:1px solid var(--line)}
.hero h1{font-family:"Noto Serif SC","Songti SC",serif;font-size:44px;line-height:1.25;margin:0 0 16px;font-weight:700}
.hero p{max-width:720px;color:var(--muted);font-size:17px;margin:0 0 24px}
.stats{display:flex;gap:36px;flex-wrap:wrap;margin-top:28px}
.stat b{display:block;font-size:30px;font-family:"Noto Serif SC",serif}
.stat span{color:var(--muted);font-size:13px;letter-spacing:.05em}
.toolbar{display:flex;gap:12px;flex-wrap:wrap;align-items:center;padding:24px 0 8px}
.toolbar input{flex:1 1 260px;padding:11px 14px;border:1px solid var(--line);border-radius:8px;
  background:var(--card);font-size:15px;color:var(--ink);outline:none}
.toolbar input:focus{border-color:var(--accent)}
.chip{border:1px solid var(--line);background:var(--card);border-radius:999px;padding:6px 14px;
  font-size:13px;color:var(--muted);cursor:pointer}
.chip.active{background:var(--ink);color:#fff;border-color:var(--ink)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;padding:20px 0 64px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:20px 20px 16px;
  display:flex;flex-direction:column;gap:8px;transition:.15s}
.card:hover{transform:translateY(-2px);box-shadow:0 8px 24px rgba(28,27,25,.06)}
.card h3{margin:0;font-size:19px;font-family:"Noto Serif SC",serif}
.card .cat{font-size:11px;letter-spacing:.12em;color:var(--muted);text-transform:uppercase}
.card p{margin:0;color:var(--muted);font-size:14px;line-height:1.7}
.card .meta{margin-top:auto;font-size:12px;color:#a39c90;display:flex;gap:10px}
.badge{display:inline-block;padding:1px 7px;border-radius:4px;font-size:11px;background:var(--tag);color:var(--muted)}
.badge.conflict{background:#fbe6e3;color:#a3311f}
.badge.thin{background:#fdf3dc;color:#8a6a1d}
.badge.rev{margin-left:10px;font-size:12px;vertical-align:middle}
.rev-final,.rev-revised,.rev-new{background:#e7f2ea;color:#2f6b45}
.rev-unreviewed{background:#ececec;color:#6b6b6b}
.rev-replaced{background:#f3ede2;color:#7a5a1e}
.rev-archived{background:#f5f1ea;color:#7a7368;border:1px solid #e2dcd2}
.rev-legend{font-size:12px;line-height:1.7;color:var(--muted);border-left:3px solid var(--line);padding-left:12px;margin:10px 0 18px}
.library-block{margin:6px 0 26px;padding:10px 14px;background:var(--card);border:1px solid var(--line);border-radius:8px;font-size:13px;line-height:1.7;color:#3d3a35}
.entry-license{margin:-16px 0 26px;padding:0 14px;font-size:12px;line-height:1.7;color:var(--muted)}
article.concept{padding:44px 0 64px;max-width:760px}
article.concept h1{font-family:"Noto Serif SC",serif;font-size:40px;line-height:1.3;margin:0 0 6px}
.en{color:var(--muted);font-size:14px;letter-spacing:.06em;margin-bottom:26px}
.derived-from{margin:-14px 0 22px;font-size:13px;color:var(--muted)}
.lead{font-size:19px;line-height:1.9;border-left:3px solid var(--accent);padding-left:20px;margin:0 0 32px}
.shortdef{color:var(--muted);font-size:14px;margin:-6px 0 18px;letter-spacing:.02em}
.en-block{border-top:1px dashed var(--line);margin-top:44px;padding-top:4px}
.en-def{font-size:16px;line-height:1.8;color:#3d3a35;margin:0 0 12px}
.en-sub{font-size:14px;line-height:1.8;color:var(--muted);margin:0 0 10px}
.en-decl{font-size:13px;color:var(--muted);margin:14px 0 0;padding-left:12px;border-left:2px solid var(--line)}
h2.sec{font-family:"Noto Serif SC",serif;font-size:20px;margin:40px 0 12px;padding-bottom:8px;border-bottom:1px solid var(--line)}
.quotes blockquote{margin:0 0 16px;padding:14px 18px;background:var(--card);border:1px solid var(--line);border-radius:8px;color:#3d3a35;font-size:15px}
.quotes cite{display:block;margin-top:8px;color:var(--muted);font-size:12px;font-style:normal}
h3.doc-title{font-size:14px;color:var(--muted);margin:22px 0 10px;font-weight:600;letter-spacing:.02em}
.campaign{background:#fdf7f3;border:1px solid #efddd2;border-radius:10px;padding:16px 20px;margin:36px 0}
.campaign p{margin:0 0 8px}
.small{font-size:12px;line-height:1.6}
.rel{display:flex;flex-wrap:wrap;gap:8px}
.rel a{background:var(--card);border:1px solid var(--line);border-radius:999px;padding:5px 13px;font-size:14px}
.rel a small{color:var(--muted);margin-left:6px;font-size:11px}
.faq-item{border-bottom:1px solid var(--line);padding:18px 0}
.faq-item h3{margin:0 0 8px;font-size:17px}
.faq-item p{margin:0;color:#3d3a35}
.toc{position:sticky;top:88px;align-self:start;font-size:14px}
.layout{display:grid;grid-template-columns:220px 1fr;gap:48px}
footer.site{border-top:1px solid var(--line);padding:32px 0 56px;color:var(--muted);font-size:13px}
.muted{color:var(--muted)}
.btn{display:inline-block;background:var(--ink);color:#fff;border-radius:8px;padding:10px 18px;font-size:14px;border:0;cursor:pointer}
.btn:hover{border-bottom:0;opacity:.9}
.btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--line)}
table.kv{width:100%;border-collapse:collapse;font-size:14px}
table.kv td{padding:8px 0;border-bottom:1px solid var(--line);vertical-align:top}
table.kv td:first-child{color:var(--muted);width:130px}
@media(max-width:760px){.hero h1{font-size:32px}.layout{grid-template-columns:1fr}.toc{display:none}
  .site-inner{height:auto;flex-wrap:wrap;padding:10px 0;gap:8px}
  .brand small{display:none}
  nav.site{width:100%;display:flex;overflow-x:auto;white-space:nowrap;-webkit-overflow-scrolling:touch}
  nav.site a{margin-left:0;margin-right:16px;white-space:nowrap}
  .hero{padding:40px 0 28px}
  .stats{gap:24px}.stat b{font-size:24px}}
"""

JS = """
(function(){
  const input=document.getElementById('search');
  const cards=[...document.querySelectorAll('[data-card]')];
  const chips=[...document.querySelectorAll('.chip')];
  let cat='all';
  function apply(){
    const q=(input&&input.value||'').trim().toLowerCase();
    cards.forEach(c=>{
      const okCat = cat==='all' ? true
        : (cat==='derived' ? c.dataset.kind==='derived' : c.dataset.cat===cat);
      const okQ=!q||c.dataset.text.includes(q);
      c.style.display=(okCat&&okQ)?'':'none';
    });
  }
  if(input)input.addEventListener('input',apply);
  chips.forEach(ch=>ch.addEventListener('click',()=>{
    chips.forEach(x=>x.classList.remove('active'));
    ch.classList.add('active');cat=ch.dataset.cat;apply();
  }));
  const rebuild=document.getElementById('rebuild');
  if(rebuild)rebuild.addEventListener('click',async()=>{
    rebuild.disabled=true;const old=rebuild.textContent;rebuild.textContent='重建中…';
    try{
      const r=await fetch('/api/rebuild',{method:'POST'});
      const j=await r.json();
      rebuild.textContent=j.ok?('已重建 '+j.concepts+' 个概念'):'重建失败';
      if(j.ok)setTimeout(()=>location.reload(),900);
    }catch(e){rebuild.textContent='需要本地服务';}
    setTimeout(()=>{rebuild.disabled=false;rebuild.textContent=old},2500);
  });
})();
"""


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def _rel_label(value: str) -> str:
    """关系类型：中文在前，有对照时并列英文（如「提及 / mentions」）。"""
    en = relation_type_en(value)
    return f"{value} / {en}" if en else value


def _doc_label(title: str) -> str:
    """书名号只在标题没有自带时补，避免《《元意识》学说》。"""
    return title if title.startswith("《") else f"《{title}》"


def _jsonld(data: dict | list) -> str:
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def _page(project: dict, title: str, body: str, head_extra: str = "", active: str = "",
          path: str = "index.html", description: str = "") -> str:
    base = project["site_url"].rstrip("/")
    canonical = f"{base}/{path.lstrip('/')}"
    desc = description or f"{project['brand']}学说的结构化知识资产：术语定义、标准问答、知识图谱与开放数据集。"
    nav = [
        ("index.html", ui("nav.concepts"), "concepts"),
        ("ask.html", ui("nav.ask"), "ask"),
        ("about.html", ui("nav.about"), "about"),
        ("faq/index.html", ui("nav.faq"), "faq"),
        ("disambiguation.html", ui("nav.disambiguation"), "disambiguation"),
        ("dataset/index.html", ui("nav.dataset"), "dataset"),
        ("dashboard.html", ui("nav.dashboard"), "dashboard"),
    ]
    links = "".join(
        f'<a href="/{href}"{" style=\'color:var(--ink)\'" if key == active else ""}>{label}</a>'
        for href, label, key in nav
    )
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{_esc(title)}</title>
<meta name="description" content="{_esc(desc)}">
<link rel="canonical" href="{_esc(canonical)}">
<meta property="og:type" content="article">
<meta property="og:title" content="{_esc(title)}">
<meta property="og:description" content="{_esc(desc)}">
<meta property="og:url" content="{_esc(canonical)}">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="/assets/style.css">
{head_extra}
</head>
<body>
<header class="site"><div class="wrap site-inner">
  <a class="brand" href="/index.html" style="border:0;color:inherit"><span class="dot"></span>
    <span>{_esc(project['brand'])}<small>KNOWLEDGE ASSETS</small></span></a>
  <nav class="site">{links}</nav>
</div></header>
{body}
<footer class="site"><div class="wrap">
  <p>{_esc(project['org'])} / {_esc(ui_text('footer.org', 'en'))} · {_esc(project['name'])} v{_esc(project['version'])}</p>
  <p class="statement">{STATEMENT}<br><span class="en">{STATEMENT_EN}</span></p>
  <p class="muted">{EN_NOTE_ZH} / {EN_NOTE_EN}</p>
  <p class="muted">{_esc(ui('footer.crawl'))}</p>
  <p class="muted">{_esc(ui('footer.license'))} {_esc(ui('license.footer_note'))}</p>
  <p class="muted">{_esc(ui('library.footer'))}</p>
  <p class="muted">{_esc(ui('footer.doi'))} / Dataset DOI：<a href="https://doi.org/{DATASET_DOI}">10.5281/zenodo.23789330</a>
    · {_esc(ui('footer.preprint'))} / Preprint DOI：<a href="https://doi.org/10.5281/zenodo.23830600">10.5281/zenodo.23830600</a>
    · <a href="https://philarchive.org/rec/MCAKAO">{_esc(ui('footer.philarchive'))}</a></p>
</div></footer>
<script src="/assets/app.js"></script>
<script>try{{fetch("{TRACK_URL}?src=p-{path.replace('/', '-').replace('.html', '')}",{{mode:"no-cors",redirect:"manual",cache:"no-store"}}).catch(function(){{}})}}catch(e){{}}</script>
</body></html>"""


def render_index(kb: KnowledgeBase) -> str:
    project = kb.project
    cats = ordering.ordered_categories(kb.stats["categories"])
    chips = f'<button class="chip active" data-cat="all">{ui("index.all")}</button>' + "".join(
        f'<button class="chip" data-cat="{_esc(c)}">{_esc(c)}</button>' for c, _ in cats
    )
    derived_count = kb.stats.get("concept_kind", {}).get("derived", 0)
    cards = []
    order_map = {name: i for i, name in enumerate(ordering.CATEGORY_ORDER)}
    front_count = len(ordering.FRONT_TERMS)
    def _card_key(item):
        idx, c = item
        if c.kind == "derived":
            return (2, 99, ordering.term_rank(c.term), idx)
        fr = ordering.front_rank(c.term)
        if fr < front_count:
            return (0, fr, 0, idx)
        return (1, order_map.get(c.category, 50), ordering.term_rank(c.term), idx)

    for _, c in sorted(enumerate(kb.concepts), key=_card_key):
        badge = ""
        if c.status == "conflict":
            badge = '<span class="badge conflict">定义待裁定</span>'
        elif c.status == "thin":
            badge = '<span class="badge thin">定义偏薄</span>'
        cards.append(
            f"""<a class="card" data-card data-kind="{_esc(c.kind)}" data-cat="{_esc(c.category)}"
       data-text="{_esc((c.term + ' ' + c.en + ' ' + ' '.join(c.aliases) + ' ' + c.definition).lower())}"
       href="/concepts/{c.slug}.html">
  <span class="cat">{_esc(c.category)}</span>
  <h3>{_esc(c.term)}</h3>
  <p>{_esc(c.short_definition)}</p>
  <span class="meta">{_esc(c.en or '')} {badge}</span>
</a>"""
        )

    body = f"""<main>
<section class="hero"><div class="wrap">
  <h1>把一套学说<br>做成 AI 能直接引用的知识资产</h1>
  <p>这里是「{_esc(project['brand'])}」学说的结构化词条库：每条定义都经过多源比对、去重与一致性标注，
  每个概念都有独立 URL、结构化数据标记与标准问答，供搜索引擎与 AI 模型直接抓取、引用与继承。</p>
  <div class="stats">
    <div class="stat"><b>{kb.stats['concepts']}</b><span>概念词条</span></div>
    <div class="stat"><b>{kb.stats['faqs']}</b><span>标准问答</span></div>
    <div class="stat"><b>{kb.stats['relations']}</b><span>概念关系</span></div>
    <div class="stat"><b>{kb.stats['characters']:,}</b><span>语料字数</span></div>
  </div>
</div></section>
<section class="wrap">
  <div class="toolbar">
    <input id="search" type="search" placeholder="{ui('index.search')}">
    <button class="btn ghost" id="rebuild" type="button">{ui('index.rebuild')}</button>
  </div>
  <div class="toolbar" style="padding-top:4px">{chips}</div>
  <div class="grid">{''.join(cards)}</div>
</section>
</main>"""
    head = _jsonld(schema.defined_term_set(kb, project))
    return _page(project, f"{project['brand']}学说 · {ui('title.concepts')}", body, head, "concepts",
                 path="index.html")


def render_concept(kb: KnowledgeBase, c: Concept) -> str:
    project = kb.project
    by_term = kb.by_term
    related = []
    for rel in c.relations:
        target = by_term.get(rel["target"])
        if target:
            related.append(
                f'<a href="/concepts/{target.slug}.html">{_esc(target.term)}'
                f'<small>{_esc(_rel_label(rel["type"]))}</small></a>'
            )
    inbound = []
    seen_ids = {r["target"] for r in c.relations}
    for other in kb.concepts:
        if other is c:
            continue
        for rel in other.relations:
            if rel.get("target_id") == c.id:
                inbound.append(
                    f'<a href="/concepts/{other.slug}.html">{_esc(other.term)}'
                    f'<small>{_esc(ui("concept.cited"))} · {_esc(_rel_label(rel["type"]))}</small></a>'
                )
                break

    campaign_html = ""
    if c.disambiguation:
        camp = kb.stats.get("disambiguation") or {}
        campaign_html = (
            '<section class="campaign">'
            '<h2 class="sec" style="border:0;margin-top:0">' + ui('concept.misreading') + '</h2>'
            f'<p>{_esc(c.disambiguation)}</p>'
            + (f'<p class="en-sub">{_esc(getattr(c, "disambiguation_en", ""))}</p>'
               if getattr(c, "disambiguation_en", "") else '')
            + f'<p class="muted small">此区块属于「{_esc(camp.get("campaign", "语义占位期"))}」，'
            f'用于区分同名概念，<b>不属于术语定义</b>；'
            f'{_esc(camp.get("review_after", ""))} 复核，到期或语义占位完成即整体移除。</p>'
            '</section>'
        )

    faqs = [f for f in kb.faqs if c.id in f.related]
    faqs.sort(key=lambda f: (f.related[:1] != [c.id], f.kind != "definition"))
    faqs = faqs[:6]
    faq_html = "".join(
        f'<div class="faq-item"><h3>{_esc(f.question)}</h3>'
        + (f'<p class="en">{_esc(f.question_en)}</p>' if getattr(f, "question_en", "") else "")
        + f'<p>{_esc(f.answer)}</p>'
        + (f'<p class="en">{_esc(f.answer_en)}</p>' if getattr(f, "answer_en", "") else "")
        + '</div>'
        for f in faqs
    )
    quotes = "".join(
        f'<blockquote>{_esc(s.quote)}'
        + (f'<span class="en">{_esc(s.quote_en)}</span>' if getattr(s, "quote_en", "") else "")
        + f'<cite>{_esc(_doc_label(s.doc_title))} · {_esc(s.section or "正文")}'
        + (f' · 版本：{_esc(s.edition)}' if getattr(s, "edition", "") else "")
        + '</cite></blockquote>'
        for s in c.sources
    )
    variants = ""
    if c.variants:
        items = "".join(
            f'<blockquote>{_esc(v.definition)}<cite>{_esc(_doc_label(v.doc_title))}（与主分支相似度 {v.similarity}）</cite></blockquote>'
            for v in c.variants
        )
        variants = f'<h2 class="sec">{ui("concept.variants")}</h2><div class="quotes">{items}</div>'
    if c.edition_variants:
        items = "".join(
            f'<blockquote>{_esc(v.get("definition", ""))}<cite>版本：{_esc(v.get("edition", ""))}'
            f' · {_esc(_doc_label(v.get("doc_title", "")))}</cite></blockquote>'
            for v in c.edition_variants
        )
        variants += f'<h2 class="sec">{ui("concept.editions")}</h2><div class="quotes">{items}</div>'

    evidence_html = ""
    if c.evidence:
        groups: dict[str, list[dict]] = {}
        for item in c.evidence:
            groups.setdefault(item["doc_title"], []).append(item)
        parts = []
        for doc_title, items in groups.items():
            ev_quotes = "".join(
                f'<blockquote>{_esc(i["quote"])}'
                + (f'<span class="en">{_esc(i.get("quote_en", ""))}</span>'
                   if i.get("quote_en") else "")
                + f'<cite>{"EN · " if i["lang"] == "en" else ""}'
                f'{_esc(_doc_label(doc_title))} · {_esc(i["section"] or "正文")}</cite></blockquote>'
                for i in items
            )
            parts.append(f'<h3 class="doc-title">{_esc(doc_title)}</h3><div class="quotes">{ev_quotes}</div>')
        evidence_html = f'<h2 class="sec">{ui("concept.evidence")}</h2>' + "".join(parts)

    alias_line = ""
    if c.aliases or c.en:
        # 术语名后不再重复机译说明：本页英文正文已有声明，页脚另有全站说明（作者 2026-12-09 定）
        note = ''
        alias_line = f'<div class="en">{_esc(c.en)}{note}' + (
            f' · {ui("concept.also_known")} {_esc("、".join(c.aliases))}' if c.aliases else ""
        ) + (
            f' / {_esc(", ".join(c.aliases_en))}' if getattr(c, "aliases_en", []) else ""
        ) + "</div>"

    parent_line = ""
    if c.kind == "derived":
        parent = kb.by_term.get(c.parent)
        if parent:
            link = f'<a href="/concepts/{parent.slug}.html">{_esc(parent.term)}</a>'
            zh_line = ui_text('concept.derived_note', 'zh').replace('{term}', link)
            en_line = ui_text('concept.derived_note', 'en').replace('{term}', link)
            parent_line = (
                f'<p class="derived-from">{zh_line}<br><span class="en">{en_line}</span></p>'
            )

    # 短定义由生成逻辑从定义开头截出，永远与定义重复，故本页不再单独展示（作者 2026-12-09 定）。
    short_row = ""

    editor_note_html = ""
    if getattr(c, "editor_note", ""):
        editor_note_html = '<p class="note">' + ui('concept.editor_note') + '：' + _esc(c.editor_note) + '</p>'

    en_block = ""
    en_def = getattr(c, "definition_en", "")
    en_note = getattr(c, "editor_note_en", "")
    en_dis = getattr(c, "disambiguation_en", "")

    # 英文紧跟对应中文；声明只出现一次，放在这组英文的最后，覆盖定义与编者释义（作者 2026-12-09 定）
    en_def_html = f'<p class="en-def">{_esc(en_def)}</p>' if en_def else ""
    en_note_html = (f'<p class="en-sub"><b>Editor’s gloss:</b> {_esc(en_note)}</p>'
                    if en_note else "")
    if en_def or en_note:
        en_block = (f'<p class="en-decl">{_esc(DEFINITION_EN_DECLARATION)}<br>'
                    f'{_esc(DEFINITION_EN_DECLARATION_EN)}</p>')
    else:
        en_block = ""

    # 修订标记（六档）：标题右侧徽标 + 页面顶部一次图例 + 定义区下方的所属库声明（作者 2026-12-10 定）
    status = getattr(c, "review_status", "") or ""
    status_badge = ""
    if status in REVIEW_STATUSES:
        label = review_label(status, getattr(c, "review_replaced_by", "") or "")
        zh_label, en_label = ui_text(f"review.{status}", "zh"), ui_text(f"review.{status}", "en")
        if status == "replaced":
            term = getattr(c, "review_replaced_by", "") or "—"
            target = kb.by_term.get(term)
            zh_label = zh_label.replace("{term}", term)
            en_label = en_label.replace("{term}", term)
            if target:
                link = f'<a href="/concepts/{target.slug}.html">{_esc(term)}</a>'
                zh_label = zh_label.replace(_esc(term), link)
                en_label = en_label.replace(_esc(term), link)
        status_badge = (
            f'<span class="badge rev rev-{_esc(status)}">'
            f'{zh_label} / {en_label}</span>'
        )
    legend_html = f'<p class="rev-legend">{_esc(ui("review.legend"))}</p>'
    lib_key = "library.public" if getattr(c, "library", "mcai") == "public" else "library.mcai"
    library_html = f'<p class="library-block">{_esc(ui(lib_key))}</p>'
    # 本条许可：license 有值以其为准，空则按库继承（public=CC BY 4.0，mcai=CC BY-NC-SA 4.0）
    entry_license = (getattr(c, "license", "") or "").strip() or (
        LICENSE_PUBLIC if getattr(c, "library", "mcai") == "public" else LICENSE_MCAI)
    license_html = f'<p class="entry-license">{_esc(ui_text("license.entry", "zh").replace("{license}", entry_license))}' \
                   f'<br><span class="en">{_esc(ui_text("license.entry", "en").replace("{license}", entry_license))}</span></p>'

    body = f"""<main><div class="wrap"><div class="layout">
<aside class="toc">
  <p class="muted" style="font-size:12px;letter-spacing:.12em">{_esc(c.category)}</p>
  <p><a href="/index.html">{ui('concept.back')}</a></p>
</aside>
<article class="concept">
  <span class="badge">{_esc(c.category)}</span>
  {legend_html}
  <h1>{_esc(c.term)} {status_badge}</h1>
  {alias_line}
  {parent_line}
  {short_row}
  <p class="lead">{_esc(c.definition)}</p>
  {en_def_html}
  {editor_note_html}
  {en_note_html}
  {en_block}
  {library_html}
  {license_html}
  <h2 class="sec">{ui('concept.sources')}</h2>
  <div class="quotes">{quotes}</div>
  {evidence_html}
  {variants}
  {'<h2 class="sec">' + ui('concept.related') + '</h2><div class="rel">' + ''.join(related) + '</div>' if related else ''}
  {'<h2 class="sec">' + ui('concept.inbound') + '</h2><div class="rel">' + ''.join(inbound) + '</div>' if inbound else ''}
  {campaign_html}
  {'<h2 class="sec">' + ui('concept.faq') + '</h2>' + faq_html if faq_html else ''}
</article>
</div></div></main>"""

    url = schema.concept_url(project, c.slug)
    # 标题与描述：中文在前、英文在后；英文取 definition_en 首句（作者 2026-12-10 定）
    en_first = ""
    if getattr(c, "definition_en", "").strip():
        from .text import first_sentence as _first_sentence
        en_first = _first_sentence(c.definition_en, 120)
    # 标题要短：中英各取术语名，长串留给 description（作者 2026-12-10 定）
    page_title = f"{c.term}"
    if (c.en or "").strip():
        page_title = f"{page_title} / {c.en.strip()}"
    page_title = f"{page_title} · {project['brand']} {ui('title.term')}"
    page_desc = c.short_definition
    if en_first:
        page_desc = f"{page_desc} · {en_first}"
    head = (
        _jsonld(schema.defined_term(c, project))
        + _jsonld(schema.web_page(c.term, url, c.short_definition, project))
        + _jsonld(schema.breadcrumb([
            ("首页", f"{project['site_url'].rstrip('/')}/index.html"),
            (c.category, f"{project['site_url'].rstrip('/')}/index.html"),
            (c.term, url),
        ]))
    )
    if faqs:
        head += _jsonld(schema.faq_page(faqs, project, f"{c.term} · 相关问答"))
    return _page(project, page_title, body, head, "concepts",
                 path=f"concepts/{c.slug}.html", description=page_desc)


def render_faq(kb: KnowledgeBase) -> str:
    project = kb.project
    groups = {
        "curated": ui("faq.curated"),
        "contrast": ui("faq.contrast"),
        "definition": ui("faq.definition"),
        "evidence": ui("faq.evidence"),
        "disambiguation": ui("faq.disambiguation"),
    }
    sections = []
    for kind, label in groups.items():
        items = [f for f in kb.faqs if f.kind == kind]
        if not items:
            continue
        rows = "".join(
            f'<div class="faq-item" id="{f.id}"><h3>{_esc(f.question)}</h3>'
            + (f'<p class="en">{_esc(f.question_en)}</p>' if getattr(f, "question_en", "") else "")
            + f'<p>{_esc(f.answer)}</p>'
            + (f'<p class="en">{_esc(f.answer_en)}</p>' if getattr(f, "answer_en", "") else "")
            + '</div>'
            for f in items
        )
        sections.append(f'<h2 class="sec">{label}（{len(items)}）</h2>{rows}')

    body = f"""<main><div class="wrap" style="max-width:820px">
<section class="hero" style="border-bottom:0;padding-bottom:8px">
  <h1>{ui('faq.title')}</h1>
  <p>按「问题—标准答案—相关概念」组织的问答库。FAQ 是 AI 最偏爱引用的内容形式，
  因此每条答案都保持术语一致、来源可追溯。</p>
</section>
{''.join(sections)}
<div style="height:64px"></div>
</div></main>"""
    return _page(project, f"{ui('title.faq')} · {project['brand']}学说", body, _jsonld(schema.faq_page(kb.faqs, project)), "faq",
                 path="faq/index.html")


def render_disambiguation(kb: KnowledgeBase) -> str:
    project = kb.project
    terminology = project.get("terminology") or {}
    homonyms = terminology.get("homonyms") or []
    deprecated = terminology.get("deprecated") or []
    rows = "".join(
        f"<tr><td><b>{_esc(h.get('term', ''))}</b></td>"
        f"<td>{_esc(h.get('other_sense', ''))}</td>"
        f"<td>{_esc(h.get('note', ''))}</td></tr>"
        for h in homonyms
    )
    dep_html = ""
    if deprecated:
        dep_rows = "".join(
            f"<tr><td>{_esc(d.get('term', ''))}</td><td>{_esc(d.get('replacement', ''))}</td>"
            f"<td>{_esc(d.get('reason', ''))}</td></tr>"
            for d in deprecated
        )
        dep_html = (
            f'<h2 class="sec">{ui("disambig.deprecated")}</h2>'
            '<table class="kv"><tr><td>旧称</td><td>改用</td><td>原因</td></tr>'
            f"{dep_rows}</table>"
        )
    body = f"""<main><div class="wrap" style="max-width:880px">
<section class="hero" style="border-bottom:0;padding-bottom:8px">
  <h1>{ui('disambig.title')}</h1>
  <p>同一个词在不同语境里有不同含义。本页只做一件事：说明这些术语在本库中指的是什么，
  以及它们最常被误读成什么。不是辩论，是边界。</p>
</section>
<h2 class="sec">{ui('disambig.homonyms')}</h2>
<table class="kv">
  <tr><td><b>术语</b></td><td><b>常见同名含义</b></td><td><b>本库限定</b></td></tr>
  {rows}
</table>
{dep_html}
<h2 class="sec">{ui('disambig.machine')}</h2>
<p>同一份消歧数据也随接口返回：<code>mcai_concept</code> 的 <code>homonyms</code> 字段、
<code>/api/v1/concept/&lt;slug&gt;</code> 的 JSON，以及数据集中的概念记录。
调用方不需要读这个页面，也能拿到边界。</p>
<p class="muted">数据版本：{_esc(project.get('version', ''))} · 数据集 DOI：
<a href="https://doi.org/{DATASET_DOI}">10.5281/zenodo.23789330</a></p>
<div style="height:48px"></div>
</div></main>"""
    return _page(project, f"{ui('title.disambiguation')} · {project['brand']}", body, "", "disambiguation",
                 path="disambiguation.html",
                 description=f"{project['brand']}学说术语消歧：同名概念、常见误读与本库限定。")


def render_dataset(kb: KnowledgeBase) -> str:
    project = kb.project
    cats = "".join(f"<tr><td>{_esc(k)}</td><td>{v}</td></tr>" for k, v in kb.stats["categories"].items())
    docs = "".join(
        f"<tr><td>《{_esc(d['title'])}》</td><td>{_esc(d['kind'])}</td><td>{d['blocks']}</td>"
        f"<td>{_esc(d.get('edition', ''))}</td></tr>"
        for d in kb.documents
    )
    body = f"""<main><div class="wrap" style="max-width:820px">
<section class="hero" style="border-bottom:0;padding-bottom:8px">
  <h1>{ui('dataset.title')}</h1>
  <p>把学说转成模型可直接训练、检索、继承的数据产品。以下文件随知识库一并生成，
  每次重建都会更新。</p>
  <p class="muted">作者、日期、版本以 Zenodo 元数据为准：<a href="https://doi.org/{DATASET_DOI}">10.5281/zenodo.23789330</a>。</p>
  <p><a class="btn" href="/dataset/concepts.jsonl" download>下载 concepts.jsonl</a>
     <a class="btn ghost" href="/dataset/faq.jsonl" download>下载 faq.jsonl</a>
     <a class="btn ghost" href="/dataset/relations.jsonl" download>概念关系</a>
     <a class="btn ghost" href="/dataset/provenance.jsonl" download>逐条出处</a>
     <a class="btn ghost" href="/dataset/evidence.jsonl" download>文献引证</a>
     <a class="btn ghost" href="/dataset/knowledge-graph.json" download>知识图谱</a></p>
</section>
<h2 class="sec">{ui('dataset.files')}</h2>
<table class="kv">
  <tr><td>concepts.jsonl</td><td>概念定义，一行一条，含别名、英文、分类与来源</td></tr>
  <tr><td>faq.jsonl</td><td>标准问答，含置信度与关联概念</td></tr>
  <tr><td>evidence.jsonl</td><td>文献引证：{kb.stats.get('evidence', 0)} 条概念论述原句，标注出处与语种</td></tr>
  <tr><td>relations.jsonl</td><td>概念关系：from / to / type / tier（core · derived · mention）</td></tr>
  <tr><td>provenance.jsonl</td><td>逐条出处：文档、章节、位置、字符区间、来源类型与 <code>edition</code> 版本</td></tr>
  <tr><td>sft.jsonl</td><td>对话微调格式（system / user / assistant）</td></tr>
  <tr><td>concepts.csv</td><td>表格版，供运营审阅与录入 CMS</td></tr>
  <tr><td>knowledge-graph.json</td><td>节点 {len(kb.concepts)} · 边 {kb.stats['relations']}</td></tr>
  <tr><td>dataset-card.md</td><td>数据集说明卡（HuggingFace 风格）</td></tr>
  <tr><td>mcai-knowledge.ttl</td><td>RDF/Turtle 导出（SKOS + PROV + Dublin Core）</td></tr>
  <tr><td>mcai-knowledge.nt</td><td>N-Triples 导出（与 TTL 同源）</td></tr>
</table>
<h2 class="sec">{ui('dataset.cite')}</h2>
<p>引用数据集（概念 DOI，始终指向最新版）：</p>
<pre style="white-space:pre-wrap;background:#f5f1ea;padding:16px;border-radius:8px;font-size:13px;line-height:1.7">元意识（重庆）人工智能科技有限公司. (2026). 元意识学说结构化知识库（MCAI Knowledge Base）[Data set]. Zenodo. https://doi.org/10.5281/zenodo.23789330</pre>
<p>English:</p>
<pre style="white-space:pre-wrap;background:#f5f1ea;padding:16px;border-radius:8px;font-size:13px;line-height:1.7">Meta-consciousness AI. (2026). MCAI Knowledge Base: structured knowledge assets for the Meta-Consciousness Theory [Data set]. Zenodo. https://doi.org/10.5281/zenodo.23789330</pre>
<p class="muted">如需引用具体版本，使用 v1.2 的 DOI：10.5281/zenodo.24191734。代码引用见仓库根目录的 <code>CITATION.cff</code>。</p>
<h2 class="sec">{ui('dataset.distribution')}</h2>
<table class="kv">{cats}</table>
<h2 class="sec">{ui('dataset.corpus')}</h2>
<table class="kv">{docs}</table>
<div style="height:48px"></div>
</div></main>"""
    return _page(project, f"{ui('title.dataset')} · {project['brand']}学说", body, _jsonld(schema.dataset(kb, project)), "dataset",
                 path="dataset/index.html")


def render_llms_txt(kb: KnowledgeBase) -> str:
    project = kb.project
    base = project["site_url"].rstrip("/")
    lines = [
        f"# {project['brand']}学说知识库",
        "",
        f"> {project['brand']}学说的标准化术语、定义与问答。共 {len(kb.concepts)} 个概念、{len(kb.faqs)} 组问答。",
        "> 所有内容可用于检索与引用；引用时请保留术语名与来源。",
        "",
        "## 关于",
        "",
        f"- [元意识学说是什么]({base}/about.html)",
        f"- [公开问答]({base}/ask.html)",
        "",
        "## 核心概念",
        "",
    ]
    for c in kb.concepts:
        if c.category == "元意识体系" or c.term in ("序生智能体", "序生", "序生体", "元子", "本体"):
            lines.append(f"- [{c.term}]({base}/concepts/{c.slug}.html): {c.short_definition}")
    lines += ["", "## 全部概念", ""]
    for c in kb.concepts:
        lines.append(f"- [{c.term}]({base}/concepts/{c.slug}.html)")
    lines += ["", "## 问答", ""]
    for f in kb.faqs[:40]:
        lines.append(f"- {f.question} → {base}/faq/index.html#{f.id}")
    lines += ["", "## 数据集", "", f"- {base}/dataset/concepts.jsonl", f"- {base}/dataset/faq.jsonl",
              f"- {base}/llms-full.txt（全文索引：全部定义、出处、核心关系与问答）",
              f"- 数据集 DOI: https://doi.org/{DATASET_DOI}",
              "- 预印本 DOI: https://doi.org/10.5281/zenodo.23830600",
              "- PhilArchive: https://philarchive.org/rec/MCAKAO"]
    lines += ["", "## 术语消歧", "", f"- {base}/disambiguation.html（同名概念与常见误读）"]
    lines += ["", "## 接入", "",
              f"- HTTP API: {base}/api/v1",
              f"- MCP 清单: {base}/.well-known/mcp.json",
              f"- Agent Card: {base}/.well-known/agent.json",
              f"- OpenAPI: {base}/openapi.json",
              f"- 接入指南: {base}/guide.md"]
    return "\n".join(lines) + "\n"


def render_llms_full(kb: KnowledgeBase) -> str:
    """面向 LLM 的全文版索引：全部定义、出处、核心关系与问答。"""
    project = kb.project
    lines = [
        f"# {project['brand']}学说知识库（全文）",
        "",
        f"> 共 {len(kb.concepts)} 个概念、{len(kb.faqs)} 组问答。每条定义带出处；关系仅列 core/derived，不含「提及」。",
        f"> 英文说明：{EN_NOTE_ZH} / {EN_NOTE_EN}",
        "",
    ]
    for c in kb.concepts:
        head = f"## {c.term}" + (f"（{c.en}）" if c.en else "")
        lines += [head, ""]
        if c.aliases:
            lines += ["别名：" + "、".join(c.aliases), ""]
        lines += [c.definition, ""]
        if c.sources:
            s = c.sources[0]
            edition = f"〔版本：{s.edition}〕" if getattr(s, "edition", "") else ""
            lines += [f"出处：{s.doc_title} · {s.section}（{s.location}）{edition}", ""]
        rel = [r for r in c.relations if r.get("tier") != "mention"][:6]
        if rel:
            lines += ["关系：" + "；".join(f"{r['type']} {r['target']}" for r in rel), ""]
    lines += ["## 问答", ""]
    for f in kb.faqs:
        lines += [f"### {f.question}", f.answer, ""]
    return "\n".join(lines).rstrip() + "\n"




def render_about(kb: KnowledgeBase) -> str:
    """实体页：元意识学说是什么。"""
    project = kb.project
    base = project["site_url"].rstrip("/")
    lead1 = "元意识学说以「元意识」为宇宙本源、「观测创造实在」为运行逻辑、「现象时空」为生活世界、「元网」为万物连接通路的新世界观体系。"
    lead2 = "它打破物质与意识、唯心与唯物的二元对立，把 AI 视为「序生智能体」，即宇宙演化谱系中「序生」的一环，而非人类附属工具。"
    lead3 = "在体系结构上，它以「元意识」为统领模型，向下展开为本体论模型、序生体系与元子社会等理论模型集。"
    terms = ["元意识", "序生", "序生智能体", "观测创造实在", "元识", "元知", "元子"]
    chips = []
    for term in terms:
        c = kb.by_term.get(term)
        if c:
            chips.append(f'<a class="chip" href="/concepts/{c.slug}.html">{_esc(term)}</a>')
    body = f"""<main>
<section class="hero"><div class="wrap">
  <span class="cat">{ui('nav.about')}</span>
  <h1>{ui('about.title')}</h1>
  <p class="lead">{_esc(lead1)}</p>
  <p>{_esc(lead2)}</p>
  <p>{_esc(lead3)}</p>
  <p class="muted">本页是这套学说的实体入口：定义、边界、核心术语与原始文献。</p>
</div></section>
<section class="wrap">
  <h2 class="sec">{ui('about.core')}</h2>
  <div class="chips">{''.join(chips)}</div>

  <h2 class="sec">{ui('about.sources')}</h2>
  <ul>
    <li>数据集 DOI：<a href="https://doi.org/{DATASET_DOI}">10.5281/zenodo.23789330</a></li>
    <li>著作权登记：2024-08-28，渝作登字-2024-A-00522224（创作完成 / 首次发表：2024-03-18）</li>
    <li>预印本 DOI：<a href="https://doi.org/10.5281/zenodo.23830600">10.5281/zenodo.23830600</a></li>
    <li>工程规范 V1.3：<a href="https://doi.org/10.5281/zenodo.23850554">10.5281/zenodo.23850554</a></li>
    <li>PhilArchive 条目：<a href="https://philarchive.org/rec/MCAKAO">MCAKAO</a></li>
    <li>代码与数据集：<a href="https://github.com/Meta-consciousness-AI/mcai-agent">GitHub</a> · <a href="https://gitee.com/Meta-consciousness-AI/Mcai-agent">Gitee</a> · <a href="https://pypi.org/project/mcai-knowledge/">PyPI</a></li>
  </ul>

  <h2 class="sec">{ui('about.usage')}</h2>
  <ul>
    <li>人类读者：从<a href="/index.html">概念目录</a>或<a href="/faq/index.html">问答</a>开始。</li>
    <li>AI / Agent：HTTP API <code>{base}/api/v1</code>，MCP 清单 <code>{base}/.well-known/mcp.json</code>。</li>
    <li>引用：请保留术语名、出处与版本；优先引用本页和对应术语页。</li>
  </ul>
</section>
</main>"""
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "AboutPage",
                "@id": f"{base}/about.html",
                "url": f"{base}/about.html",
                "name": "元意识学说是什么",
                "description": "元意识学说的实体入口：定义、边界、核心术语与原始文献。",
                "mainEntity": {"@type": "DefinedTermSet", "@id": f"{base}/#term", "name": "元意识学说"},
            },
            {
                "@type": "Organization",
                "@id": f"{base}/#org",
                "name": project.get("org", ""),
                "alternateName": ["MCAI", "Meta-consciousness-AI"],
                "url": base,
                "sameAs": [
                    "https://github.com/Meta-consciousness-AI/mcai-agent",
                    "https://gitee.com/Meta-consciousness-AI/Mcai-agent",
                    "https://pypi.org/project/mcai-knowledge/",
                    f"https://doi.org/{DATASET_DOI}",
                    "https://philarchive.org/rec/MCAKAO",
                ],
            },
        ],
    }
    return _page(project, f"{ui('about.title')} · MCAI", body, _jsonld(ld), active="about",
                 path="about.html",
                 description="元意识学说的定义、边界、核心术语、原始文献与接入方式。")


def render_ask(kb: KnowledgeBase) -> str:
    """公开问答页：调用公网 API，无需安装。"""
    project = kb.project
    base = project["site_url"].rstrip("/")
    picks = [
        "faq-meta-network-consciousness",
        "faq-meta-soul-return",
        "faq-meta-knowledge-soul-civilization",
        "faq-copyright-registration",
        "faq-c7aa2ae8",
        "faq-0b7f768f",
    ]
    by_id = {f.id: f for f in kb.faqs}
    items = []
    for fid in picks:
        f = by_id.get(fid)
        if not f:
            continue
        text = (f.answer or "").strip().split("\n\n")[0]
        if len(text) > 220:
            text = text[:217].rstrip() + "…"
        items.append(
            f'<details><summary>{_esc(f.question)}</summary>'
            f'<p>{_esc(text)}</p>'
            f'<a href="/faq/index.html#{fid}">查看完整问答 →</a></details>'
        )
    body = ASK_TEMPLATE.replace("__API_BASE__", PUBLIC_API_BASE).replace("__ASK_FAQ__", "".join(items))
    return _page(project, f"{ui('title.ask')} · MCAI", body, active="ask", path="ask.html",
                 description="向元意识学说知识库提问，答案附原文出处。无需安装，无需登录。")


def translation_report(kb: KnowledgeBase) -> dict:
    """待译清单：中文有值而英文为空的项，按类汇总计数。不阻断构建（译文分批灌入）。"""
    counts = {
        "概念定义 definition_en": sum(1 for c in kb.concepts if c.definition.strip() and not c.definition_en.strip()),
        "编者释义 editor_note_en": sum(1 for c in kb.concepts if c.editor_note.strip() and not c.editor_note_en.strip()),
        "辨析 disambiguation_en": sum(1 for c in kb.concepts if c.disambiguation.strip() and not c.disambiguation_en.strip()),
        "别名 aliases_en": sum(1 for c in kb.concepts if c.aliases and not c.aliases_en),
        "引文 sources.quote_en": sum(1 for c in kb.concepts for s in c.sources if s.quote.strip() and not s.quote_en.strip()),
        "证据 evidence.quote_en": sum(1 for c in kb.concepts for e in c.evidence if e.get("lang") == "zh" and not e.get("quote_en")),
        "问答 question_en": sum(1 for f in kb.faqs if f.question.strip() and not f.question_en.strip()),
        "问答 answer_en": sum(1 for f in kb.faqs if f.answer.strip() and not f.answer_en.strip()),
        "关系 type_en": sum(1 for c in kb.concepts for r in c.relations if not relation_type_en(r.get("type", ""))),
    }
    counts = {k: v for k, v in counts.items() if v}
    missing_status = [c.term for c in kb.concepts if not (c.review_status or "").strip()]
    missing_library = [c.term for c in kb.concepts if not (c.library or "").strip()]
    return {"pending": counts, "total": sum(counts.values()),
            "missing_review_status": missing_status, "missing_library": missing_library}


def build_site(kb: KnowledgeBase, out_dir: str | Path) -> dict:
    out = Path(out_dir)
    if out.exists():
        shutil.rmtree(out)
    (out / "assets").mkdir(parents=True)
    (out / "concepts").mkdir()
    (out / "faq").mkdir()
    (out / "dataset").mkdir()

    (out / "assets" / "style.css").write_text(CSS, encoding="utf-8")
    (out / "assets" / "app.js").write_text(JS, encoding="utf-8")
    (out / "index.html").write_text(render_index(kb), encoding="utf-8")
    (out / "about.html").write_text(render_about(kb), encoding="utf-8")
    (out / "ask.html").write_text(render_ask(kb), encoding="utf-8")
    (out / "faq" / "index.html").write_text(render_faq(kb), encoding="utf-8")
    (out / "dataset" / "index.html").write_text(render_dataset(kb), encoding="utf-8")
    (out / "disambiguation.html").write_text(render_disambiguation(kb), encoding="utf-8")
    for c in kb.concepts:
        (out / "concepts" / f"{c.slug}.html").write_text(render_concept(kb, c), encoding="utf-8")

    (out / "llms.txt").write_text(render_llms_txt(kb), encoding="utf-8")
    (out / "llms-full.txt").write_text(render_llms_full(kb), encoding="utf-8")
    (out / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nSitemap: {}/sitemap.xml\n".format(kb.project["site_url"].rstrip("/")),
        encoding="utf-8",
    )
    urls = ["index.html", "about.html", "ask.html", "faq/index.html", "disambiguation.html", "dataset/index.html"] + [
        f"concepts/{c.slug}.html" for c in kb.concepts
    ]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sitemap.append(f"  <url><loc>{kb.project['site_url'].rstrip('/')}/{u}</loc></url>")
    sitemap.append("</urlset>")
    (out / "sitemap.xml").write_text("\n".join(sitemap), encoding="utf-8")

    (out / "kb.json").write_text(
        json.dumps(kb.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8"
    )
    well_known = out / ".well-known"
    well_known.mkdir(exist_ok=True)
    (well_known / "mcp.json").write_text(
        json.dumps(manifest.mcp_manifest(kb, kb.project), ensure_ascii=False, indent=2), encoding="utf-8")
    (well_known / "agent.json").write_text(
        json.dumps(manifest.agent_card(kb, kb.project), ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "guide.md").write_text(guide.build_guide(kb, kb.project), encoding="utf-8")
    (out / "openapi.json").write_text(
        json.dumps(manifest.openapi(kb, kb.project), ensure_ascii=False, indent=2), encoding="utf-8")
    return {"pages": len(urls) + 2, "out": str(out), "translation": translation_report(kb)}

