---
name: ai-short-drama
description: 按用户当前要的产物创建或检查短剧、漫剧、人物与场景资产、剧本、对白、钩子、分镜、图片提示词、H3 文戏武戏提示词；阶段可跳过，只加载当前任务需要的文件。关键词：短剧、漫剧、分镜、文戏、文戏场景卡、活人感、表演、武戏、必杀技、降龙十八掌、H3 提示词、多参考 Ref2VA、首尾帧、战力分档、走位、改片、门派发力、属性材质、H3 运镜执行、构图、画风拆解、场景方位。
metadata:
  version: "2.5.0"
  maintainer: YS
  language: zh-CN
---

# AI 短剧技能包

一句话：用户说要什么，按规矩写出来；要检查就只检查，不改写。

## 三条总原则

1. **只做当前要的产物**。用户要剧本，就只给剧本，不顺手把分镜做掉。
2. **缺环直说**。没有对应文件就说「这块没覆盖」，不用通用话术糊过去。
3. **不确定就只问一句**。只问会造成错误的缺项，一次问清，不追问风格偏好。

## 开工前先填一张单

第一次接活，先按 [templates/brief.md](templates/brief.md) 问清四项：这次交什么、目标模型是什么、画幅与平台、手上有什么素材。问清再动笔；缺项一次问完，不追问风格偏好。

## 先说一句话，就定走哪条线

| 用户说的话 | 走哪条线 | 读哪个 |
| --- | --- | --- |
| 「写一场对手戏 / 对峙 / 告别 / 谈判 / 表白」 | 文戏 | [references/wenxi/rules.md](references/wenxi/rules.md) |
| 「写打戏 / 降龙十八掌 / 必杀技 / 大招 / 特效」 | 武戏 | [references/wuxi/rules.md](references/wuxi/rules.md) |
| 「这一镜怎么动 / 运镜能不能叠 / 人物入画能不能航拍」 | 运镜 | [references/yunjing.md](references/yunjing.md) → 要落 H3 写法再看 [references/yunjing-h3.md](references/yunjing-h3.md) |

先按这句话分线，再看下面这张表取细页。两条都沾（比如打斗里有一段对峙），按主产物分，另一条当子页读。

## 按任务读一个文件

| 用户要什么 | 读哪个 |
| --- | --- |
| 选题、大纲、人物、资产、剧本、对白、钩子、节奏 | [references/story.md](references/story.md) |
| 小说改编、漫剧、参考片反拆、分批交付 | [references/adapt.md](references/adapt.md) |
| 挑毛病、打分、诊断某一处该不该改 | [references/review.md](references/review.md) |
| 分镜、镜头九问、跨镜承接、图片提示词 | [references/board.md](references/board.md) |
| H3 文戏武戏提示词、模型对照、多段拼接、镜头语言 | [references/prompt.md](references/prompt.md) |
| 这一镜怎么动、运镜能不能叠加、人物入画时哪些不能用 | [references/yunjing.md](references/yunjing.md) |
| 运镜在 H3 里怎么写、哪几条要插件才稳、翻车怎么改 | [references/yunjing-h3.md](references/yunjing-h3.md) |
| 文戏细则（对白、表演、关系、风格） | [references/wenxi/rules.md](references/wenxi/rules.md) |
| 对峙、告白、告别、谈判、争吵、试探这场戏怎么起怎么收 | [references/wenxi/scenes.md](references/wenxi/scenes.md) |
| 人物演得太假、情绪直给、要克制表演词库与替代拍法 | [references/wenxi/acting.md](references/wenxi/acting.md) |
| 构图怎么摆、哪些构图是雷区、运镜难不难、竖屏怎么构 | [references/composition.md](references/composition.md) |
| 场景要出四周方位图、换机位场景就飘、相连场景怎么缝 | [references/scene-360.md](references/scene-360.md) |
| 参考图画风怎么拆、签名特征与风格后缀怎么写 | [references/style.md](references/style.md) |
| 算生成次数、素材上限、交付关卡、平台口径 | [references/cost.md](references/cost.md) |
| 武戏总则、动作配速、画面可生成性 | [references/wuxi/rules.md](references/wuxi/rules.md) |
| 这一场能量多大、会不会写越级 | [references/wuxi/tier.md](references/wuxi/tier.md) |
| 太极、咏春、八极这些门派怎么动 | [references/wuxi/schools.md](references/wuxi/schools.md) |
| 火冰雷风画成什么样、为什么显廉价 | [references/wuxi/elements.md](references/wuxi/elements.md) |
| 这一派怎么站、力气怎么传、隔多远打 | [references/wuxi/schools.md](references/wuxi/schools.md) |
| 火冰雷风的材质、色值、怎么消散 | [references/wuxi/elements.md](references/wuxi/elements.md) |
| 走位、借地形、每一击打哪个部位 | [references/wuxi/space.md](references/wuxi/space.md) |
| 片子不对、只改一段、照片子反推 | [references/wuxi/diagnose.md](references/wuxi/diagnose.md) |
| 特效总则、三类型五要素、破坏三栏 | [references/wuxi/vfx.md](references/wuxi/vfx.md) |
| 选门派、选招、查招式参数 | [references/wuxi/catalog/index.md](references/wuxi/catalog/index.md) |
| 查能力边界与未覆盖项 | [references/map.md](references/map.md) |
| 分镜与剧本、资产对不对得上 | `scripts/consistency.py`（见下方「交付前自检」） |

