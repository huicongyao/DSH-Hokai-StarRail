# 星铁日常助手

一个面向《崩坏：星穹铁道》的个人实验项目：在用户授权的账号上，从可审计的每日例行起步，把重复操作与可验证的决策逐步交给自动化，并沉淀为可复盘、可回归的游戏知识与工程约束。

> **当前状态（2026-12-16）**：处于知识基线＋手工实机验证阶段，**尚无游戏自动化运行时代码**。代理已手工完成 12-14、12-15（两次）、12-16 日常；另做过可领奖励清扫、星琼小活动实测和 12-16 星琼来源/地图首版盘点。现在增加了面向后续开发的架构边界、迭代账本与确定性文档检查。

## 先看哪里

- 新上下文/智能体：先读 [AGENTS.md](AGENTS.md)（短入口、目标与硬边界），再按任务从 [文档地图](docs/README.md) 选路。
- 想了解架构和迭代：读 [系统架构](docs/architecture.md)、[迭代方法](docs/iteration.md) 与 [候选池](docs/backlog.md)。
- 想实际做一天日常：读 [每日 playbook](docs/playbooks/daily.md)（手工流程）。
- 想理解命途/队伍职责或准备高难PVE：先读 [战斗宏观地图](docs/game/combat-roles-and-kits.md)，开打前过一遍 [高难PVE机制门禁](docs/playbooks/pve-mechanism-review.md)。

## 当前进展

