#!/usr/bin/env python3
"""Deterministic warm-paper storybook SVG generator for 《想想的名画、古典乐与亲子手作馆》.

Produces 10 warm-paper storybook art/classical-music/craft illustrations under book/assets/svg/
with automatic text-overlap & XML validity linting.
"""

from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
SVG_DIR = ROOT / "book" / "assets" / "svg"

FONT = "'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Noto Sans CJK SC', -apple-system, sans-serif"
INK = "#2B2D3C"
MUTED = "#5D6475"

TONES = {
    "blue": ("#EFF8FF", "#1D6FA5", "#0C4A6E"),
    "green": ("#ECFDF5", "#1F6E4A", "#065F46"),
    "amber": ("#FFFBEB", "#D97706", "#78350F"),
    "coral": ("#FFF1EC", "#C85A32", "#9A3412"),
    "purple": ("#F5F3FF", "#7C4DBA", "#4C1D95"),
}


class AtlasCanvas:
    def __init__(
        self,
        fig_id: str,
        w: int = 860,
        h: int = 500,
        title: str = "",
        subtitle: str = "",
    ) -> None:
        self.fig_id = fig_id
        self.w = w
        self.h = h
        self.elems: list[str] = []
        self.text_boxes: list[tuple[float, float, float, float, str]] = []
        self.defs = [
            (
                '<linearGradient id="paperBg" x1="0" y1="0" x2="1" y2="1">'
                '<stop offset="0%" stop-color="#FFFDF8"/><stop offset="55%" stop-color="#FAF4E7"/><stop offset="100%" stop-color="#F2E9D6"/></linearGradient>'
            ),
            (
                '<radialGradient id="sunWashFine" cx="14%" cy="10%" r="62%">'
                '<stop offset="0%" stop-color="#FFF9E6" stop-opacity="0.88"/><stop offset="60%" stop-color="#FFF6DC" stop-opacity="0.22"/><stop offset="100%" stop-color="#FFF6DC" stop-opacity="0"/></radialGradient>'
            ),
            (
                '<linearGradient id="oceanWash" x1="0" y1="0" x2="0" y2="1">'
                '<stop offset="0%" stop-color="#E0F2FE"/><stop offset="100%" stop-color="#BAE6FD"/></linearGradient>'
            ),
        ]
        self.elems.append(
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="20" fill="url(#paperBg)" stroke="#D9CEB8" stroke-width="2"/>'
        )
        self.elems.append(
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="19" fill="url(#sunWashFine)"/>'
        )
        self.elems.append(
            f'<rect x="10" y="10" width="{w - 20}" height="{h - 20}" rx="14" fill="none" stroke="#E5DAC3" stroke-width="1.1" stroke-dasharray="6 4"/>'
        )
        if title:
            self.text(
                w / 2, 38, title, size=20, weight="800", fill="#4C1D95", anchor="middle"
            )
        if subtitle:
            self.text(
                w / 2,
                62,
                subtitle,
                size=12.5,
                weight="500",
                fill=MUTED,
                anchor="middle",
            )

    def raw(self, svg: str) -> None:
        self.elems.append(svg)

    def card(
        self, x: float, y: float, w: float, h: float, tone: str = "blue", rx: int = 14
    ) -> None:
        bg, bd, _ = TONES[tone]
        self.elems.append(
            f'<rect x="{x + 2.5:.1f}" y="{y + 3.5:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="#5B4666" opacity="0.09"/>'
        )
        self.elems.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
            f'fill="{bg}" stroke="{bd}" stroke-width="1.5"/>'
        )
        self.elems.append(
            f'<path d="M{x + rx:.1f},{y + 1.4:.1f} H{x + w - rx:.1f}" stroke="#FFFFFF" stroke-width="1.4" stroke-linecap="round" opacity="0.78"/>'
        )

    def pill(
        self, cx: float, cy: float, label: str, tone: str = "blue", size: float = 12
    ) -> None:
        bg, bd, fg = TONES[tone]
        est_w = sum(size * (0.98 if ord(ch) > 127 else 0.56) for ch in label) + 22
        ph = size + 12
        self.elems.append(
            f'<rect x="{cx - est_w / 2:.1f}" y="{cy - ph / 2:.1f}" width="{est_w:.1f}" height="{ph:.1f}" '
            f'rx="{ph / 2:.1f}" fill="{bg}" stroke="{bd}" stroke-width="1.4"/>'
        )
        self.text(
            cx,
            cy + size * 0.35,
            label,
            size=size,
            weight="700",
            fill=fg,
            anchor="middle",
        )

    def text(
        self,
        x: float,
        y: float,
        s: str,
        *,
        size: float = 13,
        weight: str = "500",
        fill: str = INK,
        anchor: str = "start",
        track: bool = True,
    ) -> None:
        self.elems.append(
            f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>'
        )
        if track:
            w = sum(size * (0.92 if ord(ch) > 127 else 0.52) for ch in s)
            x0 = x - w / 2 if anchor == "middle" else (x - w if anchor == "end" else x)
            self.text_boxes.append((x0, y - size * 0.85, x0 + w, y + size * 0.25, s))

    def footer(self, label: str) -> None:
        self.text(
            self.w / 2, self.h - 18, label, size=11.5, fill=MUTED, anchor="middle"
        )

    def lint(self) -> list[str]:
        errs: list[str] = []
        n = len(self.text_boxes)
        for i in range(n):
            ax0, ay0, ax1, ay1, at = self.text_boxes[i]
            if ax0 < 4 or ax1 > self.w - 4 or ay0 < 4 or ay1 > self.h - 4:
                errs.append(f"{self.fig_id}: text out of bounds '{at}'")
            for j in range(i + 1, n):
                bx0, by0, bx1, by1, bt = self.text_boxes[j]
                if ax0 + 2 < bx1 and bx0 + 2 < ax1 and ay0 + 2 < by1 and by0 + 2 < ay1:
                    errs.append(f"{self.fig_id}: overlap '{at}' <-> '{bt}'")
        return errs

    def to_svg(self) -> str:
        body = "\n  ".join(["<defs>" + "".join(self.defs) + "</defs>", *self.elems])
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
            f'width="{self.w}" height="{self.h}" role="img" aria-label="{escape(self.fig_id)}">\n'
            f"  {body}\n</svg>\n"
        )
        ET.fromstring(svg)
        return svg


