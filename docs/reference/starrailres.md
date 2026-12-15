# StarRailRes 第三方数据清单

- **整理日期**：2026-12-16（本地实际检出内容清点）
- **对象**：git submodule `third_party/StarRailRes`，上游 <https://github.com/Mar-7th/StarRailRes>
- **固定提交**：`03907e798b46f9eb109a1f882055cdf49ce3d374`（上游提交日期 2026-11-12，提交说明 `Update to version 4.7`）
- **版本标记**：上游 `info.json` 自报 `{"version":"4.7.0","folder":"index_min","timestamp":1794413023}`，时间戳换算为 2026-11-12 00:03:43 +08:00
- **许可文件**：上游自带 `LICENSE`，标注 GNU Affero General Public License v3；使用、分发或再加工前按上游许可评估，不把第三方资源当成本项目原创内容。
- **定位**：只读参考资料；主仓库只固定上游 commit 指针，不收录这些资源文件，也不让它们进入执行路径。以下清单是**固定提交的快照**，升级 submodule 后要重新清点。

## 工作树实存内容

按本地检出目录的文件扩展名与表观大小统计（不含 `.git` 元数据和版本历史对象；大小取整，仅用于判断资源量级）：

| 目录 | 数量与格式 | 表观大小 | 内容 |
| --- | --- | ---: | --- |
| `font/` | 14 个 `.ttf` | 26.4 MiB | 上游附带的数字/展示字体与多语言字体：`ChimeraNumber`、`FirstWorld`、`SecondWorld`、`ThirdWorld`、`FourthWorld`、`MatchThreeNumber`、`MuseumNumber`、`RPG_CN`、`RPG_JP`、`RPG_KR`、`RPG_TH`、`RPG_TR`、`RPG_VI`、`TheHelta` |
| `icon/` | 4492 个 `.png` | 89.8 MiB | 图标素材，分为 14 类（明细见下） |
| `image/` | 638 个 `.png` | 896.1 MiB | 较大的立绘/预览图片，分为 5 类（明细见下） |
| `index_min/` | 312 个 `.json` | 69.4 MiB | 压缩版索引：13 种语言 × 24 个 JSON/语言 |
| `index_new/` | 312 个 `.json` | 103.5 MiB | 新版索引（上游 README 称 `index_new`）：同样是 13 种语言 × 24 个 JSON/语言，与 `index_min` 文件名集合一致 |

上述五类目录合计 5768 个数据/素材文件、表观大小约 1185 MiB。根目录另有 `README.md`、`LICENSE`、`.gitignore`、`info.json` 四个文件，没有本项目可执行源码，也没有上游旧 README 所列的 `guide/` 目录（在固定提交的目录树中不存在）。

## 索引文件（`index_min/` 与 `index_new/`）

两种索引都包含 13 个语言目录：`cht`、`cn`、`de`、`en`、`es`、`fr`、`id`、`jp`、`kr`、`pt`、`ru`、`th`、`vi`。每个语言目录实际有 24 个 JSON：

| 文件 | 上游语义（按文件名/上游 README） |
| --- | --- |
| `achievements.json` | 成就 |
| `avatars.json` | 头像/角色头像相关信息 |
| `characters.json` | 角色基本信息 |
| `character_promotions.json` | 角色晋阶与等级 |
| `character_ranks.json` | 角色星魂 |
| `character_skills.json` | 角色技能 |
| `character_skill_trees.json` | 角色行迹 |
| `descriptions.json` | 描述文本 |
| `elements.json` | 元素 |
| `items.json` | 材料/物品 |
| `light_cones.json` | 光锥基本信息 |
| `light_cone_promotions.json` | 光锥晋阶与等级 |
| `light_cone_ranks.json` | 光锥叠影 |
| `nickname.json` | 昵称/称号文本 |
| `paths.json` | 命途 |
| `properties.json` | 属性 |
| `relics.json` | 遗器基本信息 |
| `relic_main_affixes.json` | 遗器主词条 |
| `relic_sub_affixes.json` | 遗器副词条 |
| `relic_sets.json` | 遗器套装信息 |
| `simulated_blessings.json` | 模拟宇宙祝福相关内容 |
| `simulated_blocks.json` | 模拟宇宙区块相关内容 |
| `simulated_curios.json` | 模拟宇宙奇物相关内容 |
| `simulated_events.json` | 模拟宇宙事件相关内容 |

说明：上游 README 的结构示例只列了较早的 16 个索引名，且用了 `relic_main_affixs` / `relic_sub_affixs` 拼写；本地固定提交实际是上表的 24 个文件（`*_affixes`）。**实际查询以磁盘文件名/JSON 结构为准**，不直接照抄上游 README 的旧列表。当前 README 使用的常用查询入口是 `index_min/cn/characters.json` 等中文文件；`info.json` 也把 `index_min` 标为默认目录。

## `icon/` 的 14 类图标

目录名与即时递归计数（单位：PNG 文件数）：`avatar` 323、`block` 30、`character` 101、`curio` 84、`deco` 51、`element` 14、`item` 1671、`light_cone` 172、`logo` 6、`path` 32、`property` 28、`relic` 260、`sign` 203、`skill` 1517。它们是从头像、物品到技能、遗器和装饰的各类图标，不是账号截图。

## `image/` 的 5 类图片

| 目录 | PNG 数量 | 用途（按目录名） |
| --- | ---: | --- |
| `character_portrait/` | 101 | 角色头像/立绘素材 |
| `character_preview/` | 99 | 角色预览素材 |
| `light_cone_portrait/` | 173 | 光锥头像/立绘素材 |
| `light_cone_preview/` | 172 | 光锥预览素材 |
| `simulated_event/` | 93 | 模拟宇宙事件插画 |

## 来源、许可与更新办法

- 上游 `README.md` 自述为 “Honkai: Star Rail game resources / 崩坏：星穹铁道游戏资源”，并注明游戏数据源为 [Dimbreath/StarRailData](https://github.com/Dimbreath/StarRailData)。因此这是第三方整理的**游戏数据与媒体素材**，不是官方 SDK/API，也不承诺每项字段与本机当前版本完全一致；用于自动化前先以实机/官方资料核验。
- 本仓库 [第三方依赖说明](../../README.md#第三方数据依赖)只写固定提交和用途，具体资源范围以本清单为准；`artifacts/` 中的账号截图属于另一类本地证据，不是 StarRailRes 内容。
- 复验：`git submodule status`；`git -C third_party/StarRailRes rev-parse HEAD` 应为固定提交。若升级了 submodule，更新本页版本、目录/文件数并重新检查上游 LICENSE；不要自动把新数据当成已审核。
