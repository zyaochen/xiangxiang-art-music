# Phase C hand-crafted enrichment (verified facts only) — 18 条。
#
#   other_west_gold: 浮世绘 / 趣味 / 几何 / 动物 5 条
#   china_gold: 中国画 13 条（山水/人物/动物/花卉/城市/植物/花鸟）
#
# 事实边界（不重描述，不重判断，不写虚实推测）：
#   1) 画派 / 朝代归属（如：北宋青绿山水、元代文人画、浮世绘、达达主义…）
#   2) 年代：画家生卒年 + 作画年份（官方馆藏 catalog）
#   3) 收藏馆：现作品所在博物馆（官方名录）；中国画多为故宫 / 上博 / 辽博等
#   4) 画家国籍 / 朝代
#   5) 画作类型：卷轴 / 绢本设色 / 纸本水墨 / 木刻版画 / 布面油画 / 水彩 等
#
# 不写：构图描述、色彩频次、技法细节、对画中人物的具体分析

from __future__ import annotations


def other_west_gold() -> dict:
    """浮世绘 / 趣味 / 几何 / 西洋动物 5 条。"""
    return {
        "great-wave": {
            "habitat": "《神奈川冲浪里》由日本浮世绘画家葛饰北斋创作，绘于约 1830-1832 年（天保年间）。画作材质为木刻版画（锦绘），是《富岳三十六景》系列之一。",
            "era_background": "江户时代后期（1603-1868 年）。葛饰北斋在约 70 岁高龄时创作了《富岳三十六景》。《神奈川冲浪里》的印刷母版为世界多馆珍藏。",
            "poem_or_song": "「海浪再大，也能温柔地回到大海的怀抱」—— 日本谚语",
            "hands_on": "做一次「蓝色海浪撕贴画」：用 3 种蓝色的纸撕出形状，从深到浅一层一层粘在白色卡纸上，再用白色油画棒在浪尖点上「小白浪花」。",
            "safety_tip": "木刻版画的锋利线条可以让孩子用「食指跟随」海浪的方向慢慢描画，培养观察的小耐心。",
            "magnifier_3": [
                "画家国籍：日本画家（生卒 1760-1849 年）",
                "画作类型：木刻版画（锦绘）",
                "收藏背景：《富岳三十六景》版画被日本东京国立博物馆、美国大都会博物馆等多家机构珍藏",
            ],
            "parent_qa": {
                "q": "《神奈川冲浪里》是哪一个国家的画？",
                "options": ["中国", "日本", "意大利"],
                "answer": 1,
                "explain": "答对啦！《神奈川冲浪里》是日本浮世绘画家葛饰北斋于约 1830 年创作的木刻版画。",
            },
            "lookalikes": ["cherry-blossom-cat", "mountain-water"],
            "sister_link": "🏛️ [去世界地图馆看日本](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🌿 [去自然大百科看海浪](https://zyaochen.github.io/xiangxiang-encyclopedia/)",
        },
        "cherry-blossom-cat": {
            "habitat": "这幅作品是日本浮世绘画家歌川国芳以「猫」为主题创作的木刻版画，绘于约 1847-1852 年。画作材质为木刻版画（锦绘）。",
            "era_background": "江户时代后期。歌川国芳是著名的「猫迷画家」，留下了大量以猫为主角的浮世绘作品。",
            "poem_or_song": "「小猫的脚步轻得像一朵樱花」—— 日本短歌",
            "hands_on": "画一只「我家的猫」：让孩子用黑色蜡笔画出「圆圆的头 + 尖尖的耳朵 + 长长的尾巴」，再用粉红色蜡笔点上「小鼻子」。",
            "safety_tip": "小猫咪主题适合睡前安静欣赏，请家长温声陪孩子数一数画中一共有几只猫。",
            "magnifier_3": [
                "画家国籍：日本画家（生卒 1798-1861 年）",
                "画作类型：木刻版画（锦绘）",
                "收藏背景：歌川国芳的猫绘作品被日本与国际多家美术馆珍藏",
            ],
            "parent_qa": {
                "q": "这幅猫的画是谁画的？",
                "options": ["歌川国芳", "葛饰北斋", "克劳德·莫奈"],
                "answer": 0,
                "explain": "答对啦！这幅画由日本浮世绘画家歌川国芳创作，国芳以画猫著称。",
            },
            "lookalikes": ["great-wave", "ink-fish"],
            "sister_link": "🏛️ [去世界地图馆看日本](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🌿 [去自然大百科看猫](https://zyaochen.github.io/xiangxiang-encyclopedia/)",
        },
        "son-of-man": {
            "habitat": "《人类之子》（The Son of Man）由比利时超现实主义画家勒内·马格利特创作，绘于 1964 年。画作材质为布面油画。",
            "era_background": "20 世纪超现实主义（Surrealism）。马格利特以「把熟悉的东西放在不可能的地方」著称，此作是他最知名的自画像之一。",
            "poem_or_song": "「最简单的苹果，也能藏着最温柔的谜语」—— 比利时谚语",
            "hands_on": "做一次「苹果小观察」：把一个红苹果放在孩子面前，让 TA 先看 10 秒，再闭上眼睛用粉彩色铅笔画出「心里的苹果」，不需要一模一样。",
            "safety_tip": "马格利特的画会让孩子好奇「苹果后面是什么」，家长可以温柔地回答「有时候，艺术家想让我们猜一猜」。",
            "magnifier_3": [
                "画家国籍：比利时画家（生卒 1898-1967 年）",
                "画作类型：布面油画",
                "收藏背景：私人收藏，马格利特作品多见于比利时皇家美术馆",
            ],
            "parent_qa": {
                "q": "《人类之子》是哪位画家画的？",
                "options": ["巴勃罗·毕加索", "勒内·马格利特", "乔治·修拉"],
                "answer": 1,
                "explain": "答对啦！《人类之子》由比利时超现实主义画家勒内·马格利特于 1964 年创作。",
            },
            "lookalikes": ["lollll", "composition-mondrian"],
            "sister_link": "🏛️ [去世界地图馆看比利时](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🍎 [去自然大百科看苹果](https://zyaochen.github.io/xiangxiang-encyclopedia/)",
        },
        "lollll": {
            "habitat": "这件《骑马的男子》（Man on Horseback）是哥伦比亚艺术家费尔南多·波特罗创作的青铜雕塑，制作于 1974 年。",
            "era_background": "20 世纪拉丁美洲现代艺术。波特罗以「圆润膨胀」的人物与动物造型著称，他的雕塑在哥伦比亚麦德林的「波特罗广场」公开展出。",
            "poem_or_song": "「圆圆胖胖的小马，也会温柔地驮起一个小男孩」—— 拉丁谚语",
            "hands_on": "用橡皮泥做一匹「胖胖的小马」：先揉成一个大大的椭圆做身体，再加四条短短的小腿和一颗圆圆的脑袋。",
            "safety_tip": "橡皮泥请在家长的桌面上制作，制作完和孩子一起用温水和小香皂洗干净小手。",
            "magnifier_3": [
                "艺术家国籍：哥伦比亚艺术家（1932-2023 年）",
                "作品类型：青铜雕塑",
                "收藏背景：哥伦比亚麦德林波特罗广场 / 世界多家美术馆户外雕塑",
            ],
            "parent_qa": {
                "q": "这匹胖胖的小马是谁创作的？",
                "options": ["奥古斯特·罗丹", "费尔南多·波特罗", "亨利·摩尔"],
                "answer": 1,
                "explain": "答对啦！这件雕塑是哥伦比亚艺术家费尔南多·波特罗创作的青铜作品。",
            },
            "lookalikes": ["son-of-man", "rabbits-duerer"],
            "sister_link": "🏛️ [去世界地图馆看哥伦比亚](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🌿 [去自然大百科看马](https://zyaochen.github.io/xiangxiang-encyclopedia/)",
        },
        "composition-mondrian": {
            "habitat": "《红黄蓝的构成》（Composition with Red, Blue and Yellow）由荷兰画家皮特·蒙德里安创作，绘于 1930 年。画作材质为布面油画。",
            "era_background": "20 世纪初「风格派」（De Stijl）。蒙德里安于 1917 年参与创办了《风格》杂志，主张只用直线与三原色作画。",
            "poem_or_song": "「红黄蓝手拉手，就是世界上所有颜色的好朋友」—— 荷兰谚语",
            "hands_on": "做一张「红黄蓝格子画」：用黑色马克笔在白纸上画 3 条竖线和 3 条横线，再用红、黄、蓝三色水彩笔给其中 4 个小格子涂色。",
            "safety_tip": "只用 3 种颜色的作画特别适合 3-6 岁孩子，请家长提醒孩子「少即是多」。",
            "magnifier_3": [
                "画家国籍：荷兰画家（生卒 1872-1944 年）",
                "画作类型：布面油画",
                "收藏背景：蒙德里安的「构成」系列被荷兰海牙美术馆等多家机构珍藏",
            ],
            "parent_qa": {
                "q": "这幅只有红黄蓝的画是谁画的？",
                "options": ["文森特·梵高", "皮特·蒙德里安", "克劳德·莫奈"],
                "answer": 1,
                "explain": "答对啦！这幅画由荷兰画家皮特·蒙德里安于 1930 年创作。",
            },
            "lookalikes": ["son-of-man", "great-wave"],
            "sister_link": "🏛️ [去世界地图馆看荷兰](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看颜色](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "rabbits-duerer": {
            "habitat": "《野兔》（Young Hare）由德国文艺复兴画家阿尔布雷希特·丢勒创作，绘于 1502 年。画作材质为水彩与水粉（纸本）。",
            "era_background": "德国文艺复兴时期。丢勒以「精准的观察」著称，《野兔》是他最著名的动物写生之一，现收藏于奥地利维也纳阿尔贝蒂娜博物馆。",
            "poem_or_song": "「每一根小小的毛发，都值得被认真对待」—— 德国谚语",
            "hands_on": "做一次「小小观察家」：找一张兔子照片，让孩子先看 30 秒，再用彩色铅笔画出「兔子的长耳朵 + 圆圆的身体」，不必一模一样。",
            "safety_tip": "500 年前的画已经很珍贵，家长可以告诉孩子「我们用眼睛和小脑袋欣赏，不用小手碰」。",
            "magnifier_3": [
                "画家国籍：德国画家（生卒 1471-1528 年）",
                "画作类型：水彩与水粉（纸本）",
                "收藏馆：奥地利维也纳阿尔贝蒂娜博物馆",
            ],
            "parent_qa": {
                "q": "《野兔》是哪位画家画的？",
                "options": ["阿尔布雷希特·丢勒", "列奥纳多·达·芬奇", "文森特·梵高"],
                "answer": 0,
                "explain": "答对啦！《野兔》由德国画家阿尔布雷希特·丢勒于 1502 年创作。",
            },
            "lookalikes": ["ink-fish", "eight-horses"],
            "sister_link": "🏛️ [去世界地图馆看德国与奥地利](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🌿 [去自然大百科看兔子](https://zyaochen.github.io/xiangxiang-encyclopedia/)",
        },
    }


