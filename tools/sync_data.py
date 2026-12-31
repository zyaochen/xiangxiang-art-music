#!/usr/bin/env python3
"""Sync data/arts.json + data/media_manifest.json into 13 book/*.md chapters and playground/data.js."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from arts_depth import (
    CHAPTER_INTRO_EXTRAS,
    enrich_crafts,
    render_ch01_art_guide,
)
from arts_enrich import template_enrichment

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
BOOK_DIR = ROOT / "book"
PG_DIR = ROOT / "playground"


def _card_rel(prefix: str, item_id: str) -> str:
    """Prefer upgraded watercolor WebP when present, else fall back to SVG."""
    webp = BOOK_DIR / "assets" / "cards" / f"{prefix}-{item_id}.webp"
    ext = "webp" if webp.is_file() else "svg"
    return f"assets/cards/{prefix}-{item_id}.{ext}"


CHAPTER_SPEC = [
    (
        "02-west-figures.md",
        "ARTM-02",
        "世界名画馆",
        "西洋人物画：巴黎的微笑与珍珠耳环",
        "painting",
        {"西洋人物", "西洋趣味"},
        "05-spot-five-differences.svg",
    ),
    (
        "03-west-landscapes.md",
        "ARTM-03",
        "世界名画馆",
        "西洋风景与印象派：莫奈睡莲与梵高星空",
        "painting",
        {"西洋风景"},
        "01-color-mixing-wheel.svg",
    ),
    (
        "04-west-still-life.md",
        "ARTM-04",
        "世界名画馆",
        "西洋静物、花卉与自然几何：向日葵与三原色",
        "painting",
        {"西洋花卉", "西洋静物", "西洋几何", "西洋动物"},
        "06-painting-color-palette.svg",
    ),
    (
        "05-japan-ukiyoe.md",
        "ARTM-05",
        "世界名画馆",
        "日本浮世绘：葛饰北斋的大浪与猫咪版画",
        "painting",
        {"东洋浮世绘"},
        "03-east-west-gallery.svg",
    ),
    (
        "06-china-ink.md",
        "ARTM-06",
        "世界名画馆",
        "中国名画长卷与童戏：千里江山、清明上河与秋庭戏婴",
        "painting",
        {"中国宫廷", "中国水墨", "中国工笔", "中国画人物", "中国画山水", "中国画城市"},
        "03-east-west-gallery.svg",
    ),
    (
        "07-china-fauna-flora.md",
        "ARTM-07",
        "世界名画馆",
        "中国花鸟与萌宠画：五牛、猫蝶、瑞鹤与荷花",
        "painting",
        {"中国画动物", "中国画植物", "中国画花鸟", "中国画花卉"},
        "03-east-west-gallery.svg",
    ),
    (
        "08-music-animals.md",
        "ARTM-08",
        "古典音乐馆",
        "古典乐动物园：圣-桑动物狂欢节",
        "music",
        {"动物与古典"},
        "07-classical-listening-map.svg",
    ),
    (
        "09-music-tales.md",
        "ARTM-09",
        "古典音乐馆",
        "古典乐童话与芭蕾：睡美人与胡桃夹子",
        "music",
        {"童话与芭蕾"},
        "07-classical-listening-map.svg",
    ),
    (
        "10-music-friends.md",
        "ARTM-10",
        "古典音乐馆",
        "古典乐好朋友：施特劳斯舞曲与莫扎特小夜曲",
        "music",
        {"朋友与欢乐", "建筑与宏伟"},
        "07-classical-listening-map.svg",
    ),
    (
        "11-music-quiet.md",
        "ARTM-11",
        "古典音乐馆",
        "古典乐温柔与安静：月光、萨蒂与巴赫咏叹调",
        "music",
        {"温柔与安静", "自然与四季"},
        "01-color-mixing-wheel.svg",
    ),
    (
        "12-music-instruments.md",
        "ARTM-12",
        "乐器与亲子手作",
        "乐器家族大探险 + 30 张周末亲子手作卡",
        "music",
        {"乐器大探险"},
        "02-instrument-family.svg",
    ),
]


def _clean_sister_link(raw: str, self_repo: str = "xiangxiang-art-music") -> str:
    """Drop self-referential links and fix legacy broken chapter paths."""
    if not raw:
        return ""
    fixes = {
        "/xiangxiang-encyclopedia/05-plants/": "/xiangxiang-encyclopedia/09-plants-trees-flowers/",
        "/xiangxiang-encyclopedia/08-universe/": "/xiangxiang-encyclopedia/14-space-universe/",
    }
    kept = []
    for part in raw.split("｜"):
        p = part.strip()
        if not p or f"/{self_repo}/" in p:
            continue
        for old, new in fixes.items():
            p = p.replace(old, new)
        kept.append(p)
    return " ｜ ".join(kept)


def _qa_block(qa: dict) -> str:
    opts = qa.get("options") or []
    if len(opts) != 3:
        return ""
    ans_idx = qa.get("answer", 0)
    letters = ["A", "B", "C"]
    lines = [f'\n??? tip "🎯 亲子小问答：{qa.get("q", "")}"']
    options_str = " ｜ ".join(f"{letters[i]}. {o}" for i, o in enumerate(opts))
    lines.append(f"    选项：{options_str}\n")
    correct = opts[ans_idx]
    lines.append(
        f"    **答案**：**{letters[ans_idx]}. {correct}** — {qa.get('explain', '')}"
    )
    return "\n".join(lines)


def _chapter_index_table(items: list[dict], kind: str) -> str:
    if not items:
        return ""
    if kind == "painting":
        rows = [
            f'??? info "📋 本卷名画速查表（共 {len(items)} 件，点此展开）"\n',
            "    | 编号 | 作品 | 艺术家 · 时代 | 国家 | 主色 |",
            "    |---|---|---|---|---|",
        ]
        for p in items:
            rows.append(
                f"    | {p['code']} | **{p['name']}** | {p['artist']} · {p['year_label']} | {p['country']} | {p['color_word']} |"
            )
    else:
        rows = [
            f'??? info "📋 本卷曲目速查表（共 {len(items)} 支，点此展开）"\n',
            "    | 编号 | 曲目 | 作曲家 · 时代 | 主奏乐器 / 时长 |",
            "    |---|---|---|---|",
        ]
        for t in items:
            rows.append(
                f"    | {t['code']} | **{t['name']}** | {t['composer']} · {t['year_label']} | {t['instrument']} · {t['duration_hint']} |"
            )
    return "\n".join(rows) + "\n\n---\n"


def _chapter_tail(items: list[dict], kind: str) -> str:
    if not items:
        return ""
    a, b = (items + items)[0], (items + items)[1] if len(items) > 1 else items[0]
    if kind == "painting":
        distractors = [
            x
            for x in ("拉斐尔", "米开朗基罗", "波提切利", "莫奈")
            if x not in a["artist"]
        ][:2]
        qa1 = {
            "q": f"《{a['name']}》是哪位艺术家的作品？",
            "options": [a["artist"], *distractors],
            "answer": 0,
            "explain": f"答对啦！《{a['name']}》是 {a['artist']} 在 {a['year_label']}创作的。",
        }
        qa2 = {
            "q": f"《{b['name']}》来自哪个国家/地区？",
            "options": [b["country"], "南极洲", "北冰洋"],
            "answer": 0,
            "explain": f"答对啦！《{b['name']}》来自 {b['country']}。",
        }
    else:
        distractors = [x for x in ("黄自", "冼星海", "肖邦") if x not in a["composer"]][
            :2
        ]
        qa1 = {
            "q": f"《{a['name']}》的作曲家是谁？",
            "options": [a["composer"], *distractors],
            "answer": 0,
            "explain": f"答对啦！《{a['name']}》是 {a['composer']} 所写。",
        }
        qa2 = {
            "q": f"《{b['name']}》的主奏乐器 / 配置是什么？",
            "options": [b["instrument"], "三角铁独奏", "口哨"],
            "answer": 0,
            "explain": f"答对啦！《{b['name']}》以「{b['instrument']}」为主。",
        }
    return (
        "---\n\n"
        "## 🌙 章末睡前 3 分钟\n\n"
        + _qa_block(qa1).replace('??? tip "🎯 亲子小问答', '??? tip "🎯 章末亲子问答 1')
        + "\n\n"
        + _qa_block(qa2).replace('??? tip "🎯 亲子小问答', '??? tip "🎯 章末亲子问答 2')
        + "\n\n### 安静读 1 分钟\n\n"
        "合上书，爸爸妈妈与孩子各自闭上眼睛 20 秒——回想今天最打动的一件作品，"
        "用一句话告诉对方「为什么它被记住了」。"
    )


def render_painting_card(
    p: dict, m: dict, items_by_id: dict[str, dict] | None = None
) -> str:
    author = m.get("author", "Wikimedia Commons")
    lic = m.get("license", "Public Domain")
    en = template_enrichment(p)
    looks = en.get("lookalikes") or []
    if looks and items_by_id:
        names = [
            items_by_id.get(x, {}).get("name", x) for x in looks if x in items_by_id
        ]
        looks_str = (
            "、".join(f"《{n}》" for n in names) if names else "（本卷内对照待补全）"
        )
    else:
        looks_str = "（本卷内对照待补全）"

    ext_lines = [
        f"- **🌏 创作现场**：{en['habitat']}",
        f"- **📜 时代背景**：{en['era_background']}",
        f"- **✨ 哇！冷知识**：{p['fun_fact']}",
        "- **🔍 放大镜 3 个特征**：",
        *[f"    - {x}" for x in en.get("magnifier_3", [])],
        f"- **🎵 诗与艺术警句**：{en['poem_or_song']}",
        f"- **👀 同款流派对照**：{looks_str}",
    ]
    sister = _clean_sister_link(en.get("sister_link", ""))
    if sister:
        ext_lines.append(f"- **📚 姐妹馆互链**：{sister}")
    ext_lines.append(f"- *图源：{author}（{lic}）*")
    ext_body = "\n".join(f"    {line}" for line in ext_lines)

    return f"""## {p["code"]} · {p["name"]}（{p["artist"]} · {p["year_label"]}）

