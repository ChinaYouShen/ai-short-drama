# 能力地图与边界

## 能力矩阵：这套包管到哪一步

这一页不教怎么写，只回答一件事：**从一句想法到能投出去的成片，中间的每一环由哪个文件负责**。找不到对应文件的能力，就是这套包还没覆盖的地方。

## 能力域总表

| 域 | 管什么 | 主文件 | 状态 |
| 一、选题与可拍性 | 想法能不能拍、观众凭什么看下去 | [story.md](story.md) | 已覆盖 |
| 二、故事结构与集纲 | 骨架、分集、每集事件与回合 | [story.md](story.md) | 已覆盖 |
| 三、人物与关系 | 欲望、动机、关系变化、称谓 | [story.md](story.md) | 已覆盖 |
| 四、资产与场景 | 服装、道具、空景板、站位 | [story.md](story.md)、[board.md](board.md) | 已覆盖 |
| 五、剧本 | 场次、动作、台词 | [story.md](story.md) |
| 五（补）、改编与拆解 | 小说改编、漫剧、参考片反拆 | [adapt.md](adapt.md) | 已覆盖 |
| 六、对白 | 容量、身份、潜台词、删水词 | [story.md](story.md) | v1.6.0 新增 |
| 七、节奏与钩子 | 集尾牵引、卡点位置、断章、反转 | [story.md](story.md)、[story.md](story.md) | v1.6.0 补强 |
| 八、审稿 | 判据、五维打分、只报告或修正 | [review.md](review.md) | v1.6.0 新增 |
| 九、分镜 | 镜头表、机位、时长、跨镜承接 | [board.md](board.md) | 已覆盖 |
| 十、图像与视频提示词 | 静帧、首尾帧、分段、多模型口径 | [story.md](story.md)、[prompt.md](prompt.md)、[prompt.md](prompt.md) | 已覆盖 |
| 十（补）、运镜选型 | 这一镜怎么动、能不能动、动了会不会打架 | [yunjing.md](yunjing.md) | v1.9.0 新增，v2.3.0 扩至 86 条 |
| 十（补二）、H3 运镜执行 | 运镜在 H3 里怎么落句、哪些要额外插件、翻车怎么改 | [yunjing-h3.md](yunjing-h3.md) | v2.3.0 新增，36 条写法与 7 条门槛 |
| 十一、武戏与特效 | 招式参数、特效主体、破坏三栏、命中条件 | [wuxi/rules.md](wuxi/rules.md)、[wuxi/vfx.md](wuxi/vfx.md) | 已覆盖，221 条 |
| 十一（补）、战力分档 | 打的是人、兵器、能量还是天地，越级怎么修 | [wuxi/tier.md](wuxi/tier.md) | v2.1.0 新增，四档 |
| 十一（补）、走位与打点 | 四锚点游斗、四维借力、六靶区轮换 | [wuxi/space.md](wuxi/space.md) | v2.1.0 新增 |
| 十一（补）、故障与改片 | 成片症状定位、局部改片、抽帧反推、版权拦截 | [wuxi/diagnose.md](wuxi/diagnose.md) | v2.1.0 新增，21 条 |
| 十一（补）、流派身体几何 | 重心、发力链、有效距离、模型易错点 | [wuxi/schools.md](wuxi/schools.md) | v2.2.0 新增，30 派 |
| 十一（补）、属性与材质 | 十八种属性的形态、三阶色、消散、对撞、画歪修法 | [wuxi/elements.md](wuxi/elements.md) | v2.2.0 新增，18 种 |
| 五（补二）、文戏场景卡 | 对峙、告白、告别、谈判、争吵、试探六类场景的节拍、落点、台词预算 | [wenxi/scenes.md](wenxi/scenes.md) | v2.4.0 新增，六卡加带台词完整示例 |
| 五（补三）、表演与活人感 | 反向表演三技巧、六拍情绪、克制表演词库、AI 易崩替代拍法、性格标记 | [wenxi/acting.md](wenxi/acting.md) | v2.5.0 新增 |
| 九（补）、构图与运镜边界 | 情绪到构图、构图雷区 A/B、构图衔接、运镜三问、难度三档、竖屏 | [composition.md](composition.md) | v2.5.0 新增 |
| 四（补）、场景四面方位 | 环形方位表、三层视觉锚点、光线随方位换算、相连场景过渡图 | [scene-360.md](scene-360.md) | v2.5.0 新增 |
| 十（补三）、画风拆解 | 签名特征、八维拆解、适配后缀与强度档、验收校准 | [style.md](style.md) | v2.5.0 新增 |
| 十二、成片反拆 | 从参考片拆剧情、逐镜与风格 | [story.md](story.md) | v1.6.1 新增 |
| 十三、预算与交付 | 生成次数、素材上限、确认关卡、止损 | [cost.md](cost.md) | v1.6.0 新增 |

跨域的四个公共件：

| 公共件 | 作用 | 位置 |
| 开工单 | 交付物、模型、平台、素材作用，一次问清 | [brief.md](../templates/brief.md) |
| 连续性台账 | 伏笔、人物、道具、规则四账 | [continuity-ledger.md](../templates/continuity-ledger.md) |
| 参考素材清单 | 每个素材只承担一种职责 | [reference-manifest.md](../templates/reference-manifest.md) |
| 机器校验 | 字段、时间码、时长、台词、主色、特效 | `scripts/validate.py`、`scripts/audit_vfx.py` |
| 跨文档对账 | 镜号、时间码、镜长、资产引用、台词逐字 | `scripts/consistency.py` |
| 平台口径 | 四档变现、开场与结尾公式 | [cost.md](cost.md) |

## 三条使用原则

1. **按产物调用，不按顺序跑**。用户要一集剧本，就只给剧本，不顺手把分镜也做了。
2. **缺环要显式说**。某项能力没有对应文件时直说「这块没覆盖」，不要用通用话术糊过去。
3. **一个域一个文件**。规则重复写两份，改起来必然打架；公共规则放公共件，域内规则放域文件。