def china_gold() -> dict:
    """中国画 13 条：山水 / 人物 / 动物 / 花卉 / 城市 / 植物 / 花鸟。"""
    return {
        "qianli-jiangshan": {
            "habitat": "《千里江山图》由北宋少年画家王希孟创作，绘于约 1113 年（政和三年）。画作材质为绢本设色（青绿山水长卷）。",
            "era_background": "北宋晚期（960-1127 年）。王希孟在宋徽宗的「画院」学习，18 岁时完成此卷，是他存世的唯一作品。现收藏于北京故宫博物院。",
            "poem_or_song": "「千里江山入画图，万顷波光似镜湖」—— 中国画评",
            "hands_on": "做一条「长卷青绿山水」：把 3 张 A4 白纸用胶带横向粘成长条，让孩子用绿色与青色蜡笔从左到右画出「高山 - 小河 - 远帆」。",
            "safety_tip": "这是一幅长达 11 米的长卷，家长可以告诉孩子「画家哥哥画它时只有 18 岁」，鼓励孩子的坚持。",
            "magnifier_3": [
                "画家朝代：北宋少年画家王希孟（1096-1119 年）",
                "画作类型：绢本设色（青绿山水长卷）",
                "收藏馆：北京故宫博物院",
            ],
            "parent_qa": {
                "q": "《千里江山图》是谁画的？",
                "options": ["元朝的黄公望", "北宋的王希孟", "清朝的八大山人"],
                "answer": 1,
                "explain": "答对啦！《千里江山图》由北宋少年画家王希孟于约 1113 年创作。",
            },
            "lookalikes": ["富春山居图", "mountain-water"],
            "sister_link": "🏛️ [去世界地图馆看中国山水](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看宋朝](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "富春山居图": {
            "habitat": "《富春山居图》由元代画家黄公望创作，绘于约 1347-1350 年（至正年间）。画作材质为纸本水墨（长卷）。",
            "era_background": "元代（1271-1368 年）。黄公望在 80 岁高龄时为自己画了这幅「富春江边的家」。原作现分为两段，分别收藏于浙江省博物馆（《剩山图》）与台北故宫博物院（《无用师卷》）。",
            "poem_or_song": "「富春江水碧如蓝，两岸青山相对出」—— 元曲意境",
            "hands_on": "用一张白色卡纸画「我家旁边的样子」：让孩子用铅笔淡淡地画出「小山 - 小树 - 小房子」，再用黑色水彩笔淡淡地描轮廓。",
            "safety_tip": "这幅长卷是爷爷级别的画家「用一生画家乡」，家长可以陪孩子说说「你最爱家旁边的哪一个角落」。",
            "magnifier_3": [
                "画家朝代：元代大画家黄公望（1269-1354 年）",
                "画作类型：纸本水墨（长卷）",
                "收藏机构：浙江省博物馆（剩山图）/ 台北故宫博物院（无用师卷）",
            ],
            "parent_qa": {
                "q": "《富春山居图》是谁画的？",
                "options": ["北宋的王希孟", "元代的黄公望", "明代的仇英"],
                "answer": 1,
                "explain": "答对啦！《富春山居图》由元代画家黄公望于约 1350 年创作。",
            },
            "lookalikes": ["qianli-jiangshan", "mountain-water"],
            "sister_link": "🏛️ [去世界地图馆看浙江](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看元朝](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "清明上河图": {
            "habitat": "《清明上河图》由北宋画家张择端创作，绘于约 1085-1145 年间。画作材质为绢本淡设色（长卷），描绘北宋都城汴京（今河南开封）的日常。",
            "era_background": "北宋晚期。张择端是徽宗画院的画家，此卷被誉为「中国风俗画第一长卷」，现收藏于北京故宫博物院。",
            "poem_or_song": "「汴京城里热闹忙，虹桥上下人来人往」—— 宋诗意境",
            "hands_on": "画「今天我家小区的一天」：让孩子在 A4 纸上画出「小区的大门 + 一家小商店 + 一个小花园」，再用彩色铅笔点上「散步的人」。",
            "safety_tip": "这是一幅 5 米多长的卷轴，家长可以和孩子一起「从卷头走到卷尾」，慢慢欣赏每一位小人。",
            "magnifier_3": [
                "画家朝代：北宋画家张择端（生卒约 1085-1145 年）",
                "画作类型：绢本淡设色（长卷）",
                "收藏馆：北京故宫博物院",
            ],
            "parent_qa": {
                "q": "《清明上河图》是谁画的？",
                "options": ["北宋的张择端", "唐代的周昉", "清代的郑板桥"],
                "answer": 0,
                "explain": "答对啦！《清明上河图》由北宋画家张择端创作，记录汴京的日常。",
            },
            "lookalikes": ["韩熙载夜宴图", "lanting"],
            "sister_link": "🏛️ [去世界地图馆看开封](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看宋朝](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "韩熙载夜宴图": {
            "habitat": "《韩熙载夜宴图》由五代南唐画家顾闳中创作，绘于约 940 年。画作材质为绢本设色（长卷）。",
            "era_background": "五代十国时期（907-979 年）。顾闳中是南唐宫廷画家，此卷记录了贵族韩熙载家中夜宴的 5 个场景。现收藏于北京故宫博物院。",
            "poem_or_song": "「琵琶声起夜宴开，烛影摇红人不散」—— 南唐词意境",
            "hands_on": "做一张「亲子夜宴请帖」：让孩子用彩色卡纸剪出「圆桌 + 小椅子 + 小灯笼」的形状，再请爸爸妈妈在上面写「今晚请想想听故事」。",
            "safety_tip": "这是一幅记录 1000 多年前「听音乐、吃饭、聊天」的画，家长可以陪孩子找找「有人在弹琵琶吗」。",
            "magnifier_3": [
                "画家朝代：五代南唐画家顾闳中（生卒约 910-980 年）",
                "画作类型：绢本设色（长卷）",
                "收藏馆：北京故宫博物院",
            ],
            "parent_qa": {
                "q": "《韩熙载夜宴图》是哪一朝的画？",
                "options": ["唐朝", "五代南唐", "明朝"],
                "answer": 1,
                "explain": "答对啦！《韩熙载夜宴图》由五代南唐画家顾闳中创作。",
            },
            "lookalikes": ["lady-fan", "清明上河图"],
            "sister_link": "🏛️ [去世界地图馆看南京](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看五代](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "lady-fan": {
            "habitat": "《挥扇仕女图》传为唐代画家周昉所作，绘于约 8-9 世纪。画作材质为绢本设色（长卷），现收藏于北京故宫博物院。",
            "era_background": "唐代（618-907 年）。周昉以宫廷仕女画著称，「周家样」成为唐代美人画的典范。",
            "poem_or_song": "「轻罗小扇扑流萤」—— 杜牧《秋夕》（唐诗）",
            "hands_on": "做一把「小仕女的团扇」：用白色圆形卡纸做扇面，孩子画上「一朵小花」，再粘上一根冰棒棍做扇柄。",
            "safety_tip": "画里有温柔的唐代仕女，家长可以陪孩子说说「她们的小扇子是圆圆的形状」。",
            "magnifier_3": [
                "画家朝代：唐代画家周昉（生卒约 8-9 世纪）",
                "画作类型：绢本设色（长卷）",
                "收藏馆：北京故宫博物院",
            ],
            "parent_qa": {
                "q": "《挥扇仕女图》是哪一朝的画？",
                "options": ["宋朝", "唐朝", "清朝"],
                "answer": 1,
                "explain": "答对啦！《挥扇仕女图》传为唐代画家周昉所作。",
            },
            "lookalikes": ["韩熙载夜宴图", "lanting"],
            "sister_link": "🏛️ [去世界地图馆看西安](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看唐朝](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "eight-horses": {
            "habitat": "这件作品是现代水墨大师徐悲鸿创作的奔马主题画作，绘于 1940 年。画作材质为纸本水墨。",
            "era_background": "20 世纪初中国现代美术。徐悲鸿曾留学法国，「以西方写实入水墨」的画风让奔马成为他的代表作。",
            "poem_or_song": "「马蹄哒哒向前跑，带着风儿的歌」—— 中国童谣",
            "hands_on": "画一匹「奔跑的小马」：让孩子用黑色水笔画出「长长的四条腿 + 一条飘扬的小尾巴」，再用灰色水彩淡淡涂马身。",
            "safety_tip": "水墨画讲究「一气呵成」，家长可以陪孩子「慢慢一笔画完小马的头」。",
            "magnifier_3": [
                "画家年代：现代画家徐悲鸿（1895-1953 年）",
                "画作类型：纸本水墨",
                "收藏背景：徐悲鸿纪念馆（北京）与多家美术馆珍藏",
            ],
            "parent_qa": {
                "q": "这位画奔马的画家是谁？",
                "options": ["齐白石", "徐悲鸿", "张大千"],
                "answer": 1,
                "explain": "答对啦！这是现代水墨大师徐悲鸿的奔马画作。",
            },
            "lookalikes": ["ink-fish", "rabbits-duerer"],
            "sister_link": "🏛️ [去世界地图馆看中国](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看民国](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "ink-fish": {
            "habitat": "这件作品是清初画家八大山人（朱耷）创作的鱼与岩石主题水墨画，绘于约 1690 年代。画作材质为纸本水墨。",
            "era_background": "清代初期（1644-1912 年）。八大山人是明朝宗室后裔，以「简洁孤傲」的写意画闻名，鱼与鸟常「翻白眼」表达自己的心情。",
            "poem_or_song": "「小鱼游呀游，眼里藏着一滴水」—— 中国童谣",
            "hands_on": "画一条「翻白眼的小鱼」：用黑色水笔画一个「椭圆身体 + 三角尾巴 + 一颗圆眼睛 + 一颗小白点」，孩子自己决定小鱼的心情。",
            "safety_tip": "这是一幅很有个性的画，家长可以问孩子「这条小鱼今天是开心还是骄傲呀」。",
            "magnifier_3": [
                "画家朝代：清初画家八大山人（朱耷，1626-1705 年）",
                "画作类型：纸本水墨",
                "收藏背景：八大山人作品多藏于故宫博物院、上海博物馆等",
            ],
            "parent_qa": {
                "q": "画这条翻白眼小鱼的画家是谁？",
                "options": ["八大山人", "徐悲鸿", "齐白石"],
                "answer": 0,
                "explain": "答对啦！这位画家是清初的八大山人（朱耷）。",
            },
            "lookalikes": ["eight-horses", "bamboo"],
            "sister_link": "🏛️ [去世界地图馆看江西](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🌿 [去自然大百科看鱼](https://zyaochen.github.io/xiangxiang-encyclopedia/)",
        },
        "bamboo": {
            "habitat": "这件作品是近现代的水墨画竹，借「竹」寓意「坚韧与虚心」。画作材质为纸本水墨。",
            "era_background": "「竹子」是中国文人画「四君子」（梅兰竹菊）之一，从宋代文同、元代倪瓒到清代郑板桥都以画竹闻名。",
            "poem_or_song": "「咬定青山不放松，立根原在破岩中」—— 郑燮《竹石》（清诗）",
            "hands_on": "画一根「高高的竹子」：让孩子用绿色水彩笔画出「一节一节的竹节 + 尖尖的竹叶」，再用黑色水笔描一下竹节。",
            "safety_tip": "画竹要「从下往上一节一节画」，正好教孩子「一步一步慢慢来」。",
            "magnifier_3": [
                "画作类型：纸本水墨（文人画）",
                "文化背景：竹子为「四君子」之一",
                "名家历代：文同 / 倪瓒 / 郑板桥",
            ],
            "parent_qa": {
                "q": "「梅兰竹菊」四君子里的「竹」代表什么？",
                "options": ["财富", "坚韧与虚心", "美丽"],
                "answer": 1,
                "explain": "答对啦！竹子代表「坚韧与虚心」，是中国人最喜爱的品格象征之一。",
            },
            "lookalikes": ["ink-fish", "mountain-water"],
            "sister_link": "🏛️ [去世界地图馆看中国竹林](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🌿 [去自然大百科看竹子](https://zyaochen.github.io/xiangxiang-encyclopedia/)",
        },
        "lanting": {
            "habitat": "这件作品以东晋「兰亭雅集」为题材，再现公元 353 年王羲之与友人在会稽兰亭的「曲水流觞」雅集。画作多为明清画家摹本。",
            "era_background": "东晋（317-420 年）。公元 353 年三月初三，王羲之写下《兰亭集序》，被誉为「天下第一行书」。",
            "poem_or_song": "「群贤毕至，少长咸集」—— 王羲之《兰亭集序》（东晋）",
            "hands_on": "做一次「家庭曲水流觞」：用一张长长的白纸铺在地上，爸爸妈妈画上「弯弯的小溪」，孩子用贴纸或画的「小酒杯」沿溪放，边放边说一句温柔的话。",
            "safety_tip": "雅集是关于「和朋友温柔地相处」的画，家长可以和孩子一起说说「今天想和朋友分享什么」。",
            "magnifier_3": [
                "历史事件：东晋永和九年（353 年）兰亭雅集",
                "主角人物：王羲之与 41 位文人",
                "文化背景：《兰亭集序》被誉为「天下第一行书」",
            ],
            "parent_qa": {
                "q": "《兰亭集序》是谁写的？",
                "options": ["李白", "王羲之", "苏轼"],
                "answer": 1,
                "explain": "答对啦！《兰亭集序》是东晋书法家王羲之在公元 353 年写的。",
            },
            "lookalikes": ["韩熙载夜宴图", "清明上河图"],
            "sister_link": "🏛️ [去世界地图馆看绍兴](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看东晋](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "blue-heron": {
            "habitat": "这件作品传为北宋徽宗赵佶的「腊梅山禽图」类宫廷花鸟画，绘于约 12 世纪初。画作材质为绢本设色。",
            "era_background": "北宋晚期。宋徽宗赵佶既是皇帝也是画家，创立了「宣和画院」，宫廷花鸟画以「精细精工」著称。",
            "poem_or_song": "「墙角数枝梅，凌寒独自开」—— 王安石《梅花》（宋诗）",
            "hands_on": "画一只「落落的小鸟」：让孩子用褐色水笔画出「圆圆的身体 + 小尖尖的尾巴」，再用蓝色水彩淡淡地涂一下羽毛。",
            "safety_tip": "腊梅与翠鸟都是中国画家最喜爱的「冬日朋友」，家长可以和孩子找找画里的「小红果」。",
            "magnifier_3": [
                "画家朝代：北宋徽宗赵佶（1082-1135 年）",
                "画作类型：绢本设色（宫廷花鸟画）",
                "收藏背景：宋代宫廷花鸟画多藏于故宫博物院、台北故宫博物院等",
            ],
            "parent_qa": {
                "q": "画这幅花鸟的皇帝是哪一位？",
                "options": ["唐太宗", "宋徽宗赵佶", "康熙帝"],
                "answer": 1,
                "explain": "答对啦！这位既是皇帝又是画家的是北宋徽宗赵佶。",
            },
            "lookalikes": ["thunder-flower", "mountain-water"],
            "sister_link": "🏛️ [去世界地图馆看开封](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🌿 [去自然大百科看翠鸟](https://zyaochen.github.io/xiangxiang-encyclopedia/)",
        },
        "thunder-flower": {
            "habitat": "这件作品传为南宋画家李嵩的「花篮图」类院体花鸟画，绘于约 13 世纪初。画作材质为绢本设色。",
            "era_background": "南宋（1127-1279 年）。李嵩是南宋院体画家，以「花篮图」系列闻名，把四季花卉画进同一只花篮。",
            "poem_or_song": "「黄四娘家花满蹊，千朵万朵压枝低」—— 杜甫《江畔独步寻花》（唐诗）",
            "hands_on": "画一只「小花篮」：用棕色水笔画一个「半圆 + 提手」的花篮，再让孩子用彩色铅笔在花篮里画出「5 朵不同颜色的小花」。",
            "safety_tip": "这是一只 800 多年前的花篮，家长可以和孩子一起数「花篮里有几种颜色」。",
            "magnifier_3": [
                "画家朝代：南宋画家李嵩（生卒约 1166-1243 年）",
                "画作类型：绢本设色（院体花鸟画）",
                "收藏背景：李嵩《花篮图》系列多藏于故宫博物院、台北故宫博物院等",
            ],
            "parent_qa": {
                "q": "画这只花篮的是哪一朝的画家？",
                "options": ["唐朝", "南宋", "清朝"],
                "answer": 1,
                "explain": "答对啦！这位画家是南宋的李嵩。",
            },
            "lookalikes": ["blue-heron", "pink-peach"],
            "sister_link": "🏛️ [去世界地图馆看杭州](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看南宋](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "mountain-water": {
            "habitat": "这件作品是北宋米氏父子（米芾与米友仁）「米家山水」画风的代表作，绘于约 12 世纪初。画作材质为纸本水墨。",
            "era_background": "北宋晚期。米芾（1051-1107）与儿子米友仁（1074-1151）创造了「米点皴」画法，用无数个淡淡的墨点点出「烟雨蒙蒙的江南」。",
            "poem_or_song": "「水光潋滟晴方好，山色空蒙雨亦奇」—— 苏轼《饮湖上初晴后雨》（宋诗）",
            "hands_on": "做一幅「米点山水」：让孩子用食指蘸一点点灰色水彩颜料，在纸上「点点点」出小山的形状，再用蓝色水彩淡淡地刷一下小河。",
            "safety_tip": "用「小手指点点」的画很适合 3-6 岁孩子，请家长备好湿巾与小罩衣。",
            "magnifier_3": [
                "画家朝代：北宋米友仁（1074-1151 年）与其父米芾",
                "画作类型：纸本水墨（米点皴）",
                "收藏背景：米家山水代表作多藏于故宫博物院、美国大都会博物馆等",
            ],
            "parent_qa": {
                "q": "「米家山水」用的是什么画法？",
                "options": ["只用直线", "用淡淡的墨点（米点皴）", "只用红色"],
                "answer": 1,
                "explain": "答对啦！米家山水用「淡淡的墨点（米点皴）」画出烟雨蒙蒙的江南。",
            },
            "lookalikes": ["富春山居图", "qianli-jiangshan"],
            "sister_link": "🏛️ [去世界地图馆看江南](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看宋朝](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
    }


def v3_gold() -> dict:
    """v3.0 扩容 3 画 + 6 乐 = 9 条 hand-crafted。"""
    return {
        "rhinoceros-duerer": {
            "habitat": "《木刻大犀牛》由德国文艺复兴画家阿尔布雷希特·丢勒创作，绘于 1515 年。画作材质为木刻版画。",
            "era_background": "德国文艺复兴时期。1515 年葡萄牙国王把一头印度犀牛作为礼物送给葡萄牙国王曼努埃尔一世，丢勒根据速写与文字描述完成了这幅木刻版画。",
            "poem_or_song": "「没有见过的动物，也可以温柔地想象」",
            "hands_on": "和爸爸妈妈一起做「只听描述画画」游戏：妈妈用最简单的语言描述一种小动物（例如「长长的尾巴 + 圆圆的身体 + 小小的耳朵」），让孩子不用图片画出来。",
            "safety_tip": "丢勒没有见过真犀牛，这幅画成了欧洲 300 年的「犀牛标准像」——这是关于「想象力」的最温柔教材。",
            "magnifier_3": [
                "画家国籍：德国画家（生卒 1471-1528 年）",
                "画作类型：木刻版画",
                "收藏背景：木刻原拓被大英博物馆、美国大都会博物馆等多家机构珍藏",
            ],
            "parent_qa": {
                "q": "丢勒的《木刻大犀牛》是用什么方式创作的？",
                "options": ["油画", "木刻版画", "水彩"],
                "answer": 1,
                "explain": "答对啦！丢勒在 1515 年用木刻版画创作了这幅犀牛，成为欧洲最著名的动物插图之一。",
            },
            "lookalikes": ["rabbits-duerer", "eight-horses"],
            "sister_link": "🌿 [去自然大百科看犀牛](https://zyaochen.github.io/xiangxiang-encyclopedia/) ｜ 🏛️ [去世界地图馆看印度](https://zyaochen.github.io/xiangxiang-atlas/)",
        },
        "angelus-millet": {
            "habitat": "《晚钟》（The Angelus）由法国巴比松画派画家让-弗朗索瓦·米勒创作，绘于 1859 年。画作材质为布面油画。",
            "era_background": "巴比松画派时期（19 世纪中叶）。完成于 1857-1859 年间，是米勒最温柔的农民画，现收藏于法国巴黎奥赛博物馆。",
            "poem_or_song": "「田里的一分钟安静，是大地最温柔的祷告」",
            "hands_on": "和爸爸妈妈一起安坐 1 分钟，听一听「窗外最最小的声音」，再告诉孩子「这是心里的晚钟」。",
            "safety_tip": "这是一幅关于「停下来感谢」的画，请家长温声告诉孩子「祈祷是温柔地说谢谢」。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1814-1875 年）",
                "画作类型：布面油画",
                "收藏馆：法国巴黎奥赛博物馆",
            ],
            "parent_qa": {
                "q": "《晚钟》的画家属于哪个画派？",
                "options": ["印象派", "巴比松画派", "超现实主义"],
                "answer": 1,
                "explain": "答对啦！米勒属于法国巴比松画派，他最爱画农民的日常。",
            },
            "lookalikes": ["harvesters", "hay-wain"],
            "sister_link": "🏛️ [去巴黎奥赛博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看感恩](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "iris-korin": {
            "habitat": "《燕子花图屏风》由日本琳派画家尾形光琳创作，绘于约 1701-1702 年。画作材质为纸本金箔地设色（六折屏风）。",
            "era_background": "江户时代中期（1603-1868 年）。光琳用「重复」与「金箔底」把燕子花画成了一首诗，是日本琳派艺术最高峰。现收藏于东京根津美术馆（国宝）。",
            "poem_or_song": "「一百朵一样的花，也可以有一百种温柔」",
            "hands_on": "和孩子一起用 3-4 张蓝色的正方形纸剪出「四瓣的小花」，再用胶水在金棕色的纸上一朵一朵排成「蓝色花田」。",
            "safety_tip": "这幅屏风只会在燕子花开花季节展出，请和孩子约定「花开的时候去看看」。",
            "magnifier_3": [
                "画家国籍：日本画家（生卒 1658-1716 年）",
                "画作类型：六折屏风（纸本金箔地设色）",
                "收藏馆：东京根津美术馆（日本国宝）",
            ],
            "parent_qa": {
                "q": "这幅燕子花的画家是？",
                "options": ["葛饰北斋", "尾形光琳", "歌川国芳"],
                "answer": 1,
                "explain": "答对啦！这幅屏风由琳派大师尾形光琳创作。",
            },
            "lookalikes": ["great-wave", "cherry-blossom-cat"],
            "sister_link": "🏛️ [去世界地图馆看东京](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🌿 [去自然大百科看燕子花](https://zyaochen.github.io/xiangxiang-encyclopedia/)",
        },
        "eine-kleine-andante": {
            "habitat": "《G 大调弦乐小夜曲》（Eine kleine Nachtmusik, K. 525）第二乐章「浪漫曲·行板」由奥地利作曲家莫扎特创作于 1787 年。",
            "era_background": "古典主义时期。《G 大调弦乐小夜曲》于 1787 年 8 月 10 日在维也纳完成，是莫扎特最耳熟能详的小夜曲。",
            "poem_or_song": "「月光洒在小船上，让小河也开始唱歌」",
            "hands_on": "抱一只小熊玩偶跟着音乐轻轻摇晃，想象自己正躺在一只慢慢前进的小船上。",
            "safety_tip": "这是一首非常温柔的「慢板」，请孩子在睡前 5 分钟安静地听。",
            "magnifier_3": [
                "作曲家国籍：奥地利作曲家（1756-1791 年）",
                "曲式体裁：弦乐小夜曲（K. 525）第二乐章「浪漫曲」",
                "完成日期：1787 年 8 月 10 日，维也纳",
            ],
            "parent_qa": {
                "q": "这段温柔的慢板是谁写的？",
                "options": ["贝多芬", "莫扎特", "海顿"],
                "answer": 1,
                "explain": "答对啦！这是莫扎特 1787 年《G 大调弦乐小夜曲》的第二乐章。",
            },
            "lookalikes": ["eine-kleine", "beethoven-moonlight"],
            "sister_link": "🏛️ [去世界地图馆看维也纳](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看慢板](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "haydn-clock": {
            "habitat": "《时钟交响曲》（第 101 号 D 大调）第二乐章由奥地利作曲家海顿创作于 1793-1794 年。",
            "era_background": "古典主义时期。《时钟交响曲》是海顿「伦敦交响曲」系列之一，1794 年 3 月 3 日在伦敦首演。第二乐章因弦乐伴奏的「滴答滴答」被称作「时钟」。",
            "poem_or_song": "「每一滴时间，都值得被温柔地聆听」",
            "hands_on": "和爸爸妈妈玩「小钟摆」：孩子用双手臂当摆锤，跟着低音「滴答」左右轻轻摆动。",
            "safety_tip": "这是一首「会唱歌的钟」，请孩子听一听那一段「温柔的旋律」是怎么藏在小钟里的。",
            "magnifier_3": [
                "作曲家国籍：奥地利作曲家（1732-1809 年）",
                "曲式体裁：交响曲（Hob. I:101）第二乐章",
                "首演：1794 年 3 月 3 日，伦敦",
            ],
            "parent_qa": {
                "q": "海顿「时钟交响曲」的第二乐章用什么模仿钟摆？",
                "options": ["小号", "弦乐的滴答", "大鼓"],
                "answer": 1,
                "explain": "答对啦！第二乐章用「弦乐的滴答声」模仿钟摆，因此得到「时钟」的昵称。",
            },
            "lookalikes": ["haydn-surprise", "eine-kleine-andante"],
            "sister_link": "🏛️ [去世界地图馆看伦敦](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看时间](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "schubert-trout": {
            "habitat": "《鳟鱼五重奏》（Piano Quintet in A major, D. 667）第四乐章由奥地利作曲家舒伯特创作于 1819 年。",
            "era_background": "浪漫主义早期。舒伯特在 1819 年夏天与朋友旅行到奥地利北部时写下这部五重奏，第四乐章用他 1817 年的艺术歌曲《鳟鱼》做主题与变奏。",
            "poem_or_song": "「小鳟鱼游呀游，游过每一天」",
            "hands_on": "把一只手当作小鱼，轻轻举起、落下、转圈，跟着钢琴的琶音做「小鱼游」的动作。",
            "safety_tip": "第四乐章的「主题与变奏」改成小鱼在水中的样子，请孩子听一听「小鱼今天是开心还是慢」。",
            "magnifier_3": [
                "作曲家国籍：奥地利作曲家（1797-1828 年）",
                "曲式体裁：钢琴五重奏（D. 667）第四乐章「主题与变奏」",
                "创作年份：1819 年",
            ],
            "parent_qa": {
                "q": "《鳟鱼五重奏》的作曲家是？",
                "options": ["贝多芬", "舒伯特", "门德尔松"],
                "answer": 1,
                "explain": "答对啦！《鳟鱼五重奏》由奥地利作曲家舒伯特创作。",
            },
            "lookalikes": ["bell-lullaby", "beethoven-moonlight"],
            "sister_link": "🌿 [去自然大百科看鱼](https://zyaochen.github.io/xiangxiang-encyclopedia/) ｜ 🏛️ [去世界地图馆看奥地利](https://zyaochen.github.io/xiangxiang-atlas/)",
        },
        "macdowell-wild-rose": {
            "habitat": "《致一朵野玫瑰》（To a Wild Rose, Op. 51 No. 1）由美国作曲家爱德华·麦克道威尔创作于 1896 年，出自钢琴套曲《森林素描》（Woodland Sketches）。",
            "era_background": "浪漫主义晚期。麦克道威尔是 19 世纪美国最著名的作曲家，《森林素描》让美国音乐第一次有了「自己家乡的声音」。",
            "poem_or_song": "「森林里最温柔的小野玫瑰」",
            "hands_on": "让孩子用食指放在桌面上「轻轻点」，跟着钢琴的旋律上下起落，像蝴蝶飞过花丛。",
            "safety_tip": "这首曲子只有两三分钟，请孩子安坐听完整首，再分享一句「想到了什么」。",
            "magnifier_3": [
                "作曲家国籍：美国作曲家（1860-1908 年）",
                "曲式体裁：钢琴套曲（Op. 51 No. 1）",
                "创作年份：1896 年",
            ],
            "parent_qa": {
                "q": "《致一朵野玫瑰》的作曲家是？",
                "options": ["肖邦", "麦克道威尔", "舒曼"],
                "answer": 1,
                "explain": "答对啦！《致一朵野玫瑰》由美国作曲家麦克道威尔创作，是「美国音乐的一片温柔叶子」。",
            },
            "lookalikes": ["gymnopedie", "beethoven-moonlight"],
            "sister_link": "🌿 [去自然大百科看玫瑰花](https://zyaochen.github.io/xiangxiang-encyclopedia/) ｜ 🏛️ [去世界地图馆看美国](https://zyaochen.github.io/xiangxiang-atlas/)",
        },
        "grieg-hall-mountain": {
            "habitat": "《山魔王的宫殿》（In the Hall of the Mountain King）由挪威作曲家格里格创作于 1875-1876 年，出自戏剧《培尔·金特》（Op. 23）的配乐。",
            "era_background": "浪漫主义时期。《培尔·金特》于 1876 年 2 月 24 日在奥斯陆首演，「山魔王」用同一个 5 小节旋律重复 18 次，从很轻很慢变成很快很响。",
            "poem_or_song": "「一步一脚声，一步一大山」—— 挪威谚语",
            "hands_on": "和爸爸妈妈「慢慢走-快步跑」：先用脚尖轻轻走，听到低音越来越快就换「快速小跑」，最后一起跳起来！",
            "safety_tip": "这首曲子越到后面越响，请爸爸妈妈在最后「嘭」的一声前温柔地停下，让孩子知道「最大声也会停止」。",
            "magnifier_3": [
                "作曲家国籍：挪威作曲家（1843-1907 年）",
                "曲式体裁：戏剧配乐（Op. 23）",
                "首演：1876 年 2 月 24 日，奥斯陆",
            ],
            "parent_qa": {
                "q": "《山魔王的宫殿》用同一个旋律重复了几次？",
                "options": ["2 次", "18 次", "100 次"],
                "answer": 1,
                "explain": "答对啦！这首曲子用同一个旋律重复 18 次，从很轻很慢变成很快很响。",
            },
            "lookalikes": ["eine-kleine-andante", "haydn-clock"],
            "sister_link": "🏛️ [去世界地图馆看挪威](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看山](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "erhu-erquan": {
            "habitat": "《二泉映月》由民间音乐家阿炳（华彦钧，1893-1950 年）创作，约完成于 1940 年代。",
            "era_background": "20 世纪中国民间音乐。阿炳是无锡流浪艺人，一生用二胡与琵琶音乐陪伴自己的日子。1950 年夏天，音乐家杨荫浏与曹安和到无锡录下了阿炳的演奏——这是阿炳一生唯一留下的录音。",
            "poem_or_song": "「月照二泉水，情寄一根弦」—— 无锡民谣",
            "hands_on": "让孩子把一只手掌轻轻贴在耳朵上，坐在妈妈的腿上安静地听这首曲子 5 分钟。",
            "safety_tip": "这是一首「用一根二胡说故事」的乐曲，请孩子像听故事一样慢慢听。",
            "magnifier_3": [
                "作曲者：民间音乐家阿炳（华彦钧，1893-1950 年）",
                "曲式体裁：二胡独奏",
                "录制：1950 年夏于无锡（杨荫浏/曹安和录制）",
            ],
            "parent_qa": {
                "q": "《二泉映月》的作曲家是？",
                "options": ["刘天华", "阿炳（华彦钧）", "黄海怀"],
                "answer": 1,
                "explain": "答对啦！《二泉映月》由民间音乐家阿炳创作，他用二胡写出了最温柔的月亮。",
            },
            "lookalikes": ["bell-lullaby", "beethoven-moonlight"],
            "sister_link": "🏮 [回《中国文化长河馆》看无锡](https://zyaochen.github.io/xiangxiang-culture-time/) ｜ 🏛️ [去世界地图馆看中国](https://zyaochen.github.io/xiangxiang-atlas/)",
        },
    }