<div class="enc-card" markdown="1">
<div class="enc-meta">
  <span class="enc-pill">{p["category"]}</span>
  <span class="enc-pill">🌍 {p["country"]}</span>
  <span class="enc-pill enc-pill-warm">🎨 {p["color_word"]}</span>
</div>

![{p["name"]} · {p["artist"]}](assets/photos/{p["id"]}.webp)

- **👶 3 岁指着看**：{p["age3"]}
- **🤔 4 岁为什么**：{p["age4"]}
- **🔬 5–6 岁小科学家**：{p["age5"]}
- **🎨 亲子手工**：{en["hands_on"]}
</div>

??? note "📖 给妈妈的延伸 · 创作背景、诗句与对照"

{ext_body}
{_qa_block(en.get("parent_qa", {}))}
"""


def render_music_card(
    track: dict, m: dict, items_by_id: dict[str, dict] | None = None
) -> str:
    author = m.get("author", "Wikimedia Commons")
    lic = m.get("license", "Open License")
    en = template_enrichment(track)
    looks = en.get("lookalikes") or []
    if looks and items_by_id:
        names = [
            items_by_id.get(x, {}).get("name", x) for x in looks if x in items_by_id
        ]
        looks_str = (
            "、".join(f"《{n}》" for n in names) if names else "（本卷内对照待补全）"
        )
    else:
        looks_str = "（本卷内对照待补全）"

    ext_lines = [
        f"- **🌏 创作现场**：{en['habitat']}",
        f"- **📜 时代背景**：{en['era_background']}",
        f"- **✨ 哇！冷知识**：{track['fun_fact']}",
        "- **🔍 放大镜 3 个特征**：",
        *[f"    - {x}" for x in en.get("magnifier_3", [])],
        f"- **🎵 乐句原文**：{en['poem_or_song']}",
        f"- **👀 同款时代对照**：{looks_str}",
    ]
    sister = _clean_sister_link(en.get("sister_link", ""))
    if sister:
        ext_lines.append(f"- **📚 姐妹馆互链**：{sister}")
    ext_lines.append(f"- *演奏/音频来源：{author}（{lic}）*")
    ext_body = "\n".join(f"    {line}" for line in ext_lines)

    return f"""## {track["code"]} · {track["name"]}（{track["composer"]} · {track["year_label"]}）

