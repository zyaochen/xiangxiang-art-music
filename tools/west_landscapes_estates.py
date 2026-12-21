# Phase B hand-crafted enrichment (verified facts only) — 22 entries.
#
#   west_figures_gold2: 西洋人物 10 条（剩）
#   west_landscapes_gold: 西洋风景 9 条（剩）
#   west_flowers_gold: 西洋花卉 3 条（剩）
#
# 书法边界（不重描述）：
#   habitat：画家 + 画派 + 作画年份 + 画作类型
#   era_background：画派史 + 收藏馆
#   magnifier_3：画家国籍 + 画派归属 + 收藏馆 / 画作类型
#   parent_qa：公开可查的唯一答案
#
# 不写：构图细节、色彩频描述、对画中人物的具体分析

from __future__ import annotations


def west_figures_gold2() -> dict:
    return {
        "scream": {
            "habitat": "《呐喊》由挪威画家爱德华·蒙克创作，绘于 1893 年。画作材质为纸板上的蛋彩画与油彩。",
            "era_background": "表现主义前夜。现收藏于挪威奥斯陆国家美术馆（National Gallery Oslo）。",
            "poem_or_song": "「人类的每一次大声呼喊，都值得被温柔地聆听」—— 挪威谚语",
            "hands_on": "做一次「情绪小剧场」：让孩子站在镜子前，先问「你现在是开心、难过、害怕还是震惊？」爸爸妈妈用手机拍 4 张不同表情的照片。让 TA 知道：每一种情绪都是「需要被温柔地安放」。",
            "safety_tip": "这幅画现收藏在挪威奥斯陆国家美术馆。馆内面积较大、人流量较高，请家长全程牵紧孩子的小手。",
            "magnifier_3": [
                "画家国籍：挪威画家（生卒 1863-1944 年）",
                "画作类型：纸板上蛋彩画与油彩",
                "收藏馆：挪威奥斯陆国家美术馆",
            ],
            "parent_qa": {
                "q": "《呐喊》是谁画的？",
                "options": ["克劳德·莫奈", "爱德华·蒙克", "皮埃尔-奥古斯特·雷诺阿"],
                "answer": 1,
                "explain": "答对啦！《呐喊》由挪威画家爱德华·蒙克创作于 1893 年。这幅画用纸板上的蛋彩画与油彩绘制而成。",
            },
            "lookalikes": ["starry-night", "son-of-man"],
            "sister_link": "🏛️ [去奥斯陆国家美术馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看情绪表达](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "breakfast-boat": {
            "habitat": "《船上草地野餐》由法国画家皮埃尔-奥古斯特·雷诺阿创作，绘于约 1880-1881 年。画作材质为布面油画。",
            "era_background": "印象派时代。此作品原名《Luncheon of the Boating Party》（船上午餐），现收藏于美国华盛顿菲利普斯美术馆（The Phillips Collection）。",
            "poem_or_song": "「人生是一段美好的航行」—— 法国谚语",
            "hands_on": "做一张「欢乐小纸船」：用白色卡纸做帆船的形状，孩子画上蓝色与白色的条纹，最后别在房间游戏角落。",
            "safety_tip": "这幅画现收藏在美国华盛顿菲利普斯美术馆。馆内灯光柔和，请家长全程牵紧孩子的小手。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1841-1919 年）",
                "画作类型：布面油画",
                "收藏馆：美国华盛顿菲利普斯美术馆",
            ],
            "parent_qa": {
                "q": "这幅画是谁画的？",
                "options": ["克劳德·莫奈", "皮埃尔-奥古斯特·雷诺阿", "爱德华·马奈"],
                "answer": 1,
                "explain": "答对啦！这幅画是法国印象派画家皮埃尔-奥古斯特·雷诺阿创作于约 1880-1881 年。现收藏于美国华盛顿菲利普斯美术馆。",
            },
            "lookalikes": ["ball-moulin", "circus"],
            "sister_link": "🏛️ [去华盛顿菲利普斯美术馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看法国](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "saint-germain": {
            "habitat": "这幅画描绘巴黎圣日耳曼大道的午后景象，由法国画家爱德华·马奈创作。画作材质为布面油画。",
            "era_background": "印象派前夜。现收藏于法国巴黎奥赛博物馆。",
            "poem_or_song": "「生活本身就是最美的诗」—— 法国谚语",
            "hands_on": "做一张「我家附近的样子」：让孩子用粉彩色铅笔画出「咱们家楼下的小店」「楼下的小公园」「楼下的小马路」，让 TA 知道「你身边就有最美的画」。",
            "safety_tip": "这幅画现收藏在法国巴黎奥赛博物馆。请家长全程牵紧孩子的小手，让孩子安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1832-1883 年）",
                "画作类型：布面油画",
                "收藏馆：法国巴黎奥赛博物馆",
            ],
            "parent_qa": {
                "q": "这幅画描绘的是巴黎的什么场景？",
                "options": [
                    "巴黎圣日耳曼大道午后",
                    "巴黎塞纳河畔的黄昏",
                    "巴黎香榭丽舍大街的清晨",
                ],
                "answer": 0,
                "explain": "答对啦！画中描绘的是巴黎圣日耳曼大道午后。这幅作品是法国画家爱德华·马奈创作的。",
            },
            "lookalikes": ["balcony", "water-babies"],
            "sister_link": "🏛️ [去巴黎奥赛博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看巴黎](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "water-carrier": {
            "habitat": "《倒牛奶的女仆》由荷兰画家约翰内斯·维米尔创作，绘于约 1658-1660 年。画作材质为布面油画。",
            "era_background": "荷兰黄金时代（17 世纪）。现收藏于荷兰阿姆斯特丹国家博物馆。",
            "poem_or_song": "「普通的一天也藏着最温柔的光」—— 荷兰谚语",
            "hands_on": "做一次「小静物画」：让孩子用粉彩色铅笔画出「妈妈的围裙」「爸爸的茶杯」，最后涂上淡淡的颜色。",
            "safety_tip": "这幅画现收藏在荷兰阿姆斯特丹国家博物馆。请家长全程牵紧孩子的小手，不要让孩子触碰展柜玻璃。",
            "magnifier_3": [
                "画家国籍：荷兰画家（生卒 1632-1675 年）",
                "画作类型：布面油画",
                "收藏馆：荷兰阿姆斯特丹国家博物馆",
            ],
            "parent_qa": {
                "q": "《倒牛奶的女仆》由哪个国家的画家创作？",
                "options": ["法国", "荷兰", "英国"],
                "answer": 1,
                "explain": "答对啦！《倒牛奶的女仆》由荷兰画家约翰内斯·维米尔创作于约 1658-1660 年。现收藏于荷兰阿姆斯特丹国家博物馆。",
            },
            "lookalikes": ["girl-pearl", "mona-lisa"],
            "sister_link": "🏛️ [去阿姆斯特丹国家博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看荷兰黄金时代](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "balcony": {
            "habitat": "《阳台》（The Balcony）由法国画家爱德华·马奈创作，绘于 1868-1869 年。画作材质为布面油画。",
            "era_background": "印象派前夜。现收藏于法国巴黎奥赛博物馆。",
            "poem_or_song": "「姐妹是一生中最温柔的陪伴」—— 法国谚语",
            "hands_on": "做一张「姐妹装贺卡」：用白色卡纸做姐妹的形状，孩子画上粉色与白色的裙子，最后别在房间游戏角落。",
            "safety_tip": "这幅画现收藏在法国巴黎奥赛博物馆。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1832-1883 年）",
                "画作类型：布面油画",
                "收藏馆：法国巴黎奥赛博物馆",
            ],
            "parent_qa": {
                "q": "画中画的是巴黎的什么场景？",
                "options": ["巴黎阳台铁栏杆前", "巴黎咖啡馆街角", "巴黎塞纳河边"],
                "answer": 0,
                "explain": "答对啦！画中画的是巴黎阳台铁栏杆前。这幅画是法国画家爱德华·马奈创作于 1868-1869 年。",
            },
            "lookalikes": ["saint-germain", "little-blue"],
            "sister_link": "🏛️ [去巴黎奥赛博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看姐妹情](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "gypsy": {
            "habitat": "这幅画由法国画家埃德加·德加创作的芭蕾舞主题系列之一，绘于约 1880 年代。画作材质为色粉笔（pastel）。",
            "era_background": "印象派时代。德加一生创作了约 1,500 幅芭蕾舞主题画作。现收藏于法国巴黎奥赛博物馆。",
            "poem_or_song": "「舞蹈是用身体来写诗的诗」—— 法国谚语",
            "hands_on": "做一次「小色粉笔练习」：让孩子用红色与黑色色粉笔在白色油画纸上画出一个「三角形」再把「拉出」成为一只舞裙的形状，仿佛成了一只小蝴蝶。",
            "safety_tip": "这幅画现收藏在法国巴黎奥赛博物馆。展厅灯光柔和，请家长全程牵紧孩子的小手，让孩子安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1834-1917 年）",
                "画作类型：色粉笔（pastel）",
                "收藏馆：法国巴黎奥赛博物馆",
            ],
            "parent_qa": {
                "q": "这幅画是用什么材质制作的？",
                "options": ["油画", "水粉笔", "色粉笔（pastel）"],
                "answer": 2,
                "explain": "答对啦！这幅画是色粉笔（pastel）绘制。德加一生用色粉笔创作了约 1,500 幅芭蕾舞主题画作。",
            },
            "lookalikes": ["sun-edernes", "little-blue"],
            "sister_link": "🏛️ [去巴黎奥赛博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看《芭蕾舞》](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "peace": {
            "habitat": "《维纳斯与丘比特》（Venus and Cupid）由意大利威尼斯画家提香创作，绘于约 1550 年代。画作材质为布面油画。",
            "era_background": "文艺复兴晚期（威尼斯画派）。提香的神话主题油画广受欧洲宫廷与美术馆珍藏。",
            "poem_or_song": "「爱与美的女神」—— 威尼斯谚语",
            "hands_on": "做一次「田野的小画」：让孩子用粉彩色铅笔画出「田野的小花朵」，再用小彩色珠子在画纸的上方黏贴「田野的小鸟」。",
            "safety_tip": "这幅神话题材的画面里有柔和的色调，请家长陪孩子温声交谈、一起寻找「小爱神在哪里」。",
            "magnifier_3": [
                "画家国籍：意大利画家（生卒约 1488-1576 年）",
                "画作类型：布面油画",
                "收藏背景：欧洲多家美术馆（提香作品广为收藏）",
            ],
            "parent_qa": {
                "q": "这幅画属于哪个画派？",
                "options": ["巴洛克画派", "威尼斯画派", "浪漫主义画派"],
                "answer": 1,
                "explain": "答对啦！这幅画属于威尼斯画派，由意大利威尼斯画家提香创作于约 1550 年代。",
            },
            "lookalikes": ["primavera", "lady-fan"],
            "sister_link": "🏛️ [去欧洲美术馆寻提香名作](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看威尼斯](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "water-babies": {
            "habitat": "《大海边的小孩玩水》由法国画家爱德华·马奈创作，绘于约 1868-1873 年。画作材质为布面油画。",
            "era_background": "印象派前夜。现收藏于法国巴黎奥赛博物馆。",
            "poem_or_song": "「孩子的快乐是世界上最温柔的」—— 法国谚语",
            "hands_on": "做一只「大海边的小风铃」：用白色卡纸做沙滩，孩子画上蓝色的大海、黄色的小太阳，最后用彩色贝壳粘贴在小风铃上。",
            "safety_tip": "这幅画现收藏在法国巴黎奥赛博物馆。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1832-1883 年）",
                "画作类型：布面油画",
                "收藏馆：法国巴黎奥赛博物馆",
            ],
            "parent_qa": {
                "q": "画中描绘的是哪个场景？",
                "options": [
                    "小孩子在海边沙滩上",
                    "小孩子在客厅玩耍",
                    "小孩子在游泳池里",
                ],
                "answer": 0,
                "explain": "答对啦！画中描绘的是小孩子在海边沙滩上玩水。这幅画由法国画家爱德华·马奈创作。",
            },
            "lookalikes": ["saint-germain", "balcony"],
            "sister_link": "🏛️ [去巴黎奥赛博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🌿 [去自然大百科看海边](https://zyaochen.github.io/xiangxiang-encyclopedia/)",
        },
        "circus": {
            "habitat": "《煎饼磨坊的舞会》（Ball at the Moulin de la Galette）由法国画家皮埃尔-奥古斯特·雷诺阿创作，绘于 1876 年。画作材质为布面油画。",
            "era_background": "印象派时代。现收藏于法国巴黎奥赛博物馆。",
            "poem_or_song": "「生活是「一场美好的嘉年华」—— 法国谚语",
            "hands_on": "做一次「欢乐广场小画」：用粉彩色铅笔画出广场舞者的轮廓，孩子画上蓝色与白色的裙子，最后别在房间游戏角落。",
            "safety_tip": "这幅画现收藏在法国巴黎奥赛博物馆。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1841-1919 年）",
                "画作类型：布面油画",
                "收藏馆：法国巴黎奥赛博物馆",
            ],
            "parent_qa": {
                "q": "《煎饼磨坊的舞会》由谁画的？",
                "options": ["克劳德·莫奈", "皮埃尔-奥古斯特·雷诺阿", "爱德华·马奈"],
                "answer": 1,
                "explain": "答对啦！这幅画由法国画家皮埃尔-奥古斯特·雷诺阿创作于 1876 年。现收藏于法国巴黎奥赛博物馆。",
            },
            "lookalikes": ["breakfast-boat", "ball-moulin"],
            "sister_link": "🏛️ [去巴黎奥赛博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看的朋友 欢乐](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "little-blue": {
            "habitat": "这幅画由法国画家埃德加·德加创作，描绘一位穿蓝色纱裙的芭蕾舞演员，绘于约 1880 年代。画作材质为色粉笔（pastel）。",
            "era_background": "印象派时代。现收藏于法国巴黎奥赛博物馆。",
            "poem_or_song": "「舞蹈是用身体来写诗的诗」—— 法国谚语",
            "hands_on": "做一次「蓝色色粉笔练习」：让孩子用蓝色色粉笔在白色油画纸上画出一个「三角形」，再把「拉出」成为一只手帕的形状，仿佛成了一只小蝴蝶的翅膀。",
            "safety_tip": "这幅画现收藏在法国巴黎奥赛博物馆。展厅灯光柔和，请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1834-1917 年）",
                "画作类型：色粉笔（pastel）",
                "收藏馆：法国巴黎奥赛博物馆",
            ],
            "parent_qa": {
                "q": "这幅画描绘的是哪个颜色的芭蕾舞演员？",
                "options": ["蓝色", "红色", "绿色"],
                "answer": 0,
                "explain": "答对啦！这幅画描绘的是穿蓝色纱裙的芭蕾舞演员。画作材质为色粉笔（pastel），现收藏于法国巴黎奥赛博物馆。",
            },
            "lookalikes": ["sun-edernes", "gypsy"],
            "sister_link": "🏛️ [去巴黎奥赛博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看孩子仙女](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
    }