def fig_00_overview() -> AtlasCanvas:
    c = AtlasCanvas(
        "00-art-music-overview",
        860,
        480,
        "想想的名画、古典乐与亲子手作馆全景路线",
        "48 幅公版名画 · 36 段古典乐 15 秒精选 · 30 张周末亲子手作卡",
    )
    rows = [
        (
            "🖼️ 名画馆",
            "48 幅全人类公版名画",
            "从梵高《星月夜》到王希孟《千里江山图》与宋徽宗《瑞鹤图》",
            "purple",
        ),
        (
            "🎵 古典乐",
            "36 段经典 15 秒选段",
            "巴赫、莫扎特、贝多芬、柴可夫斯基与维瓦尔第",
            "blue",
        ),
        (
            "✂️ 亲子手作",
            "30 张周末手作卡",
            "蜡笔、水彩、撕纸、树叶、指印与环保素材",
            "green",
        ),
        (
            "🎨 混色与乐器",
            "调色盘与乐器家族体验",
            "红黄蓝 11 种颜色的童趣碰撞 · 提琴家族 4 兄弟",
            "amber",
        ),
    ]
    for idx, (t, cap, desc, tone) in enumerate(rows):
        x = 36 + (idx % 2) * 400
        y = 96 + (idx // 2) * 148
        c.card(x, y, 384, 136, tone=tone)
        c.text(x + 18, y + 36, t, size=16, weight="800", fill=TONES[tone][2])
        c.text(x + 18, y + 62, cap, size=12, weight="600", fill=MUTED)
        c.text(x + 18, y + 94, desc[:28], size=11.5, fill=INK)
        c.text(x + 18, y + 114, desc[28:], size=11.5, fill=INK)
    c.footer("点开某一幅画、某一段旋律或某一张手作卡，就是一次最温柔的艺术启蒙")
    return c


def fig_01_color_mixer() -> AtlasCanvas:
    c = AtlasCanvas(
        "01-color-mixing-wheel",
        860,
        510,
        "小朋友的第一堂「颜色魔法课」：红黄蓝调色盘",
        "三种最基本的魔力颜色相混，就能变出世界上所有的颜色",
    )
    c.card(36, 96, 250, 250, tone="coral")
    c.text(66, 130, "红 + 黄 =", size=18, weight="800", fill="#9A3412")
    c.text(66, 168, "→ 橙", size=16, weight="800", fill="#EA580C")
    c.text(66, 204, "像太阳的余晖、小南瓜、橙汁和大雄狮！", size=12, fill=INK)
    c.card(306, 96, 250, 250, tone="amber")
    c.text(336, 130, "黄 + 蓝 =", size=18, weight="800", fill="#78350F")
    c.text(336, 168, "→ 绿", size=16, weight="800", fill="#16A34A")
    c.text(336, 204, "像春天的树叶、青蛙、豌豆和大草原！", size=12, fill=INK)
    c.card(576, 96, 250, 250, tone="blue")
    c.text(606, 130, "蓝 + 红 =", size=18, weight="800", fill="#0C4A6E")
    c.text(606, 168, "→ 紫", size=16, weight="800", fill="#7C4DBA")
    c.text(606, 204, "像薰衣草、葡萄、夜空和紫色小公主裙！", size=12, fill=INK)
    c.card(36, 372, 788, 62, tone="purple")
    c.text(
        430,
        410,
        "家庭实验：拿红黄蓝三支蜡笔画 9 个圆，混出橙绿紫——你已经画出一整个彩虹！",
        size=14,
        weight="800",
        fill="#4C1D95",
        anchor="middle",
    )
    c.footer("梵高最爱柠黄，王希孟最爱青绿石青，让想想试试自己最喜欢哪种颜色的魔法")
    return c


def fig_02_instrument_family() -> AtlasCanvas:
    c = AtlasCanvas(
        "02-instrument-family",
        860,
        510,
        "交响乐队的「音高兄弟」四剑客：最高的小提琴到中背低音提琴",
        "同样是木头、同样有 4 根弦，身材越长声音就越低",
    )
    instruments = [
        (96, "🎻 小提琴 Violin", "音最高、身材最小", "像小鸟、像儿歌开场", "blue"),
        (
            306,
            "🎻 中提琴 Viola",
            "音略低、身材中等",
            "像温柔大姐姐，略带鼻音",
            "purple",
        ),
        (
            516,
            "🎻 大提琴 Cello",
            "音很低、要抱着它坐",
            "像坐摇椅的胖大叔，最会讲故事",
            "amber",
        ),
        (
            726,
            "🎻 低音提琴 Double Bass",
            "音最低、要站起来弹",
            "像趴在地窖的恐龙，震震地板",
            "coral",
        ),
    ]
    for x, name, pitch, voice, tone in instruments[:2]:
        c.card(x - 80, 96, 158, 240, tone=tone)
        c.text(x - 64, 130, name, size=13.5, weight="800", fill=TONES[tone][2])
        c.text(x - 64, 164, pitch, size=12, fill=INK)
        c.text(x - 64, 198, voice[:14], size=11.5, fill=INK)
        c.text(x - 64, 218, voice[14:], size=11.5, fill=INK)
    for x, name, pitch, voice, tone in instruments[2:]:
        c.card(x - 138, 96, 158, 240, tone=tone)
        c.text(x - 122, 130, name, size=13.5, weight="800", fill=TONES[tone][2])
        c.text(x - 122, 164, pitch, size=12, fill=INK)
        c.text(x - 122, 198, voice[:14], size=11.5, fill=INK)
        c.text(x - 122, 218, voice[14:], size=11.5, fill=INK)
    c.card(36, 376, 788, 62, tone="green")
    c.text(
        430,
        412,
        "家庭实验：雨点游戏——用手指在餐桌上快速弹是小提琴，在地板缓慢「咚」是低音提琴！",
        size=13,
        weight="800",
        fill="#065F46",
        anchor="middle",
    )
    c.footer("本馆 M1/M2 巴赫大提琴独奏就是世界上最美的低音!")
    return c


def fig_03_east_west_gallery() -> AtlasCanvas:
    c = AtlasCanvas(
        "03-east-west-gallery",
        860,
        470,
        "东西方儿童艺术馆走廊：6 位会讲故事的大画家",
        "西方阳光下油画与东方月光下水墨都是人类最温柔的告白",
    )
    pairs = [
        (36, "🌻 梵高 (荷兰)", "向日葵", "厚涂的柠黄，亮得像小太阳", "amber"),
        (444, "🧸 苏汉臣 (北宋)", "秋庭戏婴图", "两个宋代萌娃趴圆凳玩推枣磨", "purple"),
        (
            36,
            "🌊 葛饰北斋 (日本)",
            "神奈川冲浪里",
            "九米高的巨浪和远处安静的富士山",
            "blue",
        ),
        (444, "🌸 莫奈 (法国)", "睡莲", "一池蓝绿色的光影，只有风动", "green"),
        (36, "🕊️ 宋徽宗赵佶 (北宋)", "瑞鹤图", "晴朗蓝天上飞舞的二十只白仙鹤", "coral"),
        (
            444,
            "🔴 蒙德里安 (荷兰)",
            "红黄蓝的构成",
            "只用三根线和三种颜色就造出整个宇宙",
            "amber",
        ),
    ]
    for idx, (x, artist, work, desc, tone) in enumerate(pairs):
        y = 96 + (idx // 2) * 116
        c.card(x, y, 384, 108, tone=tone)
        c.text(x + 18, y + 30, artist, size=13.5, weight="800", fill=TONES[tone][2])
        c.text(x + 18, y + 54, f"《{work}》", size=13, weight="700", fill=INK)
        c.text(x + 18, y + 82, desc, size=12, fill=MUTED)
    c.footer("让想想挽起袖子，跟这 6 位大师各学一笔")
    return c


def fig_04_craft_almanac() -> AtlasCanvas:
    c = AtlasCanvas(
        "04-craft-almanac",
        860,
        480,
        "一年的「家庭美术馆手作月历」",
        "每月一张专属大卡：春夏秋冬按季节送上轻轻的艺术",
    )
    months = [
        ("🌸 春 (3-5月)", "桃花印指画 · 蒲公英水彩 · 撕纸柳树", "green"),
        ("☀️ 夏 (6-8月)", "大海盐画 · 向日葵拼贴 · 雷声纸碗", "amber"),
        ("🍂 秋 (9-11月)", "枫叶描红 · 南瓜灯纸艺 · 麦穗拓印", "coral"),
        ("❄️ 冬 (12-2月)", "雪花撕纸 · 冰晶晕染 · 新年灯笼", "blue"),
    ]
    for idx, (m, crafts, tone) in enumerate(months):
        x = 36 + (idx % 2) * 400
        y = 96 + (idx // 2) * 138
        c.card(x, y, 384, 128, tone=tone)
        c.text(x + 18, y + 34, m, size=15, weight="800", fill=TONES[tone][2])
        c.text(x + 18, y + 68, crafts[:24], size=12.5, fill=INK)
        c.text(x + 18, y + 96, crafts[24:], size=12.5, fill=INK)
    c.card(36, 378, 788, 60, tone="purple")
    c.text(
        430,
        412,
        "一年 12 个月，每月 1 张亲子手作卡，坚持一年就积累成一本想想专属的「童年美术馆」！",
        size=13.5,
        weight="800",
        fill="#4C1D95",
        anchor="middle",
    )
    c.footer(
        "每年 12 月回头看看这一年完成的手作，会惊讶孩子的小手已经能画出多么温柔的世界"
    )
    return c


def fig_05_painting_spot5() -> AtlasCanvas:
    c = AtlasCanvas(
        "05-spot-five-differences",
        860,
        470,
        "在名画里玩「找 5 处小细节」亲子游戏",
        "本馆每幅画都放了 5 个小秘密，让想想的小眼睛变成放大镜",
    )
    puzzles = [
        ("🌻 梵高《向日葵》", "找出花瓶中 15 朵向日葵里 3 朵不一样的花头", "amber"),
        ("🌊 北斋《神奈川冲浪里》", "数一数远处能看见多少艘小小渔船？", "blue"),
        ("🕊️ 宋徽宗《瑞鹤图》", "数一数天空中飞舞和停在屋顶的仙鹤一共有几只？", "coral"),
        ("🌙 梵高《星月夜》", "数一数天空里有几颗会眨眼睛的小亮星？", "purple"),
        ("🖼️ 蒙娜丽莎", "她的左右两只眼睛里，到底藏了几个小秘密？", "green"),
    ]
    for idx, (work, hint, tone) in enumerate(puzzles):
        y = 96 + idx * 66
        c.card(36, y, 788, 56, tone=tone)
        c.text(54, y + 26, work, size=13.5, weight="800", fill=TONES[tone][2])
        c.text(54, y + 46, hint, size=12, fill=INK)
    c.footer("点开游乐场「🎧 听曲猜画」，把名画和音乐放在一起玩")
    return c


def fig_06_famous_colors() -> AtlasCanvas:
    c = AtlasCanvas(
        "06-painting-color-palette",
        860,
        470,
        "10 幅名画色卡：每幅画都藏着自己的独家颜色",
        "像吃糖一样品尝每一位大师心里的颜色，不要错把它们都一样",
    )
    palette = [
        ("梵高《向日葵》", "柠黄 + 金黄", "#F7D14A"),
        ("莫奈《睡莲》", "靛蓝 + 粉白", "#4D7CBA"),
        ("葛饰北斋《神奈川》", "普鲁士蓝 + 雪白", "#2A4E8E"),
        ("莫迪里阿尼", "蜜色 + 暗蓝", "#C9A472"),
        ("蒙德里安", "红 + 黄 + 蓝 + 黑", "#E03C31"),
        ("悲鸿《八骏图》", "墨色 + 浅灰", "#3A3A3A"),
        ("巴黎毕加索", "婴儿蓝 + 紫罗兰", "#89B4D6"),
        ("惠斯勒《天鹅》", "银灰 + 月白", "#9EA3A8"),
    ]
    for idx, (name, tone_name, hex_col) in enumerate(palette):
        col = idx % 4
        row = idx // 4
        x = 36 + col * 200
        y = 96 + row * 168
        c.card(x, y, 178, 152)
        c.raw(
            f'<rect x="{x + 12}" y="{y + 42}" width="154" height="36" rx="8" fill="{hex_col}" stroke="#2B2D3C" stroke-width="1.5"/>'
        )
        c.text(x + 90, y + 26, name, size=13, weight="800", fill=INK, anchor="middle")
        c.text(x + 90, y + 108, tone_name, size=12, fill=MUTED, anchor="middle")
    c.footer("找到最喜欢的一幅名画，孩子也会爱上这位大画家的「独家颜色」")
    return c


def fig_07_listening_ear() -> AtlasCanvas:
    c = AtlasCanvas(
        "07-classical-listening-map",
        860,
        480,
        "当耳朵变成小雷达：36 段古典乐分类大地图",
        "从活泼到温柔、从动物到星空，每一段音乐都是一张明信片",
    )
    zones = [
        ("🐰 动物与古典", "圣-桑 乌龟 ⋅ 化石 ⋅ 大象 ⋅ 天鹅 ⋅ 骆驼等", "green"),
        ("🎩 朋友与欢乐", "约翰·施特劳斯 华尔兹 ⋅ 拨弦波尔卡 ⋅ 匈牙利舞曲", "amber"),
        ("🌙 温柔与安静", "德彪西月光 ⋅ 萨蒂Gymnopédie ⋅ 巴赫G弦咏叹调", "blue"),
        ("🌲 自然与四季", "维瓦尔第 四季 ⋅ 格里格晨曲 ⋅ 莫扎特魔笛鸟笛", "coral"),
        ("🏰 童话与芭蕾", "柴可夫斯基 睡美人 ⋅ 胡桃夹子钢片琴 ⋅ 天鹅湖", "purple"),
        ("🎻 乐器大探险", "巴赫大提琴 ⋅ 竖琴魔法 ⋅ 胡梅尔小号 ⋅ 长笛", "amber"),
    ]
    for idx, (t, pieces, tone) in enumerate(zones):
        x = 36 + (idx % 2) * 400
        y = 96 + (idx // 2) * 128
        c.card(x, y, 384, 118, tone=tone)
        c.text(x + 18, y + 32, t, size=14, weight="800", fill=TONES[tone][2])
        c.text(x + 18, y + 62, pieces[:24], size=12, fill=INK)
        c.text(x + 18, y + 88, pieces[24:], size=12, fill=INK)
    c.footer("打开小喇叭或手机听 15 秒，想想会开始说「这首曲子像谁、像什么」")
    return c


def fig_08_craft_safety() -> AtlasCanvas:
    c = AtlasCanvas(
        "08-craft-safety-rules",
        860,
        480,
        "亲子手作 6 条小约定：让小手安全又干净",
        "艺术本来就是要弄脏小手，但安全和礼貌也同样重要",
    )
    rules = [
        ("1. 围兜兜 + 旧衣服", "穿艺术专用围裙，沾到颜料、胶水也不怕"),
        ("2. 大人在旁", "4 岁以下小剪刀和大口水杯都要成人看护下使用"),
        ("3. 不把材料放嘴里", "任何颜料、蜡笔、胶水、米粒、豆子都不是吃的"),
        ("4. 用儿童安全剪刀", "选择圆头、钝口、专为 3-6 岁设计的儿童剪"),
        ("5. 一次只开一盒颜料", "避免弄乱和污染下一盒，做完再合上"),
        ("6. 做完要洗漱小手", "用香皂+温水认真洗手，才按得拿起心爱的玩具"),
    ]
    for idx, (t, desc) in enumerate(rules):
        x = 36 + (idx % 2) * 400
        y = 96 + (idx // 2) * 118
        tone = ["coral", "amber", "blue", "green", "purple", "coral"][idx]
        c.card(x, y, 384, 106, tone=tone)
        c.text(x + 18, y + 30, t, size=13.5, weight="800", fill=TONES[tone][2])
        c.text(x + 18, y + 60, desc[:28], size=12, fill=INK)
        c.text(x + 18, y + 84, desc[28:], size=12, fill=INK)
    c.footer("看着孩子专注涂画、认真洗手的小小背影，就是一家人最美好的画面")
    return c


def fig_09_tonight_3min() -> AtlasCanvas:
    c = AtlasCanvas(
        "09-tonight-3min-routine",
        860,
        470,
        "今晚 3 分钟名画+古典乐奇妙夜",
        "画前 3 分钟小仪式：听一段，看一幅，发现一个新世界",
    )
    steps = [
        ("1️⃣ 第 1 分钟", "打开手机或音响，闭眼听 15 秒一段古典乐", "blue"),
        ("2️⃣ 第 2 分钟", "打开本馆的名画册，看 1 幅画，一起找 3 种颜色", "amber"),
        ("3️⃣ 第 3 分钟", "问「这幅画在说什么故事？」让孩子做动作表演", "purple"),
    ]
    for idx, (step, desc, tone) in enumerate(steps):
        y = 96 + idx * 92
        c.card(36, y, 788, 84, tone=tone)
        c.text(56, y + 30, step, size=14.5, weight="800", fill=TONES[tone][2])
        c.text(56, y + 60, desc, size=12.5, fill=INK)
    c.card(36, 396, 788, 60, tone="green")
    c.text(
        430,
        432,
        "连续 21 天，想想就积累了一座自己心里的「小小卢浮宫」！",
        size=14,
        weight="800",
        fill="#065F46",
        anchor="middle",
    )
    c.footer("睡前不是看手机，是和孩子一起 3 分钟 artistic 小仪式，全家都更温柔")
    return c


BUILDERS = [
    ("00-art-music-overview.svg", fig_00_overview),
    ("01-color-mixing-wheel.svg", fig_01_color_mixer),
    ("02-instrument-family.svg", fig_02_instrument_family),
    ("03-east-west-gallery.svg", fig_03_east_west_gallery),
    ("04-craft-almanac.svg", fig_04_craft_almanac),
    ("05-spot-five-differences.svg", fig_05_painting_spot5),
    ("06-painting-color-palette.svg", fig_06_famous_colors),
    ("07-classical-listening-map.svg", fig_07_listening_ear),
    ("08-craft-safety-rules.svg", fig_08_craft_safety),
    ("09-tonight-3min-routine.svg", fig_09_tonight_3min),
]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    SVG_DIR.mkdir(parents=True, exist_ok=True)
    all_errs: list[str] = []
    stale: list[str] = []
    for fname, fn in BUILDERS:
        canvas = fn()
        all_errs.extend(canvas.lint())
        svg = canvas.to_svg()
        dest = SVG_DIR / fname
        if args.check:
            if not dest.exists() or dest.read_text(encoding="utf-8") != svg:
                stale.append(fname)
        else:
            dest.write_text(svg, encoding="utf-8")

    from build_card_art import build_all_cards

    stale.extend(build_all_cards(check=args.check))
    if all_errs:
        for e in all_errs:
            print("SVG LINT FAIL:", e, file=sys.stderr)
        return 1
    if stale:
        print("SVG STALE:", ", ".join(stale), file=sys.stderr)
        return 1
    print(
        f"OK: {len(BUILDERS)} art-music storybook SVGs + 72 card SVGs verified with 0 lint issues."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