<div class="enc-card" markdown="1">
![{track["name"]}]({_card_rel("music", track["id"])})

<div class="enc-meta">
  <span class="enc-pill">{track["category"]}</span>
  <span class="enc-pill">🌍 {track["region"]}</span>
  <span class="enc-pill enc-pill-warm">🎻 {track["instrument"]}</span>
  <span class="enc-pill">⏱️ {track["duration_hint"]}</span>
</div>

<audio controls preload="none" src="assets/audio/{track["id"]}.mp3" style="width:100%"></audio>

- **👶 3 岁指着听**：{track["age3"]}
- **🤔 4 岁为什么**：{track["age4"]}
- **🔬 5–6 岁小侦探**：{track["age5"]}
- **🎨 亲子动作**：{en["hands_on"]}
</div>

??? note "📖 给妈妈的延伸 · 创作背景、乐句与对照"

{ext_body}
{_qa_block(en.get("parent_qa", {}))}
"""


def render_readme(paintings: list[dict], music: list[dict]) -> str:
    rows = [
        "| ARTM-01 | 指南 | [3–6 岁艺术启蒙是画错也没关系：家长使用全攻略](01-how-to-enjoy-art.md) | 方法论 | 三色温 + 3 分钟名画仪式 + 6 条亲子手作安全守则 |",
    ]
    for fname, code, stage, title, kind, cats, _ in CHAPTER_SPEC:
        if kind == "painting":
            cnt = sum(1 for p in paintings if p["category"] in cats)
        else:
            cnt = sum(1 for m in music if m["category"] in cats)
        rows.append(
            f"| {code} | {stage} | [{title}]({fname}) | {cnt} 件 | 公版授权 + 三层年龄口播 + 亲子小实验 |"
        )
    table = "\n".join(rows)
    return f"""# ARTM-00｜想想的名画、古典乐与亲子手作馆