- 三轮手工实机跑通日常：500/500 活跃度、五档奖励、委托、一次计划内合成、消耗 120 主开拓力；记录见 [首轮](docs/experience/2026-12-15-first-daily-run.md)、[第二轮](docs/experience/2026-12-15-evening-second-daily-run.md)、[12-16 第三次](docs/experience/2026-12-16-third-daily-run.md)。据此形成首版手工 [daily playbook](docs/playbooks/daily.md)。
- 做过一次已获得奖励清扫，并保留用户选择型奖励：邮件、貘狸福利、战令免费奖励、回归通用奖励、开场签到/外观、成就等，详见[清扫记录](docs/experience/2026-12-15-claimable-rewards-sweep.md)。
- 试过星琼小活动：完成星神★阿哈试用并领取星琼 ×20；黄泉试用禁止自动且手动未通关。完整经历与投入产出见[角色试用实测](docs/experience/2026-12-15-character-trial-jade.md)。
- 12-16 新增星琼45（每日新领40＋成就5）、第7天星轨专票6；完成当期活动难度/耗时初评及千星城/翁法罗斯逐区宝箱盘点，未完成部分见[星琼来源盘点](docs/experience/2026-12-16-jade-source-inventory.md)。
- 纯官方 CUA 经校准后通关欢闹厨房1-1：**495/400、124%、4位顾客**，用活动内500像素金币升级水果设备，并领取限时里程碑实际到账 **星琼×120**（当日确认到账累计165）；可复用官方时序与失败教训见[厨房实测](docs/experience/2026-12-16-cooking-kitchen-live-attempt.md)和[官方CUA playbook](docs/playbooks/cooking-kitchen-official-cua.md)。1-2目标800尝试0/800失败，整话/余下奖励未完成。
- 12-17游戏日再次从0完成每日实训500/500并实领每日 **星琼60**、成就 **5**、丹恒·饮月与景元试用各 **20**。成名之路五关星琼档全领 **500星琼**：生物A100、逆归S100、主播A100、深层先B70后换护盾试用位再A348实领30、失控S100；秀场明星5/5已领命运的足迹×1。该游戏日最终实领 **605星琼**、本轮有弹窗累计新增 **770星琼**。委托4项已领并重新派遣，主开拓力300→180；欢闹厨房1-2最高495/800未获活动星琼。详见[每日与烹饪](docs/experience/2026-12-17-daily-and-cooking.md)、[角色试用](docs/experience/2026-12-17-character-trials-danheng-jingyuan.md)、[生物制品A](docs/experience/2026-12-17-fameroad-grade-a.md)、[逆归方程S](docs/experience/2026-12-18-fameroad-inverse-equation.md)、[余下三关阶段](docs/experience/2026-12-18-fameroad-remaining-three.md)、[深层补A复盘](docs/experience/2026-12-18-deep-nightmare-sustain-fix.md)。
- 12-18游戏日尾盘（12-19 03:55左右）赶上最后几分钟从0做到 **300/500**，实领星琼 **30**、4项委托各56材料并自动重启；04:00刷新后12-19新日04:07前已完成 **500/500**：登录＋12次藏珍之蕾耗120体力并带好友支援，开启自动/加速；击杀/体力/支援任务使活跃封顶500，五个未领礼盒合并到账 **星琼60**。另领新成就「不可战胜的夏天」**星琼5**。差分宇宙之前12-19已确认 **65**、跨日累计865；之后周期演算首局实领120，第三局拟合等级 **24→25**领25档 **星琼120**，第四局清两区结算使周期积分到12600并实领 **星琼105**；星际碰碰赛简单1/3/5胜档各实领 **星琼100**，换泡泡＋说怪话后连续实胜困难叽米与困难维利特，领困难1/2胜档各 **星琼100**。之后用活动内钢铁凶兽护盾组合实际完成像素飞机正式街头比拼5/5夺冠，职业积分3500→12000，赛事薪金10000档实领弹窗 **星琼50＋养成材料/信用点**。最新12-19最终 **960**、累计 **1760星琼**。详见[跨日实测](docs/experience/2026-12-19-boundary-daily.md)与[像素飞机夺冠领取](docs/experience/2026-12-19-pixel-plane-opening.md)。
- 12-19晨补盘二相乐园8个可选区域合计 **39/191、缺152**；随后实际开打差分宇宙**周期演算**：难度V，首局清到4/17结算，拟合 **23→24**、周期积分 **0→3600/18000**，实领 **星琼×120、深度沉浸器×4**，另领拟合24级遗失晶块×8。第二局到2/17结算，再得解锁20、积分1800、拟合200，累计 **5400/18000、拟合24级200/800**；5400档实领遗器残骸30非星琼——已纠正早期预览误读。第三局星空寓言家展开，完成两个事件并实际 **击败第一位面Lv88首领**，在5/17结算：解锁60、积分5400、拟合300＋300，**拟合24→25**并实领25档 **星琼120**；周期7200–10800实领星轨通票1、助燃券50、信用点300000等非星琼，票未用未抽卡。第四局选天罚投票装置／敷衍面具·解，清两区 **2/17**结算：解锁20、积分1800、拟合200，本局方程未展开；累计周期积分 **12600/18000**、拟合25级进度 **200/800**，实领12600档 **星琼105**。四局均非完整通关全周期；当前周期1800–12600七档已勾，14400以后仅材料/道具。详见[二相乐园盘点](docs/experience/2026-12-19-erxiang-map-inventory.md)、[首局120](docs/experience/2026-12-19-differential-universe-first-run.md)、[第二局纠正](docs/experience/2026-12-19-differential-universe-second-run.md)、[第三局120](docs/experience/2026-12-19-differential-universe-third-run.md)、[第四局105](docs/experience/2026-12-19-differential-universe-fourth-run.md)。
- 从“不断追加经验”改为有归属的信息架构：短入口 `AGENTS.md`、L1 游戏事实、L2 做法、L3 原始经验、在飞迭代账本和候选池各有单一职责。
- 加入标准库实现的文档传感器与检查器回归测试：`scripts/check_repo.py`、`tests/test_check_repo.py`；提供 pre-commit 与 GitHub Actions 作为本地/远端兜底。检查只守护仓库约定，不等同于游戏行为正确。

## 目标与边界

**先做好的核心闭环**：每日实训达到 500 并领完可达奖励 → 及时收委托且保持继续累积 → 按计划消耗 120 主开拓力 → 产出前后状态与终态证据。刷本去向、区服/时区、可消耗资源尚未完全确认，实现前必须由显式配置决定。