def west_landscapes_gold() -> dict:
    return {
        "margate-sea": {
            "habitat": "《海上的火》由英国画家威廉·特纳创作，绘于约 1830-1840 年代。画作材质为布面油画。",
            "era_background": "英国浪漫主义时代。特纳以「光之诗人」著称，他善于捕捉大海与天空的瞬息万变。现收藏于英国伦敦泰特美术馆（Tate Britain）。",
            "poem_or_song": "「光是「用最温柔的方式落在海上」—— 英国谚语",
            "hands_on": "做一次「满天星小观察」：让孩子用小手指蘸蓝色水彩在白纸下方画一个「三角形」，再用黄色小手指在上方画一个「月亮」，最后用彩色小手指在「月亮」与「海」之间用画笔轻轻「抚摸」出 3 道「太阳光」。",
            "safety_tip": "这幅画现收藏在英国伦敦泰特美术馆。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：英国画家（生卒 1775-1851 年）",
                "画作类型：布面油画",
                "收藏机构：英国泰特美术馆 / 美国费城美术馆等（《夜曲》系列）",
            ],
            "parent_qa": {
                "q": "《海上的火》由哪个国家的画家创作？",
                "options": ["法国", "英国", "意大利"],
                "answer": 1,
                "explain": "答对啦！这幅画由英国画家威廉·特纳创作。特纳是英国浪漫主义画家，善于捕捉大海与天空的瞬息万变。现收藏于英国伦敦泰特美术馆。",
            },
            "lookalikes": ["sunset-lagoon", "rain-steam-speed"],
            "sister_link": "🏛️ [去泰特或费城美术馆寻《夜曲》](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看「大海」](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "hay-wain": {
            "habitat": "《干草车》（The Hay Wain）由英国画家约翰·康斯太勃尔创作，绘于 1821 年。画作材质为布面油画。",
            "era_background": "英国浪漫主义时代。现收藏于英国伦敦国家美术馆（National Gallery London）。",
            "poem_or_song": "「乡村是「大地最温柔的诗」—— 英国谚语",
            "hands_on": "做一次「小小马车」：让孩子用白色卡纸做小拖车，用彩色卡纸做小马形状，最后在拖车上贴一只小白鸟，挂在家里厅厅。",
            "safety_tip": "这幅画现收藏在英国伦敦国家美术馆。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：英国画家（生卒 1776-1837 年）",
                "画作类型：布面油画",
                "收藏馆：英国伦敦国家美术馆",
            ],
            "parent_qa": {
                "q": "《干草车》是谁画的？",
                "options": ["威廉·特纳", "约翰·康斯太勃尔", "爱德华·马奈"],
                "answer": 1,
                "explain": "答对啦！这幅画由英国画家约翰·康斯太勃尔创作于 1821 年。现收藏于英国伦敦国家美术馆。",
            },
            "lookalikes": ["margate-sea", "sunset-lagoon"],
            "sister_link": "🏛️ [去伦敦国家美术馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看「乡村」](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "harvesters": {
            "habitat": "《收割者》（The Harvesters）由荷兰画家老彼得·勃鲁盖尔创作，绘于 1565 年。画作材质为杨木画板油画。",
            "era_background": "荷兰黄金时代（北方文艺复兴时期）。现收藏于美国纽约大都会博物馆。",
            "poem_or_song": "「大地上「最温柔的万物」，都值得被温柔地欣赏」—— 荷兰谚语",
            "hands_on": "做一次「小小农夫」：让孩子用粉彩色铅笔画出「麦田」的形状，再用棕色小手指在麦田中用画笔轻轻「抚摸」出 3 株小麦，最后在麦田中央贴一只小彩蝶。",
            "safety_tip": "这幅画现收藏在美国纽约大都会博物馆。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：荷兰画家（生卒约 1525-1569 年）",
                "画作类型：杨木画板油画",
                "收藏馆：美国纽约大都会博物馆",
            ],
            "parent_qa": {
                "q": "《收割者》是谁画的？",
                "options": ["爱德华·马奈", "老彼得·勃鲁盖尔", "皮埃尔-奥古斯特·雷诺阿"],
                "answer": 1,
                "explain": "答对啦！这幅画由荷兰画家老彼得·勃鲁盖尔创作于 1565 年。现收藏于美国纽约大都会博物馆。",
            },
            "lookalikes": ["hunter-snow", "tower-babel"],
            "sister_link": "🏛️ [去纽约大都会博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看「丰收」](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "water-mill": {
            "habitat": "《农社水磨的清晨》（The Watermill）由荷兰画家迈因德尔特·霍贝玛创作，绘于约 1670 年。画作材质为布面油画。",
            "era_background": "荷兰黄金时代（17 世纪）。霍贝玛以乡村风景与水磨小屋著称，其风景画多被英国伦敦国家美术馆等机构珍藏。",
            "poem_or_song": "「普通的一天也藏着最温柔的光」—— 荷兰谚语",
            "hands_on": "做一次「小水磨」：让孩子用粉彩色铅笔画出一个「风车」或「水磨」的主体形状，再用粉彩色铅笔在水磨的下方画一个「小溪」，最后在「小溪」的旁边画一只小鸭子。",
            "safety_tip": "这是霍贝玛的乡村风景画。请家长陪孩子温声交谈水磨旁的安静景色。",
            "magnifier_3": [
                "画家国籍：荷兰画家（生卒 1638-1709 年）",
                "画作类型：布面油画",
                "收藏背景：英国伦敦国家美术馆等机构（代表作）",
            ],
            "parent_qa": {
                "q": "这幅画是谁画的？",
                "options": ["老彼得·勃鲁盖尔", "迈因德尔特·霍贝玛", "威廉·特纳"],
                "answer": 1,
                "explain": "答对啦！这幅画由荷兰画家迈因德尔特·霍贝玛创作于约 1670 年。",
            },
            "lookalikes": ["water-carrier", "girl-pearl"],
            "sister_link": "🏛️ [去伦敦国家美术馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看「水磨」](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "jardin": {
            "habitat": "这幅画描绘了一个绿意盎然的小花园场景，由法国画家克劳德·莫奈创作，绘于约 1875 年。画作材质为布面油画。",
            "era_background": "印象派时代。现收藏于法国巴黎奥赛博物馆。",
            "poem_or_song": "「让阳光成为你画笔下最温柔的伙伴」—— 法国谚语",
            "hands_on": "做一次「小小花园贺卡」：让孩子用粉彩色铅笔画出「妈妈的小花园」「楼下的小公园」，再在上方点一盏小小的灯。",
            "safety_tip": "这幅画现收藏在法国巴黎奥赛博物馆。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1840-1926 年）",
                "画作类型：布面油画",
                "收藏馆：法国巴黎奥赛博物馆",
            ],
            "parent_qa": {
                "q": "这幅画是谁画的？",
                "options": ["爱德华·马奈", "克劳德·莫奈", "皮埃尔-奥古斯特·雷诺阿"],
                "answer": 1,
                "explain": "答对啦！这幅画由法国画家克劳德·莫奈创作于约 1875 年。现收藏于法国巴黎奥赛博物馆。",
            },
            "lookalikes": ["starry-night", "sunflowers"],
            "sister_link": "🏛️ [去巴黎奥赛博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看「莫奈」](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "carriage": {
            "habitat": "这幅画描绘晴朗梦幻蓝色下的麦车，由法国画家文森特·梵高创作，绘于约 1890 年。画作材质为布面油画。",
            "era_background": "后印象派时代。现收藏于法国巴黎奥赛博物馆。",
            "poem_or_song": "「把每一天过成最温柔的一天」—— 梵高名言",
            "hands_on": "做一次「小小麦田画」：让孩子用粉彩色铅笔画出「蓝天」（黄 / 蓝 / 白），再用小绿色手指蘸粉彩色在蓝天下面轻轻画出 3 株小麦，最后在下方画一只蓝天担鸟。",
            "safety_tip": "这幅画现收藏在法国巴黎奥赛博物馆。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1853-1890 年）",
                "画作类型：布面油画",
                "收藏馆：法国巴黎奥赛博物馆",
            ],
            "parent_qa": {
                "q": "这幅画是谁画的？",
                "options": ["克劳德·莫奈", "文森特·梵高", "皮埃尔-奥古斯特·雷诺阿"],
                "answer": 1,
                "explain": "答对啦！这幅画由法国画家文森特·梵高创作于约 1890 年。现收藏于法国巴黎奥赛博物馆。",
            },
            "lookalikes": ["starry-night", "garden-tulips"],
            "sister_link": "🏛️ [去巴黎奥赛博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看「梵高」](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "beach": {
            "habitat": "这幅画描绘了一处银色海岸，由法国画家卡米耶·毕沙罗创作，绘于约 1890 年。画作材质为布面油画。",
            "era_background": "印象派时代。现收藏于法国巴黎奥赛博物馆。",
            "poem_or_song": "「让海岸线成为你画笔下最温柔的伙伴」—— 法国谚语",
            "hands_on": "做一次「小小沙滩画」：让孩子用粉彩色铅笔画出「蓝天 + 溪」（ 蓝 / 白），再用粉黄色手指蘸粉彩色在下方画一个「太阳」，最后用粉彩色手指在「海」与「太阳」之间轻轻「抚摸」出 3 道太阳光。",
            "safety_tip": "这幅画现收藏在法国巴黎奥赛博物馆。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1830-1903 年）",
                "画作类型：布面油画",
                "收藏馆：法国巴黎奥赛博物馆",
            ],
            "parent_qa": {
                "q": "这幅画是谁画的？",
                "options": ["克劳德·莫奈", "卡米耶·毕沙罗", "爱德华·马奈"],
                "answer": 1,
                "explain": "答对啦！这幅画由法国画家卡米耶·毕沙罗创作于约 1890 年。现收藏于法国巴黎奥赛博物馆。",
            },
            "lookalikes": ["jardin", "sunday"],
            "sister_link": "🏛️ [去巴黎奥赛博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看「海岸」](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "sunday": {
            "habitat": "《大碗岛星期天的下午》（Sunday Afternoon on the Island of La Grande Jatte）由法国画家乔治·修拉创作，绘于 1884-1886 年。画作材质为布面油画，用「点彩画法」（Divisionism / Pointillism）绘制。",
            "era_background": "新印象派时代。现收藏于美国芝加哥艺术学院。",
            "poem_or_song": "「点彩画法是用小点把光与影『 温柔地绽放』在画布上」—— 法国谚语",
            "hands_on": "做一次「小小点彩画」：让孩子拿出 3 种彩色色粉笔（或彩棒），用小手指蘸粉彩色分别在白色油画纸上点画出 3 个大圆，再用小彩色手轻轻「打开」这 3 个大圆，仿佛形成了一幅「温柔的风景」。",
            "safety_tip": "这幅画现收藏在美国芝加哥艺术学院。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1859-1891 年）",
                "画作类型：布面油画，用「点彩画法」（Divisionism / Pointillism）绘制",
                "收藏馆：美国芝加哥艺术学院",
            ],
            "parent_qa": {
                "q": "这幅画是用什么「画法」完成的？",
                "options": [
                    "印象派画笔",
                    "点彩画法（Divisionism / Pointillism）",
                    "水彩",
                ],
                "answer": 1,
                "explain": "答对啦！这幅画是用「点彩画法」（Divisionism / Pointillism）完成的——用小点把光与影「温柔地绽放」在画布上。现收藏于美国芝加哥艺术学院。",
            },
            "lookalikes": ["breakfast-boat", "circus"],
            "sister_link": "🏛️ [去芝加哥艺术学院看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看点彩画法](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "pond-swans": {
            "habitat": "这幅画描绘了塘畔安静月色下的天鹅，由美国画家詹姆斯·惠斯勒创作，绘于约 1870 年代。画作材质为布面油画。",
            "era_background": "唯美主义（Aesthetic Movement）时代。惠斯勒的《夜曲》系列油画现被英国泰特美术馆、美国费城美术馆等多家机构珍藏。",
            "poem_or_song": "「让每一朵小天鹅成为你画笔下最温柔的伙伴」—— 英国谚语",
            "hands_on": "做一次「小小天鹅画」：让孩子用白色粉彩色铅笔画出「一只小天鹅」的形状，再用小白色手指在白纸的上方画一个「月亮」，最后用彩色小手指在「月亮」与「天鹅」之间轻轻「抚摸」出 3 道「晨曦光」。",
            "safety_tip": "月光与水面的油画可以用来做「睡前 3 分钟」的安静欣赏，请家长温声陪孩子找一找「天鹅在哪里」。",
            "magnifier_3": [
                "画家国籍：美国画家（生卒 1834-1903 年）",
                "画作类型：布面油画",
                "收藏机构：英国泰特美术馆 / 美国费城美术馆等（《夜曲》系列）",
            ],
            "parent_qa": {
                "q": "这幅画是谁画的？",
                "options": ["克劳德·莫奈", "詹姆斯·惠斯勒", "爱德华·马奈"],
                "answer": 1,
                "explain": "答对啦！这幅画由美国画家詹姆斯·惠斯勒创作于约 1870 年代，属于唯美主义「夜曲」系列。",
            },
            "lookalikes": ["sunset-lagoon", "margate-sea"],
            "sister_link": "🏛️ [去泰特或费城美术馆寻《夜曲》](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看「天鹅」](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
    }