> 献给**想想妈妈**和**想想**的 3–6 岁艺术与古典音乐启蒙知识库（**电子书给父母查聊画方法与手作步骤，游乐场给孩子直接听曲玩调色**）：**51 幅公版传世名画 WebP（跨越七世纪的中国工笔 / 水墨与西洋油画 / 日本浮世绘）** + **42 段开放许可古典乐 15 秒精选 MP3** + **30 张周末亲子手作卡**，配备护眼零广告的 **[想想的艺术游乐场](playground/)**（看画放大镜 · 听曲猜画 · **中班起音乐舞蹈律动** · 听声辨乐器 · 红黄蓝调色盘实验 · 手作打印中心）。

![想想的名画、古典乐与亲子手作馆全景路线](assets/svg/00-art-music-overview.svg)

!!! tip "🗺️ 本馆在「幼儿园 3 年学前规划」中的专属担当"
    - **音乐与舞蹈兴趣（中班起正式启蒙）**：42 段 15 秒古典乐电台 + 游乐场内置「中班起音乐舞蹈律动舞步卡」，先玩出乐感与身体节奏。
    - **手指力量打底（小班→大班前书写）**：30 张撕、折、剪、捏、拓印四季手作卡，把小手小肌肉练结实，为**大班练写字**打下轻松基础（**系统书法留到上小学后再学**）。
    - **看画编故事（语文表达加分）**：用「5 句聊画魔法」帮孩子把画面说成故事。

## 全书目录（13 篇 · 51 画 + 42 曲 + 30 手作）

| 编号 | 分卷 | 章节标题 | 收录 | 看点 |
|---|---|---|---:|---|
{table}

## 艺术、安全与隐私底线

- **51 幅公版名画 + 42 段古典乐全部授权清白**：取自 Wikimedia Commons 开放许可（CC0 / PD / CC BY / CC BY-SA），本地 WebP + MP3 静态打包，逐条署名见 [`CREDITS.md`](../CREDITS.md)。
- **零上传家庭隐私**：想想最喜欢哪幅画、最爱哪段旋律、完成了几张手作卡全部只存自家本机（`localStorage` + `IndexedDB`），支持一键导出完整 JSON 备份。
- **护眼舒适阅读**：支持无波点暖纸 / 暖杏护眼 / 柔和暗夜三色温、三档字号、专注阅读模式与 15 分钟温柔护眼提醒。
- **公版与开放许可声明**：本馆选取的所有画作均为作者逝世满 70 年以上的公版（Public Domain）作品，所有音频均取自开放许可录音，绝不收录任何在世艺术家的在世画作或任何仍受商业保护的演出录音。
"""


def render_ch01() -> str:
    return """# ARTM-01｜指南｜3–6 岁艺术启蒙是画错也没关系：家长使用全攻略