**后续方向**：角色养成规划（只建议，不自动消费）、全地图探索补漏、高难副本配队/排轴。先做只读观察与干跑，再按 [自主性等级](docs/architecture.md#5-自主性逐步升级) 晋级；不跳级写“全自动”。

**默认不做**：抽卡/跃迁、充值/购买、商店兑换、分解/出售、用星琼换体力、消耗稀有素材、游戏外社区签到及任何绕过正常客户端的操作。完整红线与用户待确认项见 [AGENTS.md](AGENTS.md)。

## 项目结构

```text
.
├── AGENTS.md                 # 短入口：目标、硬边界、最少工作协议、导航
├── README.md                 # 人类入口与本轮进展
├── docs/
│   ├── README.md             # 完整文档地图与阅读路线（由检查器防漏）
│   ├── architecture.md       # 运行时边界、不变量、自主升级阶梯
│   ├── iteration.md          # 证据阶梯、三环反馈、自改边界、质量基线
│   ├── backlog.md            # 候选改进/停放项（不是已完成承诺）
│   ├── iterations/           # active / completed 迭代账本与模板
│   ├── game/                 # L1 带日期/版本/来源的稳定游戏事实
│   ├── playbooks/            # L2 经重复实机验证的做法
│   ├── experience/           # L3 按日期沉淀的实机观察
│   └── reference/            # 第三方数据实际清单与参考
├── scripts/check_repo.py     # 纯标准库仓库传感器（地图/链接/隐私/迭代状态）
├── tests/                    # 检查器自身的回归测试
├── .githooks/pre-commit      # 本地提前反馈（需显式启用）
├── .github/workflows/        # 每次 push/PR 的远端文档门禁
├── artifacts/                # 原始运行证据，含账号信息，仅本地保留（忽略）
└── third_party/StarRailRes/  # 第三方数据 submodule，只存上游 commit 指针
```

历史实机文档中的 `artifacts/` 链接只在保留原图的机器上有效；公开仓库不含这些图。

## 快速开始与验证

先读 [文档地图](docs/README.md)。仓库检查只依赖 Python 3.11+ 标准库，在仓库根目录执行：

```powershell
python scripts/check_repo.py
python -m unittest discover -s tests -v
git config core.hooksPath .githooks   # 可选：启用本地 pre-commit；CI 不依赖它
```

检查通过后的交付仍须区分：实机已验证 / 仅文档或资料 / 尚未验证。游戏操作还没有可运行入口，不要从包含坐标的手工记录里直接编造一个自动脚本。

## 第三方数据依赖

`StarRailRes` 是独立维护的第三方数据仓库，以 Git submodule 固定上游 commit `03907e79`（2026-12-15 核验，标注 AGPL-3.0）。主仓库只记录地址和 commit，不复制上游文件；它是只读参考，不并入项目自有知识或执行路径。固定提交实际存了什么（字体、图标、图片、索引的范围与数量）见 [StarRailRes 数据清单](docs/reference/starrailres.md)。

全新克隆可浅拉取子模块；主仓库已克隆时执行第二条：

```powershell
git clone --recurse-submodules --shallow-submodules https://github.com/huicongyao/DSH-Hokai-StarRail.git
git submodule update --init --recursive
```

中文查询数据位于 `third_party/StarRailRes/index_min/cn/`；使用和再分发遵循上游许可。

## 哪些文件进 Git

| 内容 | 是否入库 | 说明 |
| --- | --- | --- |
| `AGENTS.md`、`README.md`、`docs/` 自写文档、脚本/测试/钩子 | 是 | 小、可审查、无账号敏感信息；正文不写 UID、昵称、凭据 |
| `third_party/StarRailRes/` | 仅子模块指针 | 固定上游 commit；不复制上游文件内容 |
| `artifacts/` 原始截图/日志 | 否，已忽略 | 可能含 UID、昵称、好友信息；仅本地证据，公开前必须脱敏 |
| `.env`、凭据、运行状态、缓存与依赖目录 | 否 | 由 `.gitignore` 兜底；运行账本未来放仓库外或忽略目录 |

## 许可说明

本项目目前是个人实验项目，**尚未为本项目自有代码选定开源许可证**；对外发布前需补充许可证并评估第三方许可。

- StarRailRes 为其作者维护的上游数据仓库，保留其 LICENSE 与来源说明。
- 《崩坏：星穹铁道》的游戏内容、素材与商标权利归其权利人所有；本项目与米哈游无关联。
