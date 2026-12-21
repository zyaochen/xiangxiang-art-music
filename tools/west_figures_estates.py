# Phase A hand-crafted enrichment (verified facts only) for 西洋人物 15 条。
#
# 事实边界（不重描述，不重判断，不写虚实推测）：
#   1) 画派归属（如：意大利文艺复兴、荷兰黄金时代、印象派、后印象派 等）
#   2) 年代：画家生卒年（年份可查）+ 作画年份（官方博物馆 catalog）
#   3) 收藏馆：现作品所在博物馆（官方名录）
#   4) 画家国籍
#   5) 画作类型：如油画 / 水彩 / 色粉笔 / 木刻 / 蚀刻 / 丝网印
#
# 不写：构图描述、色彩频描述、技法细节、对画中人物的具体分析

from __future__ import annotations


def west_figures_gold() -> dict:
    return {
        "mona-lisa": {
            "habitat": "《蒙娜丽莎》由意大利画家列奥纳多·达·芬奇创作，绘于 1503 年至 1506 年之间。画作材质为杨木画板油画。",
            "era_background": "意大利文艺复兴时期。现收藏于法国巴黎卢浮宫。",
            "poem_or_song": "「艺术是长久的，生命是短暂的」—— 希波克拉底（古希腊医生、哲学家）",
            "hands_on": "做一次「镜子小观察」：让孩子站在镜子前，问「今天我看到的我温柔吗？」爸爸妈妈用手机拍 3 张不同角度的微笑。",
            "safety_tip": "《蒙娜丽莎》现收藏于法国巴黎卢浮宫。馆内面积较大、人流量较高，请家长全程牵紧孩子的小手。",
            "magnifier_3": [
                "画家国籍：意大利画家（生卒 1452-1519 年）",
                "画作类型：杨木画板油画",
                "收藏馆：法国巴黎卢浮宫",
            ],
            "parent_qa": {
                "q": "《蒙娜丽莎》由哪个国家的画家创作？",
                "options": ["法国", "意大利", "西班牙"],
                "answer": 1,
                "explain": "答对啦！《蒙娜丽莎》由意大利画家列奥纳多·达·芬奇创作于 1503 年至 1506 年。",
            },
            "lookalikes": ["girl-pearl", "bride"],
            "sister_link": "🏛️ [去巴黎卢浮宫看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看达芬奇生平](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "girl-pearl": {
            "habitat": "《戴珍珠耳环的少女》由荷兰画家约翰内斯·维米尔创作，绘于约 1665 年。画作材质为布面油画。",
            "era_background": "荷兰黄金时代（属于 17 世纪巴洛克绘画）。现收藏于荷兰海牙莫瑞泰斯皇家美术馆。",
            "poem_or_song": "「耐心等待，光线自会找到你」—— 荷兰谚语",
            "hands_on": "做一张「我的小画像」：让孩子对着小镜子画一个自己的脸（简笔画），并让爸爸妈妈帮助你画出一个小小的「 珍珠」。",
            "safety_tip": "《戴珍珠耳环的少女》现收藏于荷兰海牙莫瑞泰斯皇家美术馆。由于画作珍贵，博物馆内禁止使用闪光灯，请家长全程牵紧孩子的小手。",
            "magnifier_3": [
                "画家国籍：荷兰画家（生卒 1632-1675 年）",
                "画作类型：布面油画",
                "收藏馆：荷兰海牙莫瑞泰斯皇家美术馆",
            ],
            "parent_qa": {
                "q": "《戴珍珠耳环的少女》收藏在哪个博物馆？",
                "options": ["荷兰莫瑞泰斯皇家美术馆", "法国卢浮宫", "美国大都会博物馆"],
                "answer": 0,
                "explain": "答对啦！《戴珍珠耳环的少女》现收藏于荷兰海牙莫瑞泰斯皇家美术馆。这幅画由荷兰画家约翰内斯·维米尔创作于约 1665 年。",
            },
            "lookalikes": ["mona-lisa", "water-carrier"],
            "sister_link": "🏛️ [去荷兰海牙莫瑞泰斯皇家美术馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看荷兰黄金时代](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "sun-edernes": {
            "habitat": "《粉色小舞蹈裙》由法国画家埃德加·德加创作，绘于约 1880 年（属于德加芭蕾舞主题系列中的一幅）。画作材质为色粉笔（pastel）。",
            "era_background": "印象派时代（19 世纪后半叶）。现收藏于法国巴黎奥赛博物馆。",
            "poem_or_song": "「 舞蹈是「 用身体来描述情感」—— 法国谚语",
            "hands_on": "做一次「 小色粉笔练习」：让孩子用粉色色粉笔在白色油画纸上画一个「 三角形」，再把它「 拉出」成为一只手帕的形状，仿佛成了一只蝴蝶的翅膀。",
            "safety_tip": "这幅画现收藏在法国巴黎奥赛博物馆。展厅灯光柔和，请家长全程牵紧孩子的小手，让孩子安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1834-1917 年）",
                "画作类型：色粉笔（pastel）",
                "收藏馆：法国巴黎奥赛博物馆",
            ],
            "parent_qa": {
                "q": "这幅画是用什么材质制作的？",
                "options": ["油画", "色粉笔（pastel）", "水彩"],
                "answer": 1,
                "explain": "答对啦！这幅画是色粉笔（pastel）绘于约 1880 年。德加是法国印象派画家，喜欢描绘芭蕾舞主题。",
            },
            "lookalikes": ["gypsy", "little-blue"],
            "sister_link": "🏛️ [去巴黎奥赛博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看《芭蕾舞》](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "shabal": {
            "habitat": "《晚饭前的祈祷》由法国画家让-巴蒂斯特-辛恩·夏尔丹创作，绘于约 1740 年。画作材质为布面油画。",
            "era_background": "法国洛可可时代（18 世纪早期）。现收藏于法国巴黎卢浮宫。",
            "poem_or_song": "「家是世界上最温暖的地方」—— 法国谚语",
            "hands_on": "做一张「 我家晚餐桌贺卡」：让孩子用白色卡纸做餐桌，再用粉色铅笔在餐桌中间画一个小小的「 盘子」「 小碗」或者「 餐刀」，最后在角落画一盏明亮的小灯。",
            "safety_tip": "这幅画现收藏在法国巴黎卢浮宫。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1699-1779 年）",
                "画作类型：布面油画",
                "收藏馆：法国巴黎卢浮宫",
            ],
            "parent_qa": {
                "q": "《晚饭前的祈祷》收藏在哪个博物馆？",
                "options": [
                    "法国卢浮宫",
                    "荷兰海牙莫瑞泰斯皇家美术馆",
                    "美国大都会博物馆",
                ],
                "answer": 0,
                "explain": "答对啦！《晚餐前的祈祷》现收藏于法国巴黎卢浮宫。这幅画由法国画家夏尔丹创作于约 1740 年。",
            },
            "lookalikes": ["gleaners", "angelus"],
            "sister_link": "🏛️ [去巴黎卢浮宫看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看「 团圆饭」](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "primavera": {
            "habitat": "《春》（Primavera）由意大利画家桑德罗·波提切利创作，绘于约 1482 年。画作材质为杨木画板蛋彩画（Tempera on panel）。",
            "era_background": "意大利文艺复兴早期。现收藏于意大利佛罗伦萨乌菲齐美术馆。",
            "poem_or_song": "「 春天是大地最温柔的笑容」—— 中国谚语",
            "hands_on": "做一把「 春的折扇」：在纸扇上用粉色蜡笔画 3 位「 小女神」（左 / 中 / 右），再用小彩色珠子在扇子的最下沿串出 3 朵花。",
            "safety_tip": "这幅画现收藏在意大利佛罗伦萨乌菲齐美术馆。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：意大利画家（生卒 1445-1510 年）",
                "画作类型：杨木画板蛋彩画（Tempera on panel）",
                "收藏馆：意大利佛罗伦萨乌菲齐美术馆",
            ],
            "parent_qa": {
                "q": "《春》（Primavera）是用什么材质制作的？",
                "options": ["油画", "蛋彩画（Tempera on panel）", "水彩"],
                "answer": 1,
                "explain": "答对啦！《春》（Primavera）是杨木画板蛋彩画，绘于约 1482 年。蛋彩画是「 用蛋黄把颜色调和在一起」的作画方式，在意大利文艺复兴早期非常普遍。",
            },
            "lookalikes": ["lady-fan", "court-ladies"],
            "sister_link": "🏛️ [去佛罗伦萨乌菲齐美术馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看「 春天」](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
    }