> 「妈妈，我画错了一笔。」「没关系，毕加索 4 岁的时候还没你画得这么好看！」——3–6 岁最好的艺术启蒙，不是教她画得像，而是让她敢于拿起画笔。

![小朋友的第一堂颜色魔法课：红黄蓝调色盘](assets/svg/01-color-mixing-wheel.svg)

## 1. 三岁、四岁、五六岁怎么用这本画册？

- **3 岁（指认与颜色）**：每天看 2 幅画，只问「这是什么颜色？」「你看到了几只小动物？」让眼睛先喜欢上画。
- **4 岁（表情与故事）**：开始问「画里的人是什么表情？」「你听这段音乐，像小兵进行曲还是大象走路？」
- **5–6 岁（风格与感受）**：能区分「梵高式闹腾」与「莫奈式安静」，知道「水墨画只留下很少的笔触却更有味道」，并懂「名画也是一位老爷爷 / 老婆婆留给我们的信」。

## 2. 三色温 + 三档字号 + 专注阅读模式（全家都舒服）

- 页面右上角的「☀️ 暖纸 / 🍑 暖杏 / 🌙 柔和暗夜」三色温比单白色更呵护双眼。
- 三档字号让 3 岁（超大字）与 6 岁（标准字）可以共读同一页。
- 进入某幅画或某首曲子后，点右上角「📖 专注」按钮会隐藏所有目录与侧边栏，只剩这一幅画、这一段音乐。
- 连续阅读 15 分钟会收到温柔护眼小提醒，陪想想走到窗边远眺 20 秒再继续。

![交响乐队的「音高兄弟」四剑客](assets/svg/02-instrument-family.svg)

## 3. 每晚 3 分钟「听一曲看一幅」小仪式

![今晚 3 分钟名画+古典乐奇妙夜](assets/svg/09-tonight-3min-routine.svg)

睡前 21 天，连续每晚：
1. **听**：15 秒古典乐，闭眼深呼吸三次
2. **看**：一幅名画，一起找 3 种颜色
3. **说**：「这幅画在说什么故事？」让孩子表演一段动作

坚持 21 天，想想会积累一座自己心里的「小小卢浮宫」。

![亲子手作的 6 条小约定](assets/svg/08-craft-safety-rules.svg)

## 4. 亲子手作 6 条安全小约定