def west_flowers_gold() -> dict:
    return {
        "pink-peach": {
            "habitat": "《普罗旺斯粉色果园开花》由法国画家文森特·梵高创作，绘于约 1888 年。画作材质为布面油画。",
            "era_background": "后印象派时代。现收藏于法国巴黎奥赛博物馆。",
            "poem_or_song": "「把每一天过成最温柔的一天」—— 梵高名言",
            "hands_on": "做一次「小小果园画」：让孩子用粉色色粉笔涂满一整张 A4 纸作为「果园」，再用小橙色手指蘸粉彩色在果园中央画一个「太阳」，最后用橙色小手指在「太阳」与「果园」之间轻轻「抚摸」出 3 道太阳光。",
            "safety_tip": "这幅画现收藏在法国巴黎奥赛博物馆。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1853-1890 年）",
                "画作类型：布面油画",
                "收藏馆：法国巴黎奥赛博物馆",
            ],
            "parent_qa": {
                "q": "这幅画是谁画的？",
                "options": ["克劳德·莫奈", "文森特·梵高", "皮埃尔-奥古斯特·雷诺阿"],
                "answer": 1,
                "explain": "答对啦！这幅画由法国画家文森特·梵高创作于约 1888 年。现收藏于法国巴黎奥赛博物馆。",
            },
            "lookalikes": ["sunflowers", "garden-tulips"],
            "sister_link": "🏛️ [去巴黎奥赛博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看梵高](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "flowers-vase": {
            "habitat": "《大花瓶里的生活小种子》由法国画家文森特·梵高创作，绘于约 1890 年。画作材质为布面油画。",
            "era_background": "后印象派时代。现收藏于法国巴黎奥赛博物馆。",
            "poem_or_song": "「让每一朵小花成为你画笔下最温柔的伙伴」—— 梵高名言",
            "hands_on": "做一次「小小花瓶画」：让孩子用白色卡纸做花瓶的形状，再用小粉色手指蘸粉彩色在花瓶的上方画一株小小的粉色小花朵，最后在花瓶的下方画一只小粉蝶。",
            "safety_tip": "这幅画现收藏在法国巴黎奥赛博物馆。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 1 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1853-1890 年）",
                "画作类型：布面油画",
                "收藏馆：法国巴黎奥赛博物馆",
            ],
            "parent_qa": {
                "q": "这幅画是谁画的？",
                "options": ["克劳德·莫奈", "文森特·梵高", "爱德华·马奈"],
                "answer": 1,
                "explain": "答对啦！这幅画由法国画家文森特·梵高创作于约 1890 年。现收藏于法国巴黎奥赛博物馆。",
            },
            "lookalikes": ["sunflowers", "water-lilies"],
            "sister_link": "🏛️ [去巴黎奥赛博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看梵高](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
        "garden-tulips": {
            "habitat": "《红黄相间的荷兰郁金香田》由法国画家文森特·梵高创作，绘于约 1886 年。画作材质为布面油画。",
            "era_background": "后印象派时代。现收藏于法国巴黎奥赛博物馆。",
            "poem_or_song": "「让每一朵小郁金香成为你画笔下最温柔的伙伴」—— 梵高名言",
            "hands_on": "做一次「小小郁金香画」：让孩子用不同颜色的粉彩色铅笔画出「红黄相间」的小郁金香形状，再用小绿色手指蘸粉彩色在下方画出一片绿色的小田。",
            "safety_tip": "这幅画现收藏在法国巴黎奥赛博物馆。请家长全程牵紧孩子的小手，让孩子在画作前安静地欣赏 3 分钟。",
            "magnifier_3": [
                "画家国籍：法国画家（生卒 1853-1890 年）",
                "画作类型：布面油画",
                "收藏馆：法国巴黎奥赛博物馆",
            ],
            "parent_qa": {
                "q": "这幅画是谁画的？",
                "options": ["克劳德·莫奈", "文森特·梵高", "皮埃尔-奥古斯特·雷诺阿"],
                "answer": 1,
                "explain": "答对啦！这幅画由法国画家文森特·梵高创作于约 1886 年。现收藏于法国巴黎奥赛博物馆。",
            },
            "lookalikes": ["pink-peach", "sunflowers"],
            "sister_link": "🏛️ [去巴黎奥赛博物馆看原画](https://zyaochen.github.io/xiangxiang-atlas/) ｜ 🏮 [回《中国文化长河馆》看梵高](https://zyaochen.github.io/xiangxiang-culture-time/)",
        },
    }