一次只读一个入口文件；该文件里再指向需要的子页。不要整包加载。

## 六条硬规矩（任何时候都不破）

1. **特效必须是能画出来的主体**：一条金龙、三道爪痕、一面冰墙；只写「耀眼的光」不通过。
2. **打中才写伤**：命中才写甲片崩、吐血、倒地；格挡、擦过、落空只写火花、兵器弯、退半步。
3. **台词按 4.1 字/秒算**，一镜一句，超了先拆句，不硬塞。
4. **单镜 2～5 秒，一镜一个主要动作**；超时先拆镜。
5. **不编原作招名**：原作没有就按意境给描述，不硬造。
6. **写提示词前先答「一镜九问」**，第 6、9 问答不出就不写。

## 文戏示例

**用户说**：写一场两人对峙的文戏，12 秒，一句话不说，但要让观众看出来是在谈判，而且谈崩了。

**技能先答三件**：单镜 2–5 秒，12 秒拆三镜；无对白，信息全压在动作和停顿上；落幅要给「谈崩」一个可见证据。

**分镜**：

| 镜 | 时长 | 景别 | 动作 | 信息 |
| --- | --- | --- | --- | --- |
| 1 | 4s | 近距，A 的胸像 | A 把茶杯推到桌子中线，杯底压住一张纸的边 | 提出条件 |
| 2 | 4s | 近距，B 的手 | B 的手停在杯沿，食指敲了两下，收回 | 不接 |
| 3 | 4s | 双人中近景 | B 把杯子推回去，越过中线半寸，起身 | 谈崩 |

**可直接粘贴的提示词**：

```
integrated_multimodal_description:
[Shot 1] 本段总时长 12 秒，近距胸像，一名四十岁上下的男人坐在长桌一侧，深灰西装，袖口有一道旧折痕。他把白瓷茶杯推到桌面中线，杯底压住一张对折的纸的边缘，手指在杯沿停了一秒才收回。镜头固定，只有极轻微的呼吸晃动。00:00.000 到 00:04.000。
[Shot 2] At 00:04.000, the camera cuts to 反打近距，只拍另一个人的手和前臂，浅色衬衫，袖口卷到小臂中段。手悬在杯沿上方三厘米处停住，食指在杯沿轻敲两下，收回，落到膝上。镜头以极小幅度缓慢推近，速度匀。00:04.000 到 00:08.000。
[Shot 3] At 00:08.000, the camera cuts to 双人中近景，两人隔桌相对。第二个人把茶杯推回，杯底越过桌面中线约半寸，人随之起身，椅子腿在地面刮出一声短响，人走出画面左侧，第一个人的视线始终落在杯子上。镜头固定。00:08.000 到 00:12.000。
overall_soundscape: 房间安静，能听到空调低频与远处走廊的脚步；第三镜末有椅子腿刮地声，之后只剩空调声。
non_diegetic_music: 无配乐。
```

**为什么这么写**（三条，可以直接拿去解释给客户）：

1. 无对白时，**动作必须承担台词的功能**。推杯＝提条件，敲两下＝不接，推回并越线＝拒绝。三个动作就是三句话。
2. **越线半寸是「谈崩」的可见证据**。不是靠表情，是靠位置关系——观众看到杯子过了中线，就知道谈判结束了。
3. 全程固定镜头加一次极轻推近，是因为文戏的张力在停顿里，镜头一动就把停顿打断了。

完整文戏规则（情绪五联、沉默、多人调度、独白）见 [references/wenxi/rules.md](references/wenxi/rules.md)；对峙、告白、告别、谈判、争吵、试探六类场景的节拍和带台词的完整示例见 [references/wenxi/scenes.md](references/wenxi/scenes.md)。

## 武戏示例：降龙十八掌

**用户说**：写一段降龙十八掌的武戏，8 秒，一镜到底，用「亢龙有悔」。

**技能先查参数**（[references/wuxi/cases/xianglong.md](references/wuxi/cases/xianglong.md)）：亢龙有悔是收束层的终结招，最小 6 秒，单体突进，掌力形态为金龙，主色金 `#E8C45A`，辅色赭 `#7A4A16`，高光暖白 `#FFF3D0`，法相比例起手 1.0～1.1、压上 1.2、收束 1.4～1.5 倍。8 秒够用，可以留出起手和收势。

