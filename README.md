# 星铁每日自动化

一个面向《崩坏：星穹铁道》的个人每日自动化项目：在用户授权的账号上，逐步实现**稳定、幂等、可恢复**的每日例行，并把经过实机验证的经验沉淀成可复用的规则与流程。

> **当前状态（2026-12-15）**：项目尚处初始化阶段，**没有正式自动化程序**。首轮每日已由代理通过桌面操作完成：每日实训 500/500、五档奖励全领、委托领取、合成一次、消耗 120 开拓力，详见[首次每日实机记录](docs/experience/2026-12-15-first-daily-run.md)。

## 当前进展

- 建立协作约定：[AGENTS.md](AGENTS.md)（目标、边界、消费护栏、完成判定、经验分层）。
- 实机跑通一次日常主流程，并校正了资料站与当前版本的数值差异。
- 将社区角色数据仓库 [Mar-7th/StarRailRes](https://github.com/Mar-7th/StarRailRes) 登记为 `third_party/StarRailRes` Git submodule，锁定 4.7 快照 `03907e79`，便于后续查询角色基础数值、技能倍率、行迹、星魂等。
- 记录首轮原始截图与实机观察，作为后续自动化的回归基线。

## 目标与边界

**先做好的核心闭环**

1. 领取每日实训达 500 活跃度，并领取所有可领档位。
2. 领取已累积的委托奖励，保持委托槽位继续累积。
3. 按配置消耗开拓力（当前版本每日实训需 120 点），默认不购买体力。
4. 输出可验证的运行结果：改了什么、消耗了什么、证据在哪里、失败时停在哪一步。

**默认不做**

- 抽卡、充值、购买、分解或出售高价值物品。
- 未经配置允许的后备开拓力、燃料、助燃券、深度沉浸器消耗。
- 绕过验证码、反作弊或管理员权限确认；游戏与自动化环境的管理员权限是后续必须正视的工程约束。

完整约束见 [AGENTS.md](AGENTS.md)。

## 项目结构

```text
.
├── AGENTS.md                         # 协作总入口与规则（入库）
├── README.md                         # 本文件（入库）
├── .gitignore                        # 忽略本地敏感运行产物与常见开发垃圾
├── .gitmodules                       # 第三方子模块地址与配置（入库）
├── docs/
│   └── experience/                   # 按日期记录实机经验（自写部分入库）
│       └── 2026-12-15-first-daily-run.md
├── third_party/
│   └── StarRailRes/                  # 第三方 Git submodule：只入库 commit 指针，不复制数据
├── artifacts/                        # 运行截图/日志，含 UID，仅本地保留
└── src/  tests/  config/             # 规划中，尚无正式代码
```

未来知识文档的目录约定（`docs/game/`、`docs/playbooks/`、`docs/experience/`）见 AGENTS.md 第 6 节。

## 快速开始

当前没有“一键运行日常”的入口；现阶段先阅读 [AGENTS.md](AGENTS.md) 和[首轮实机记录](docs/experience/2026-12-15-first-daily-run.md)。

`StarRailRes` 是独立维护的第三方数据依赖，以 Git submodule 固定上游 commit，主仓库只记录子模块地址和 commit 指针，不复制它约 2.15 GiB 的文件内容。全新克隆可用浅子模块模式：

```powershell
git clone --recurse-submodules --shallow-submodules https://github.com/huicongyao/DSH-Hokai-StarRail.git
```

已经克隆主仓库、尚未拉取子模块时：

```powershell
git submodule update --init --recursive
```

中文查询数据位于 `third_party/StarRailRes/index_min/cn/`，可先从 `characters.json` 查角色 ID，再关联技能、行迹、星魂与基础数值文件。

## 哪些文件进 Git

| 内容 | 是否入库 | 说明 |
| --- | --- | --- |
| `AGENTS.md`、`README.md`、`.gitignore`、`.gitmodules` | 是 | 小型、自写、无账号敏感信息 |
| `docs/` 下自写规则与实机记录 | 是 | 文字经验可审查、可回溯；注意不写 UID、昵称、凭据 |
| `third_party/StarRailRes/` | 仅子模块指针 | Git submodule 固定上游 commit `03907e79`；主仓库不保存约 2.15 GiB 的文件内容，使用时需初始化子模块；上游标注 AGPL-3.0 |
| `artifacts/` 原始截图/日志 | 否，已忽略 | 截图含 UID、昵称或好友信息，只留本地；公开前必须脱敏 |
| `src/`、`tests/`、配置模板、依赖清单（以后新增） | 是 | 只提交自写源码、测试与**不含密钥**的示例配置 |
| `.env`、凭据、Cookie/Token、运行状态、缓存与依赖目录 | 否 | 由 `.gitignore` 兜底 |

由于原始截图不入库，[首轮实机记录](docs/experience/2026-12-15-first-daily-run.md)中的 `artifacts/` 链接只在保留本地截图的机器上有效。

## 许可说明

本项目目前是个人实验项目，**尚未为本项目自有代码选定开源许可证**；对外发布前需要补充许可证并评估第三方许可。

- StarRailRes 为其作者维护的上游数据仓库，仓库标注 AGPL-3.0，保留其 LICENSE 与来源说明。
- 《崩坏：星穹铁道》的游戏内容、素材与商标权利归其权利人所有；本项目与米哈游无关联。
