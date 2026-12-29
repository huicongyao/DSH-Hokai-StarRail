# 文档地图

先读根 [AGENTS.md](../AGENTS.md) 的硬边界，再按当前任务走一条最短路径；不必一次读完全部。`scripts/check_repo.py` 会机械检查本页是否漏链 `docs/` 下的 Markdown。

## 按任务选入口

| 我现在要… | 从这里开始 | 再读 |
| --- | --- | --- |
| 了解项目目标和现状 | [根 README](../README.md) | [架构](architecture.md)、[迭代方法](iteration.md) |
| 今天实际执行每日流程 | [每日 playbook](playbooks/daily.md) | [每日基线](game/daily-baseline.md)、[第二轮实机记录](experience/2026-12-15-evening-second-daily-run.md) |
| 用官方CUA转3D大世界镜头、朝任务箭头走位 | [持续右键转镜与走位playbook](playbooks/cua-camera-control.md) | [本次实机验证经过](experience/2026-12-20-love-ghost-robot-opening.md)；限定在原生支持右键环视的大世界 |
| 续打「嗯呢」乐园交响深潜探索 | [深潜探索playbook](playbooks/enna-arcadia-symphony.md) | [12-29实机记录](experience/2026-12-29-daily-and-event-tracking.md)；两关已验证，第三关未确认通关 |
| 核对游戏规则/数值/术语 | [游戏概览](game/overview.md) | [每日基线](game/daily-baseline.md)；限时规则查经验，不当稳定常数 |
| 打高难PVE/理解配队与机制 | [机制门禁](playbooks/pve-mechanism-review.md) | [战斗宏观地图：命途/定位/技能/星魂](game/combat-roles-and-kits.md)；具体数值读当期游戏内技能 |
| 查第三方 StarRailRes 存了什么、版本/许可是什么 | [StarRailRes 数据清单](reference/starrailres.md) | 上游 `third_party/StarRailRes/README.md`；先确认固定 commit 未升级 |
| 计划下一项改进 | [候选池](backlog.md) | [迭代流程](iterations/README.md)、[方法](iteration.md)；先在此登记/归档 active |
| 修改系统边界或加代码 | [系统架构](architecture.md) | [迭代方法](iteration.md)、[AGENTS 硬边界](../AGENTS.md) |
| 复盘某次实机/失败 | [迭代账本](iterations/README.md) | 对应日期 `experience/`；不要只读成功摘要 |

## 层级与权威顺序

1. **实机当前可见状态、官方当期公告**是事实最高优先级；文档过期时先记录并停止危险动作，再修订。
2. **根 [AGENTS.md](../AGENTS.md)**：北极星、硬边界、工作入口；保持短小，只指向下层，不放任务流水账或整张数值表。
3. **[docs/architecture.md](architecture.md)**：系统责任边界、不可违反的运行时不变量、自主性升级门槛；当前是设计基线，不是已实现声明。
4. **[docs/iteration.md](iteration.md)**：证据阶梯、迭代协议、验收、自改边界与垃圾回收；过程账本在 `iterations/`，候选优先在 `backlog.md`。
5. **L1 事实 `game/`**：稳定规则、数值、术语，带核验日期/版本/区服/来源。[overview](game/overview.md) · [daily-baseline](game/daily-baseline.md)。
6. **L2 做法 `playbooks/`**：经重复实机验证的可执行流程、停止条件、完成判定，例如 [daily](playbooks/daily.md)（手工流程，未代码化）与[官方CUA持续右键转镜/走位](playbooks/cua-camera-control.md)。
7. **L3 一手经验 `experience/`**：带日期原始观察/异常；允许不确定，不自动升格成事实。
8. **运行产物 `artifacts/`**：本地证据，含账号信息，不入 Git；文档中出现该目录链接仅在本机有效。

## 目录清单

### 架构、迭代与状态

- [architecture.md](architecture.md)：目标运行时分层、数据语义、不变量、自主级别 A0–A5。
- [iteration.md](iteration.md)：三环反馈、E0–E3 证据、Fresh Context、外环故障改进与质量基线。
- [backlog.md](backlog.md)：下一步候选与不做清单。
- [iterations/README.md](iterations/README.md)：迭代账本规则、机械检查入口。
- [iterations/_template.md](iterations/_template.md)：新计划模板（不是 active）。
- [iterations/completed/2026-12-16-harness-bootstrap.md](iterations/completed/2026-12-16-harness-bootstrap.md)：HSR-001 本轮改动的预测、验收、结果与遗留风险。

