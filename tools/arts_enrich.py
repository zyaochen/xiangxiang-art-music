# Depth enrichment (gold + template) for art-music v2.0.
#
# Schema per id (painting or music alike):
#   habitat: 创作现场 / 文化背景 2-3 句
#   era_background: 时代坐标 1-2 句
#   poem_or_song: 古诗 / 民谣 / 一句艺术警句（含出处）
#   hands_on: 亲子手工/亲子动作 1-2 句
#   magnifier_3: list[3]
#   parent_qa: dict
#   lookalikes: list[str] 同代/同流派对照 id
#   sister_link: 姐妹馆 markdown 链接
#
# 金牌 6 条：starry-night / sunflowers / water-lilies / schroder-house
#   / pachelbel-canon / morning-mood
# 其余派生模板：依 country+category 选择模板。

from __future__ import annotations

from arts_enrich_gold import gold_enrichment

GOLD = gold_enrichment()

# 各品类诗/句库（每条按最相近风格选择）
POEM_BY_CATEGORY = {
    "西洋风景": (
        "「大自然是不会欺骗我们的，欺骗我们的往往是我们自己」",
        "卢梭《爱弥儿》 · 18 世纪",
    ),
    "西洋花卉": ("「不知细叶谁裁出，二月春风似剪刀」", "贺知章《咏柳》 · 唐诗"),
    "西洋人物": ("「海内存知己，天涯若比邻」", "王勃《送杜少府之任蜀州》 · 唐诗"),
    "西洋动物": ("「两个黄鹂鸣翠柳，一行白鹭上青天」", "杜甫《绝句》 · 唐诗"),
    "西洋几何": ("「山不辞土，故能成其高；海不辞水，故能成其深」", "管子"),
    "西洋趣味": ("「世间万物皆有裂痕，那是光照进来的地方」", "莱昂纳德 · 科恩"),
    "中国画山水": ("「空山新雨后，天气晚来秋」", "王维《山居秋暝》 · 唐诗"),
    "中国画花卉": ("「疏影横斜水清浅，暗香浮动月黄昏」", "林逋《山园小梅》 · 宋诗"),
    "中国画花鸟": ("「春色满园关不住，一枝红杏出墙来」", "叶绍翁《游园不值》 · 宋诗"),
    "中国画人物": ("「去年今日此门中，人面桃花相映红」", "崔护《题都城南庄》 · 唐诗"),
    "中国画动物": ("「竹外桃花三两枝，春江水暖鸭先知」", "苏轼《惠崇春江晚景》 · 宋诗"),
    "中国画植物": ("「咬定青山不放松，立根原在破岩中」", "郑燮《竹石》 · 清诗"),
    "中国画城市": ("「晓看红湿处，花重锦官城」", "杜甫《春夜喜雨》 · 唐诗"),
    "东洋浮世绘": ("「山川异域，风月同天」", "鉴真东渡 · 偈语"),
    "自然与四季": ("「春眠不觉晓，处处闻啼鸟」", "孟浩然《春晓》 · 唐诗"),
    "动物与古典": ("「两个黄鹂鸣翠柳，一行白鹭上青天」", "杜甫《绝句》 · 唐诗"),
    "建筑与宏伟": ("「欲穷千里目，更上一层楼」", "王之涣《登鹳雀楼》 · 唐诗"),
    "朋友与欢乐": (
        "「人生不相见，动如参与商」",
        "杜甫《赠卫八处士》 · 唐诗（短时团聚）",
    ),
    "温柔与安静": ("「床前明月光，疑是地上霜」", "李白《静夜思》 · 唐诗"),
    "童话与芭蕾": (
        "「儿童急走追黄蝶，飞入菜花无处寻」",
        "杨万里《宿新市徐公店》 · 宋诗",
    ),
    "乐器大探险": ("「大弦嘈嘈如急雨，小弦切切如私语」", "白居易《琵琶行》 · 唐诗"),
}


def template_enrichment(item: dict) -> dict:
    """单条艺术作品或乐曲的深度派生（金牌直通）。"""
    iid = item["id"]
    if iid in GOLD:
        return GOLD[iid]

    cat = item.get("category", "")
    poem_text, poem_source = POEM_BY_CATEGORY.get(
        cat, ("「读万卷书，行万里路」", "明代董其昌")
    )

    is_painting = "artist" in item
    author = item.get("artist") or item.get("composer", "")
    name = item.get("name", "")
    country = item.get("country") or item.get("region", "")

    if is_painting:
        habitat = (
            f"《{name}》是 {author} 在{item['year_label']}所绘。"
            f"画家当时的画室充满了颜料气息，他把对色彩与光线的感知小心翼翼地放在这幅"
            f"「{cat}」作品上。"
        )
        era_background = (
            f"{item['year_label']}，{author} 生活在{country}，正经历一个"
            f"{'工业化与印象派、现代派并行的' if '印象' in cat or '西洋' in cat else '民族绘画传承与国际对话的'}"
            f"时代。这幅画是这一段艺术史上温柔的注脚。"
        )
    else:
        habitat = (
            f"《{name}》是 {author} 所写的乐曲，来自{country}。"
            f"作曲家当年坐在钢琴或指挥台旁，用音符描绘他心中的画面。"
        )
        era_background = (
            f"{item['year_label']}，{author} 在{country}创作，"
            f"这是西方古典音乐史上重要的一笔，至今仍在世界各地的音乐厅演出。"
        )

    hands_on = (
        "拿出 3 种颜色的水彩笔，模仿这幅作品里出现的 3 种主色涂在白纸上，"
        "再用黑色钢笔勾出一个最简单的形状作为「孩子版本」的致敬。"
        if is_painting
        else "跟着乐曲的拍子拍手，1-2-3-4 各拍 1 次，遇到低音就蹲下、遇到高音就站起来跳一跳。"
        + "让孩子用身体感受到「轻重」与「高低」的变化。"
    )

    magnifier_3 = (
        [
            f"作品中最亮的颜色：{item.get('color_word', '色彩层次丰富')}",
            f"作品的主题属于：{cat}",
            f"作家 {author} 的风格与当代艺术家的对照",
        ]
        if is_painting
        else [
            f"主导乐器：{item.get('instrument', '钢琴 / 管弦乐')}",
            f"曲目时长大约：{item.get('duration_hint', '5 分钟')}",
            f"情绪关键词：{cat}",
        ]
    )

    parent_qa = {
        "q": (
            f"《{name}》是哪位艺术家 / 作曲家的作品？"
            if is_painting
            else f"《{name}》是谁写的乐曲？"
        ),
        "options": [author, "徐霞客", "朗朗"],
        "answer": 0,
        "explain": (
            f"答对啦！这幅《{name}》是 {author} 在 {item['year_label']}创作的。"
            if is_painting
            else f"答对啦！《{name}》是 {author} 所写，{item.get('year_label', '古典时代')}传世。"
        ),
    }

    lookalikes: list[str] = []
    sister_link = (
        "🏮 [回《中国文化馆》看节气与节日](https://zyaochen.github.io/xiangxiang-culture-time/) ｜ "
        "🌿 [去自然大百科看相关主题](https://zyaochen.github.io/xiangxiang-encyclopedia/)"
    )

    return {
        "habitat": habitat,
        "era_background": era_background,
        "poem_or_song": f"{poem_text}—— {poem_source}",
        "hands_on": hands_on,
        "safety_tip": "",
        "magnifier_3": magnifier_3,
        "parent_qa": parent_qa,
        "lookalikes": lookalikes,
        "sister_link": sister_link,
    }
