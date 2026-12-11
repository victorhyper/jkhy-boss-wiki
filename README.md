# 饥困荒野 Boss 速查

[打开速查 Wiki](https://victorhyper.github.io/jkhy-boss-wiki/)

非官方。按首领、难度、物品或抗性查找物理及元素数值。也可下载 `index.html` 离线使用。

数据解自[应用宝官方安卓包](https://sj.qq.com/appdetail/com.tencent.dontstarve)，基础资源 **1.30.1.393**（APK 1.30.1.0），不包含后续热更新。核对来源可用下列配置表、Boss 实体键及记录 ID：

| 页面项目 | 数值来源 | 口径 |
| --- | --- | --- |
| 物理、火、冰、雷、植物、光、暗影、毒 | `dst_prefabs_data_change`、`animonsterfig_old` | `*defend × 100`。负值为易伤；0% 不排除战斗阶段的单独免疫。 |
| 击杀奖励池 | `event_bossdrop` | 仅列主题 ID 0、998、999、9999 的已匹配记录。按 `ChanceLoot` 万分制换算单条概率；同物品多条不相加。 |
| 速刷结算池 | `transcript_roledefault.FastClearLoot → loot` | `ChanceLoot` 按单条概率；`SetLoot` 是触发此池时固定给的数量。不是地面掉落。 |
| 本体额外掉落 | `animonsterfig_old.ExtraLootdropper` | 原始权重，仅用于查证，不假设是概率。 |
| 图鉴 | 包内中文文案 | 文案 ID 不是物品 ID。无数值时不填 0%。 |

普通世界本体掉率、加权多抽和线上覆盖尚未验证。仓库只放整理后的事实数据，不含安装包、原始资源或程序。

更新 `boss-data.json` 后运行 `python sync_data.py`，一起提交 JSON 与 HTML。

手机端每张卡片一次只显示一个难度，基础实体和高级实体也各自单列。高级暗影棋子通过 \`epic_monster\` 的实体键与 \`handbook\` 62–64 交叉匹配；\`shadow_*2\` 是实体键，不能直接解释成同场的某个阶段。暗影心房有图鉴来源，但当前提取没有确认它的掉率。

暗影骑士、主教、战车各有三个同场战斗阶段词条，共九条。旧版暗影棋子链接仍能打开阶段索引。地图难度和同名实体数值另有三个独立的配置词条，不作为阶段倍率；搜索仅筛选词条，结果卡和直接访问读取相同内容。