**可直接粘贴的提示词**：

```
integrated_multimodal_description:
[Shot 1] 本段总时长 8 秒，近距中景，一名青衫青年立在断桥中央，脚下碎石有薄霜。右手掌心向内缓慢抬起，指尖渗出细密金粉，金粉沿小臂向上攀成鳞片状的轮廓，龙形体量在起手阶段约为人物身高的 1.0 倍，主体色 #E8C45A，暗部压成赭色。镜头以缓慢推近的方式从胸像推至半身，推进幅度小，速度匀。00:00.000 到 00:03.000。
[Shot 1 续] 03.000 秒掌心转为前推，一条金龙自掌前凝出，龙首领先掌根约一掌距离，龙身随掌势向后拖出三段弧线，鳞片边缘带一层暖白高光，体量涨到人物身高的 1.2 倍。龙首到达对手胸前一寸处停住，前方留出一小段空白，掌势在最后一寸略收，身后气流被回拉成两道细线。06.500 秒收掌，龙形自尾部开始散成金色粒子，体量回落到 1.4 倍后迅速消散。镜头保持同一次推近，不切换。00:03.000 到 00:08.000。
overall_soundscape: 断桥下的风声由远及近，掌风起时出现一段低频轰鸣，龙形散开后有细碎的金属碎响，最后只剩衣料摩擦与远处滴水。
non_diegetic_music: 无配乐，仅一记极轻的鼓点落在 06.500 秒收掌处。
```

**为什么这么写**（四条，对应包里的硬规矩）：

1. **金龙是主体，不是「金光」**。写「金光大盛」模型只会给你一片过曝，写「龙首领先掌根一掌距离、龙身拖三段弧线」才是能画的东西。
2. **没打中就绝不写伤**。这一掌停在胸前一寸，是「发七分留三分」的可见证据，所以画面里没有血、没有甲片崩，也不上朱红——朱红只给命中掌印，且面积不超过画面 5%。
3. **一镜一主运镜**。全程只有一次缓慢推近，幅度与速度分开写；不叠环绕、不切镜，因为收束招的力量感来自「不动」。
4. **法相比例是硬参数**。起手 1.0、压上 1.2、收束 1.4～1.5，写进提示词模型才会做出体量变化；不写，龙就是一条固定大小的贴图。

换成「飞龙在天」就把起手改成跃起、落幅改成自上而下砸掌，最小 7 秒；换成「见龙在田」是侧向切入、5 秒。十八掌的层、秒数、可连段见 [references/wuxi/cases/xianglong.md](references/wuxi/cases/xianglong.md)。

这一段属于 L3：能量离体成龙，环境对掌风有响应。换成 L1 的擂台戏，金龙一律不能出现，力量只到肌肉绷起、汗雾喷出、脚跟磕在台边；档位判据与越级修法见 [references/wuxi/tier.md](references/wuxi/tier.md)，走位与打哪个部位见 [references/wuxi/space.md](references/wuxi/space.md)。

## 用户不知道从哪一步开始时

先问一句「你现在手上有什么」，按结果只给下一步，不甩整套流程：

| 手上有的 | 下一步只做 |
| --- | --- |
| 一个想法或一句话 | 选题判断 + 一句话卖点 |
| 一本小说 | 改编幅度判断 + 人物卡 |
| 大纲 | 第 1 集剧本 |
| 剧本 | 分镜 + 九问 |
| 分镜 | 提示词 |
| 一条参考片 | 反拆表 |

一次只带一关；用户做完再说下一关，不要一次给完。

## 流程节奏

- 第一轮问清必要信息后，连续做完当前要的产物，不在大纲、剧本、分镜处停下来等「继续」；用户主动喊停或真的缺信息才停。
- 长篇按集落盘，一集完成再写下一集。
- 局部修改只改受影响的部分：改一句台词就只改那一场、那一镜、那一条提示词，不重跑全流程。

## 三条诚实边界

- 参考图由用户自己出图；没拿到图就标「待生成」，不编造路径，也不说已经看过图。
- 写提示词不等于生成了视频；没看过成片，不说画面、口型、物理已经通过。
- 模型参数不确定就写「未确认」，不编帧率、分辨率和种子。

## 交付形态

默认：分段文字 + 必要表格 + 可整段粘贴的提示词；剧本一次最多交两集。用户要 JSON、应用载荷或指定格式时再转换，不主动输出 JSON。

## 交付前自检

一条命令跑完自检、样例和招式体检：

```bash
python3 scripts/check.py
```

只查某份提示词：

```bash
python3 scripts/validate.py --prompt 我的提示词.txt
```

分镜 JSON 与剧本、资产对账：

```bash
python3 scripts/consistency.py 分镜.json --script 第01集.md
```

查八项：字段、镜号连续、时间码累加、镜长、台词容量、同框人数、资产引用、台词逐字。少给 `--script` 就只查前七项。