### L1 游戏事实

- [game/overview.md](game/overview.md)：游戏类型、核心循环、节奏、术语。
- [game/daily-baseline.md](game/daily-baseline.md)：每日实训任务/奖励、委托/体力规则、常见误判、来源。
- [game/combat-roles-and-kits.md](game/combat-roles-and-kits.md)：4.7的9命途、属性与队伍职责、技能组观察维度、行迹/光锥/遗器/星魂宏观区别；不含倍率、强度榜或养成建议。

### L2 手工 playbook

- [playbooks/daily.md](playbooks/daily.md)：已连续三轮实机验证的手工日常路线、默认资源策略、失败处理和完成判定。
- [playbooks/pve-mechanism-review.md](playbooks/pve-mechanism-review.md)：高难PVE开打前机制卡、实战健康检查、失败根因分类与单变量重试规则；由深层梦魇B→A348部分验证。
- [playbooks/cua-camera-control.md](playbooks/cua-camera-control.md)：官方CUA的跨任务通用手势：`drag`复位不代表转镜，改用右键down＋分步mouseMove＋up，松手后以固定参照物验收；再按任务箭头用镜头相对W/A/S/D走近F交互。已双向复现，限定于支持右键环视的大世界，不据一次性成功写成全场景保证。
- [playbooks/enna-arcadia-symphony.md](playbooks/enna-arcadia-symphony.md)：「嗯呢」乐园交响深潜探索的两关实机流程：1倍速＋ESC取消框暂停循环、同名同星场上互拖升星、五路布防与纸壳布前置；记录第一/二关结算、限时奖励领取，并明确第三节点、四星合成及终局暂停尚未验证。

### L3 实机经验（本地证据链接仅本机有效）