1. **围兜兜 + 旧衣服**：穿艺术专用围裙，沾到颜料、胶水也不怕
2. **大人在旁**：4 岁以下小剪刀和大口水杯都要成人看护下使用
3. **不把材料放嘴里**：任何颜料、蜡笔、胶水、豆子都不是吃的
4. **用儿童安全剪刀**：选圆头、钝口、专为 3-6 岁设计的儿童剪
5. **一次只开一盒颜料**：避免弄乱和污染下一盒，做完再合上
6. **做完要洗漱小手**：用香皂+温水洗手才能拿起心爱的玩具
"""


def render_outputs() -> dict[Path, str]:
    arts = json.loads((DATA_DIR / "arts.json").read_text(encoding="utf-8"))
    manifest = json.loads(
        (DATA_DIR / "media_manifest.json").read_text(encoding="utf-8")
    ).get("items", {})
    paintings = arts.get("paintings", [])
    music = arts.get("music", [])
    enriched_crafts = enrich_crafts(arts.get("crafts", []))

    outputs: dict[Path, str] = {
        BOOK_DIR / "README.md": render_readme(paintings, music),
        BOOK_DIR / "01-how-to-enjoy-art.md": render_ch01_art_guide(enriched_crafts),
    }

    all_paintings_by_id = {p["id"]: p for p in paintings}
    all_music_by_id = {m["id"]: m for m in music}

    for fname, code, stage, title, kind, cats, svg_name in CHAPTER_SPEC:
        if kind == "painting":
            items = [p for p in paintings if p["category"] in cats]
            items_by_id = all_paintings_by_id
        else:
            items = [m for m in music if m["category"] in cats]
            items_by_id = all_music_by_id
        chunks = [
            f"# {code}｜{stage}｜{title}\n",
            f"![{title}](assets/svg/{svg_name})\n",
            f"> 本章收录 **{len(items)} 件作品**，全部配有开放许可、艺术家背景、3/4/5–6 岁三层口播与可一键互动的亲子小实验。\n",
        ]
        if fname in CHAPTER_INTRO_EXTRAS:
            chunks.append(CHAPTER_INTRO_EXTRAS[fname])
        chunks.append(_chapter_index_table(items, kind))
        for it in items:
            if kind == "painting":
                chunks.append(
                    render_painting_card(
                        it, manifest.get(f"painting:{it['id']}", {}), items_by_id
                    )
                )
            else:
                chunks.append(
                    render_music_card(
                        it, manifest.get(f"music:{it['id']}", {}), items_by_id
                    )
                )
        chunks.append(_chapter_tail(items, kind))
        outputs[BOOK_DIR / fname] = "\n".join(chunks)

    svg_assets = (
        [
            f"../assets/svg/{p.name}"
            for p in sorted((BOOK_DIR / "assets" / "svg").glob("*.svg"))
        ]
        + [
            f"../assets/cards/{p.name}"
            for p in sorted((BOOK_DIR / "assets" / "cards").glob("*.webp"))
        ]
        + [
            f"../assets/cards/{p.name}"
            for p in sorted((BOOK_DIR / "assets" / "cards").glob("*.svg"))
            if not (BOOK_DIR / "assets" / "cards" / f"{p.stem}.webp").is_file()
        ]
    )
    pg_paintings = []
    for p in paintings:
        m = manifest.get(f"painting:{p['id']}", {})
        en = template_enrichment(p)
        item = dict(p)
        item["photo"] = f"../assets/photos/{p['id']}.webp"
        item["credit"] = (
            f"{m.get('author', 'Wikimedia Commons')}（{m.get('license', 'Public Domain')}）"
        )
        item["source_url"] = m.get("source_url", "")
        for ek in (
            "habitat",
            "era_background",
            "poem_or_song",
            "hands_on",
            "safety_tip",
            "magnifier_3",
            "parent_qa",
            "lookalikes",
        ):
            item[ek] = en.get(ek)
        pg_paintings.append(item)

    pg_music = []
    for m in music:
        mm = manifest.get(f"music:{m['id']}", {})
        en = template_enrichment(m)
        item = dict(m)
        item["audio"] = f"../assets/audio/{m['id']}.mp3"
        item["card_svg"] = f"../{_card_rel('music', m['id'])}"
        item["credit"] = (
            f"{mm.get('author', 'Wikimedia Commons / Musopen')}（{mm.get('license', 'Open License')}）"
        )
        item["source_url"] = mm.get("source_url", "")
        for ek in (
            "habitat",
            "era_background",
            "poem_or_song",
            "hands_on",
            "safety_tip",
            "magnifier_3",
            "parent_qa",
            "lookalikes",
        ):
            item[ek] = en.get(ek)
        pg_music.append(item)

    payload = {
        "version": "3.0",
        "paintings": pg_paintings,
        "music": pg_music,
        "crafts": enriched_crafts,
        "svgAssets": svg_assets,
    }
    outputs[PG_DIR / "data.js"] = (
        "// Auto-generated from data/arts.json via tools/sync_data.py — do not hand-edit.\n"
        f"window.ARTS_DATA = {json.dumps(payload, ensure_ascii=False)};\n"
    )
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    outputs = render_outputs()
    if args.check:
        stale = [
            str(path.relative_to(ROOT))
            for path, content in outputs.items()
            if not path.exists() or path.read_text(encoding="utf-8") != content
        ]
        if stale:
            print("sync_data --check FAILED. Stale:", ", ".join(stale), file=sys.stderr)
            return 1
        print(f"OK: synced {len(outputs)} art-music files in sync.")
        return 0

    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    arts = json.loads((DATA_DIR / "arts.json").read_text(encoding="utf-8"))
    n_p = len(arts.get("paintings", []))
    n_m = len(arts.get("music", []))
    print(
        f"OK: synced {len(outputs) - 1} book chapters + playground/data.js ({n_p} paintings + {n_m} music)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