- [experience/2026-12-15-first-daily-run.md](experience/2026-12-15-first-daily-run.md)：凌晨首次跑通 500 路线，纠正 Wiki 活跃度数值。
- [experience/2026-12-15-evening-second-daily-run.md](experience/2026-12-15-evening-second-daily-run.md)：晚间复验、瞬时网络错误、稳定性备注。
- [experience/2026-12-15-claimable-rewards-sweep.md](experience/2026-12-15-claimable-rewards-sweep.md)：邮箱/福利/战令/归程/开场礼/成就领取明细与选择型奖励边界。
- [experience/2026-12-15-character-trial-jade.md](experience/2026-12-15-character-trial-jade.md)：角色试用与星琼小活动实测；仅阿哈试用领到 20 星琼，记录耗时和未完成项。
- [experience/2026-12-16-third-daily-run.md](experience/2026-12-16-third-daily-run.md)：第三次日常（12-16）：初始200已有两项，合成+12次藏珍之蕾，最终500全档；本轮新增星琼40、成就5、第7天专票6。
- [experience/2026-12-16-jade-source-inventory.md](experience/2026-12-16-jade-source-inventory.md)：当期活动星琼来源、公开攻略难度/耗时估计、千星城与翁法罗斯逐区宝箱实机计数；标注未盘完的旧地图，是部分清单不是全量完成证明。
- [experience/2026-12-16-cooking-kitchen-live-attempt.md](experience/2026-12-16-cooking-kitchen-live-attempt.md)：欢闹厨房完整实测：官方CUA校准、配方/数值/失败教训，最终纯官方时序**通关1-1（495/400）**并花500活动币升级水果设备；记录1-2目标800尚未完成及尚未领星琼。
- [playbooks/cooking-kitchen-official-cua.md](playbooks/cooking-kitchen-official-cua.md)：从已成功的1-1提取官方CUA权限前提、精确动作/等待表、站位陷阱、升级成本与下次Harness状态门控方案；明确标注1-2未验证。
- [experience/2026-12-17-daily-and-cooking.md](experience/2026-12-17-daily-and-cooking.md)：12-17每日从0到500、另实领成就5，累计新增星琼65；厨房1-2目标800验证升级后热键和价格表，多次尝试最高495/800、3位；记录无反馈单宏为何仍不足及库存/站位教训。
- [experience/2026-12-17-character-trials-danheng-jingyuan.md](experience/2026-12-17-character-trials-danheng-jingyuan.md)：丹恒·饮月、景元固定试用可自动通关并各实际领取星琼20（当日累计105）；记录景元初试未进战、重试沿中央W进战成功及两段式领礼盒经验。
- [experience/2026-12-17-fameroad-grade-a.md](experience/2026-12-17-fameroad-grade-a.md)：成名之路生物制品用四名活动试用角色临时编队，自动打完预热带三增益、决赛A级击穿×402，实领星琼100；退出后常驻队伍未改。附“主权选择/执行选择”边界实践。
- [experience/2026-12-18-fameroad-inverse-equation.md](experience/2026-12-18-fameroad-inverse-equation.md)：12-18凌晨（仍12-17游戏日）逆归方程改用该关四名忆灵试用角色，全自动S级击穿×655，实领星琼100及S档材料；这是当时第二关、余三关后续见下条；最终累计见最终记录。
- [experience/2026-12-18-fameroad-remaining-three.md](experience/2026-12-18-fameroad-remaining-three.md)：成名之路主播战争A385、失控玩具S1046及深层梦魇补A前阶段B296/266/230的过程证据；阶段性470/500已被补A结果取代，保留原始复盘。
- [experience/2026-12-18-deep-nightmare-sustain-fix.md](experience/2026-12-18-deep-nightmare-sustain-fix.md)：读清三增益、核验职责后重置本关预热、以第五名护盾试用位替换一名辅助；全队2067盾血线稳定，自动+左加速A348，实领30星琼及秀场5/5命运的足迹；活动星琼500全齐、当日605、本轮770。
- [experience/2026-12-19-boundary-daily.md](experience/2026-12-19-boundary-daily.md)：跨04:00边界：12-18尾班每日抢到300/500实领30；12-19新日每日星琼60＋成就5；第8节追加差分宇宙实际到账120，最终当日185、累计985（未含其他未领）。
- [experience/2026-12-19-erxiang-map-inventory.md](experience/2026-12-19-erxiang-map-inventory.md)：二相乐园客户端只读补盘：8个可选区域逐个读计数，合计39/191、缺152；纠正首版首屏漏读，强调混合计数不等于星琼。
- [experience/2026-12-19-differential-universe-audit.md](experience/2026-12-19-differential-universe-audit.md)：差分宇宙只读审计：拟合23级400/800、18–23已领，25级才见星琼120；周期积分0/18000，3600/5400/12600分档；未开局、无消耗。
- [experience/2026-12-19-differential-universe-first-run.md](experience/2026-12-19-differential-universe-first-run.md)：周期演算首局实打到4/17，天罚投票装置同谐3/3展开；结算拟合23→24、周期积分3600，一键领取实发星琼120＋深度沉浸器4，拟合24另领遗失晶块8。保留3/17暂离中间记录，未通关全17区。
- [experience/2026-12-19-differential-universe-second-run.md](experience/2026-12-19-differential-universe-second-run.md)：第二局续打到2/17结算，积分累计5400、拟合24级200/800；实领5400档遗器残骸30并纠正“星琼30”误读，本轮无新增星琼。保留1/17暂离与续打经过。
- [experience/2026-12-19-differential-universe-third-run.md](experience/2026-12-19-differential-universe-third-run.md)：第三局完成两个事件后实际击败第一位面首领，结算5/17、拟合24→25；领取25级奖励实发星琼120，周期积分到10800并发免费星轨通票等非星琼。
- [experience/2026-12-19-differential-universe-fourth-run.md](experience/2026-12-19-differential-universe-fourth-run.md)：第四局选天罚投票装置／敷衍面具·解，清两区2/17结算；积分到12600，实领周期档星琼105，拟合25级进度200/800。关闭星琼410/累计1210阶段口径。
- [experience/2026-12-19-star-pet-event-opening.md](experience/2026-12-19-star-pet-event-opening.md)：星际幻宠乐园开场/布置与碰碰赛实打；简单1/3/5胜档与困难1/2胜档各实发星琼100，共到账500，与该活动预览余量相符；困难用泡泡（连续击杀触发额外行动）＋说怪话（随机加攻/自保）连赢叽米与维利特困难版；困难3–5胜仅材料未领称号；5胜档命运的足迹1已更正图标误读。
- [experience/2026-12-19-conventional-memoirs-next-source.md](experience/2026-12-19-conventional-memoirs-next-source.md)：经旅情事记奖励进度进常时传略复核，星际幻宠100%完成剩0；选定反贪砖家（97%存档、预览剩余100休闲），读规则、追踪任务并传送到开拓之尾号；尚未开始小游戏，未新增到账。
- [experience/2026-12-19-pixel-plane-opening.md](experience/2026-12-19-pixel-plane-opening.md)：像素飞机大乱斗实机长线；资格赛夺冠→正式报名→用活动内护盾/加速组合打完正式街头比拼5/5并夺冠，职业积分3500→12000，赛事薪金10000档实领弹窗星琼50，账本更新960／跨日1760；回查常时传略进度20%、剩余190与实领50吻合，冒险任务40仍未确认。
- [experience/2026-12-20-daily.md](experience/2026-12-20-daily.md)：12-20每日实训实机；进入已200，只消耗计划内120主开拓力并临时借好友支援清12次藏珍之蕾，补齐击杀/支援任务到500，300/400/500合并到账弹窗星琼40；12-20新增40，跨日弹窗证据1800。
- [experience/2026-12-20-pixel-plane-amateur.md](experience/2026-12-20-pixel-plane-amateur.md)：12-20像素飞机业余海选全实机；解锁银色流星、重开局到最终5/5夺冠，区段4Boss失败耗1备用命；最终用信用点枪+黄桃罐头加速叠盾组合夺冠，结算加11000→23000积分，实领20000档星琼50；12-20新增90，跨日弹窗证据1850。
- [experience/2026-12-20-pixel-plane-pro-league.md](experience/2026-12-20-pixel-plane-pro-league.md)：同日职业联赛解锁；用新卡带解锁灼烧机型赛道魔术，仍选钢铁凶兽开独立新局，开局6金装火力青春王/海螺号角/留玻璃弹子、检修区得物理破解器；首战小帅满血盾166大胜；尚无新职业积分结算。
- [experience/2026-12-20-pixel-plane-pro-zone4.md](experience/2026-12-20-pixel-plane-pro-zone4.md)：职业联赛区段4续战；升级2星火力青春王、3星三角尺、3星核心与3星眼镜，黄桃罐头加速叠盾，满血3600击败咕咕王（盾3447、核心4541伤害），进入最终区段5；无新星琼结算。
- [experience/2026-12-20-pixel-plane-pro-clear.md](experience/2026-12-20-pixel-plane-pro-clear.md)：职业联赛首通夺冠；区段5满血强化加10200HP，击败绯英结算17500积分→40500/50000，实际领取30000/40000星薪金合并弹窗星琼100；12-20本会话新增190、跨日弹窗证据1950。
- [experience/2026-12-24-mech-workshop-day-end.md](experience/2026-12-24-mech-workshop-day-end.md)：**12-24游戏日收工复盘**：每日60＋股东分红Lv2/Lv4/Lv6各40＝新增180，跨日弹窗2100→2280；九单实得7814活动币、科技花6400、余1414；工坊三星、设计Lv7、升星7814/14000；三次考核、已领与未领奖励、四星足球空板待做及后续路线集中索引。
- [experience/2026-12-20-love-ghost-robot-opening.md](experience/2026-12-20-love-ghost-robot-opening.md)：爱幽灵与机器人机铠设计长线档案：已完成多张1/2/3星单、首张4星足球单（230%得2445币）、双S寒腿叔单（245%得3456币）和胆小伊摩吉（150%得411币）。**已购全属性初始+500、特殊「全都要」及重叠上限5，四星工坊可接5星订单**。已完成Jade（集成290%、力量S＋魅力S、种类≥6，得6727币）与 **特工灵灵七**（全都要整行＋橙信标×2＋橙流星×1＋紫毁灭者×2＋紫指挥官×1＋紫五格流星×1；集成270%、力量S＋能量S、毁灭者/流星/信标全满、种类6≤7、重叠4/5，实得 **5579活动币**）。累计营业额 **20853→26432/25000**，**设计Lv10**并解锁终局考核 **「勇气与爱」**（要求智力S＋力量S、战术家/先锋、集成≥280%，已进入9×9、初始45%、0/5重叠的终局棋盘；未落子未通关）。**终局考核「勇气与爱」已通关**：9×9棋盘以灰战术家×2＋橙信标×1＋橙斗士×2＋蓝先锋×3达 **集成300%、力量S＋智力S、战术家/先锋全满、重叠2/5**，获最后机铠「铁血孤狼」，工坊 **升五星、可接6星订单**，Lv10股东分红实领命运的足迹1/提纯以太2/信用点21000（**无星琼**）。婚礼收尾进行中，任务更新「与司仪对话，见证婚礼开始」，主线星琼40仍未到账不计；四档含星琼分红仍实领40×4＝弹窗证据2380，12-25每日60＋Lv8分红40＝100。活动币结算前853、实得5579，余额待主界面复核。**12-28客户端4.8：旧活动入口已关闭，星琼40未领失效；每日实训实收60（弹窗逐档10+10+40），跨日证据更新为2440星穹**；新角色耀嘉音Lv1/20，按用户要求将剩余约180主开拓力刷18次同谐行迹本，主开拓力2/300；随后用户授权备用开拓力，快捷补充约238备用＋2主再刷24次，主0/300、备用2163、尚需71；Round103再用约239备用＋1主刷8次凝滞虚影，艾莲晋阶Lv60→70；Round104再刷3次耗90备用，艾莲升至Lv80/80；Round105用库存素材把耀嘉音Lv1/20直升Lv80/80，两位新角色均80；Round106给耀嘉音装备未占用的4★同谐光锥「舞！舞！舞！」并升到Lv40/40，Round107用库存素材升满Lv80/80；Round108耀嘉音核心天赋与战技各1→10，Round109终结技1→6，Round110给艾莲核心天赋升到7/10；Round111用240（主4＋备用236）刷24次毁灭之蕾，Round112把材料用于艾莲核心天赋7→9；Round113先快速后自动刷24次毁灭之蕾（2分57秒），艾莲核心天赋升满10/10；Round114普攻1→3；Round115再刷24次毁灭之蕾（3分08秒），艾莲战技6→9；Round116再刷24次（3分44秒）战技升满10/10，主0/300、备用885；Round117狸狸送福利提交升51并实领星琼60，跨日证据2440→2500；Round118狸狸通信-畅销计划发布Vol.5–8到36级，四笔各50共实领星琼200，跨日证据2500→2700；Round119（12-29游戏日）每日实训实收60→2760，同谐之蕾12次耗主120得紫1蓝12绿18，主112/300、备用885；畅销36级，游戏内确认41级50星琼为下一档，福利仍51级90/400代币0；Round120（跨12-30零点、仍12-29游戏日）续查孤狼之血，确认先到3层制作区走廊，尚未完成、无新增星琼（仍2760）；Round121复核地图3层，制作区走廊锚点尚未解锁、需从大厅电梯/楼梯到达；Round122复核单击/双击楼层与中央标记均不能传送，F菜单需近距离出现双选项后再滚轮选，仍无新增星琼；未抽卡或星琼换体力/星琼补充。Round123（12-29游戏日、真实12-30约02:00）推进「嗯呢」乐园交响·序奏：克拉肯酒馆与站前广场先后通关（分别派出19/耗电1480、23/升星10/耗电2020），解锁格列佛探员与咔嚓仔；第三节点未确认通关。限时奖励实领升星10次档40与查看2/4篇帖子两档各40（合并弹窗80），合计 **+120**，跨日实领弹窗证据 **2760→2880**；限时奖励3/14，序奏80及第6篇帖子（5/6）、基地趣闻（1/2、1/4）等未领不计；活动电力独立，未耗主/备体力，未抽卡/充值/星琼消费。
- [experience/2026-12-20-boost-grand-prix-opening.md](experience/2026-12-20-boost-grand-prix-opening.md)：超限狂飙大奖赛入口核查；休闲剧情约1.5小时预览余200，任务千星城狂飙飞车需到P房找知更鸟/砂金；已经前往传送回海滨公园，尚未触发正式对白或到账。
- [experience/2026-12-20-reward-track-recheck.md](experience/2026-12-20-reward-track-recheck.md)：晚间奖励轨审计；货币战争晋升0/800，5级星琼120仅预览；顶部红点实为归程签到，第3日200仍绑定永久光锥选择不代选，本轮无新增到账。
- [experience/2026-12-20-differential-universe-reset-audit.md](experience/2026-12-20-differential-universe-reset-audit.md)：周期重置前约7h51；积分12600/18000、拟合25级200/800，26–30级与周期近期档不列星琼，未开新局无消耗。
- [experience/2026-12-20-pixel-plane-achievement5.md](experience/2026-12-20-pixel-plane-achievement5.md)：像素飞机首次将核心装备升到3星解锁成就最终决战兵器，实际领取弹窗星琼5；12-20新增195、跨日弹窗证据1955。
- [experience/2026-12-20-jinrenxiang-radio-achievements-audit.md](experience/2026-12-20-jinrenxiang-radio-achievements-audit.md)：为两项各5星琼的相声成就到金人巷夜市/上层/码头区实寻，公开攻略可参考但未出现台本话本F交互，未解锁不计账。
- [experience/2026-12-20-conventional-memoirs-bar-search.md](experience/2026-12-20-conventional-memoirs-bar-search.md)：反贪砖家存档入口仍先走任务找砂金；已传开拓之尾号并进入酒吧区，误触黛博拉可选闲聊后退出，未开小游戏或领星琼100。
- [experience/2026-12-20-huangquan-trial-clear20.md](experience/2026-12-20-huangquan-trial-clear20.md)：黄泉试用首轮失败重置后第二轮秘技捷径＋自动战斗通关，活动页实领星琼20；通关另解锁成就肠胃清道夫再领星琼5；12-20新增220、跨日弹窗证据1980。
- [experience/2026-12-20-astropolis-achievement-leads.md](experience/2026-12-20-astropolis-achievement-leads.md)：千星城低成本成就外部线索盘点（打沙堡、踢沙滩排球、读姓名卡、四故人重逢等），仅待验证路线，未触发不计账。
- [experience/2026-12-22-early-daily.md](experience/2026-12-22-early-daily.md)：按用户“今天只每日”限定，在12-21游戏日尾盘从0做到500；登录+收委托+12次藏珍之蕾耗120主开拓力带临时支援，清完三档星琼弹窗10+10+40=60，全领无红点后停止。
- [experience/2026-12-23-early-daily.md](experience/2026-12-23-early-daily.md)：12-22游戏日尾盘新每日从0到500；收23小时成熟委托+登录+120主开拓力带临时支援，实领60星琼，跨日弹窗累计2100。
- [experience/2026-12-24-daily.md](experience/2026-12-24-daily.md)：12-24游戏日深夜新每日0→500；满额委托＋登录＋12次藏珍之蕾耗120主开拓力带临援，三笔弹窗10+10+40=60星琼，跨日弹窗累计2160。
- [experience/2026-12-25-daily.md](experience/2026-12-25-daily.md)：升级DSH0.4.0-alpha.1后首轮12-25每日0→500全领；新CUA启动与系统输入实测、12次藏珍之蕾V耗120主开拓力带临援；三笔弹窗10+10+40=60星琼，跨日累计2280→2340。
- [experience/2026-12-28-newspaper-day-end.md](experience/2026-12-28-newspaper-day-end.md)：12-28游戏日收工复盘：每日60＋狸狸送福利60＋畅销计划四笔各50＝新增320，跨日证据2380→2700；新角色关键行迹补强；沉淀两套活动进度分离、免费发布→合并领取、先判定关卡是否支持快速再先快速后自动、V非自动寻路等经验。
- [experience/2026-12-29-daily-and-event-tracking.md](experience/2026-12-29-daily-and-event-tracking.md)：12-29游戏日：每日实训实领60，Round123「嗯呢」乐园交响两关通关并实领限时奖励120，跨日实领弹窗证据2700→2760→2880；记录克拉肯酒馆/站前广场打法、升星教学与3星果核布、第三节点未确认通关、限时奖励3/14、同谐之蕾与孤狼之血旧待办。

### 参考资料与第三方数据

- [reference/starrailres.md](reference/starrailres.md)：固定提交 `03907e79` 的 StarRailRes 工作树清单、索引文件说明、图标/图片/字体分类、来源与许可；升级 submodule 后需重清点。

## 放入哪一层

- 稳定的“游戏是什么/规则数值是什么”→ `game/`；可重复的“看到什么就做什么、如何证明完成”→ `playbooks/`；一次实机/异常/复盘→ `experience/`。
- 正在改什么、为什么改、预测和结果→ `iterations/`；未选中的改进想法→ `backlog.md`。不要在多个地方复制整张流程图或计数。
- 原始截图/日志→ `artifacts/`（忽略）；可复现的最小测试夹具如需入库必须脱敏、无账号信息，并单独评审。
- 需要改变架构/安全边界，先修订对应文档并取得用户授权；不要借“文档重构”改宽护栏。
