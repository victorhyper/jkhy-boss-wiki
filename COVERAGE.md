# 安卓包首领数据覆盖

包：APK 1.30.1.0，基础资源 1.30.1.393。来源为[官方安卓条目](https://sj.qq.com/appdetail/com.tencent.dontstarve)。
适用范围：包内配置，不是服务端实时数据。没有把端游数值、其他难度或其他实体的数值套填到缺项。

| 核对项 | 实体数 / 记录数 |
|---|---:|
| 包内首领名录 | 169 / 169 |
| 从首领标签、关卡及图鉴补充 | 24 |
| 合计实体／变体 | 193 |
| 词条（同名变体合并） | 49 |
| 有可追溯血量配置 | 149 |
| 有可追溯抗性配置 | 171 |
| 有至少一条掉落物来源 | 137 |
| 有至少一条可折算百分比的奖励 | 91 |
| 血量、抗性、至少一条奖励率都有 | 84 |
| 奖励概率配置及条件固定奖励 | 2229 条 |
| 可确认完整实战掉落池 | 无 |
| 未采纳的旧模板池引用 | 15 条 |

- 同一词条的各种实体键保留原样。名录内含变体及木桩，不等于独立 Boss 个数。
- 0/缺失的最大血量字段不列作 0 HP。多人倍率、公会档次、形态与地图难度独立。
- 抗性以 defend 系列字段为依据；元素强化、状态免疫和护盾不当作伤害倍率。
- 概率池的万分配置折成单项百分比；固定／首通奖励的 100% 以该池已触发为前提。不把权重当成实战概率，也不相加同名的独立条目。
- 只发核对后的事实字段，非原始安装包、程序或资源表。浏览器可下载解压后的 JSON。

## 首包与其他资源复核

- 从 `first_source.ifs.res.png` 解出 NIFS 文件清单，共 9,448 条路径。9,419 个文件能在 APK 内对上，26 条是目录；另有 3 个列在 `sores` 下的文件，首包只含索引，没有文件内容。`filelistcheck.res.png` 与这份首包完全相同，不是另一份数据源。
- 首包索引中的 `excelconfigdata/config.ab` 与此前核对的 APK 配置包大小和校验值一致。另检查了剧情、地图、暗影深渊等 8 个资源包，包含 1,508 个文字资源；三种暗影棋子的对应引用是剧情动画指令，不是分阶段战斗配置。
- 未从这批资源确认新的阶段血量、抗性或本体掉落概率。Wiki 不用其他版本、关卡奖励率或配置权重代填。

## 尚未确认（逐实体）

| 实体键 | 缺项 |
|---|---|
| antlion | 血量缺失、掉率缺失、本体掉落池未核实 |
| antlion_cbt6 | 掉率缺失、抽取规则未核实 |
| antlion_easy | 本体掉落池未核实、抽取规则未核实 |
| antlion_hard | 抽取规则未核实 |
| antlion_nightmare | 抽取规则未核实 |
| antlion_personalworld4_2 | 血量缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| bearger | 血量缺失、掉率缺失、本体掉落池未核实 |
| bearger_cbt6 | 掉率缺失、抽取规则未核实 |
| bearger_easy | 本体掉落池未核实 |
| bearger_emmm | 掉率缺失、抽取规则未核实 |
| bearger_hard | 抽取规则未核实 |
| bearger_nightmare | 抽取规则未核实 |
| bearger_rl | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| bearger2 | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| beequeen | 血量缺失、掉率缺失、本体掉落池未核实 |
| beequeen_easy | 本体掉落池未核实、抽取规则未核实 |
| beequeen_hard | 抽取规则未核实 |
| beequeen_nightmare | 抽取规则未核实 |
| beequeen2 | 血量缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| boarrior | 血量缺失、抗性缺失、掉率缺失、本体掉落池未核实 |
| boarrior_easy | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| boarrior_hard | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| butterbird | 抽取规则未核实 |
| butterbird_ctmd | 掉率缺失、抽取规则未核实 |
| butterbird_hard | 抽取规则未核实 |
| butterbird_nightmare | 抽取规则未核实 |
| butterbird_rl | 血量缺失、抗性缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| butterbird_sb | 掉率缺失、抽取规则未核实 |
| chessboard_king | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| claywarg | 血量缺失、抗性缺失、掉率缺失、本体掉落池未核实 |
| crabking | 血量缺失、抗性缺失、本体掉落池未核实 |
| damagedrook_easy | 抽取规则未核实 |
| damagedrook_hard | 抽取规则未核实 |
| damagedrook_nightmare | 抽取规则未核实 |
| deerclops | 血量缺失、掉率缺失、本体掉落池未核实 |
| deerclops_cbt6 | 掉率缺失、抽取规则未核实 |
| deerclops_easy | 本体掉落池未核实 |
| deerclops_emmm | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| deerclops_hard | 抽取规则未核实 |
| deerclops_nightmare | 抽取规则未核实 |
| deerclops_rl | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| deerclops_zhangyang | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| deerclops2 | 血量缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| dragonfly | 血量缺失、掉率缺失、本体掉落池未核实 |
| dragonfly_easy | 本体掉落池未核实 |
| dragonfly_hard | 抽取规则未核实 |
| dragonfly_nightmare | 抽取规则未核实 |
| frogprince | 掉率缺失、抽取规则未核实 |
| frogprince_easy | 抽取规则未核实 |
| frogprince_hard | 抽取规则未核实 |
| frogprince_nightmare | 抽取规则未核实 |
| klaus | 血量缺失、掉率缺失、本体掉落池未核实 |
| klaus_easy | 本体掉落池未核实 |
| klaus_hard | 抽取规则未核实 |
| klaus_nightmare | 抽取规则未核实 |
| klaus2 | 掉率缺失、本体掉落池未核实 |
| lamassu | 掉率缺失、抽取规则未核实 |
| lamassu_easy | 抽取规则未核实 |
| lamassu_hard | 抽取规则未核实 |
| lamassu_nightmare | 抽取规则未核实 |
| leif | 血量缺失、抗性缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| leif_sparse | 血量缺失、抗性缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| leif_sparse_rl | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| leif_easy | 本体掉落池未核实 |
| leif_hard | 抽取规则未核实 |
| leif_nightmare | 抽取规则未核实 |
| malbatross | 血量缺失、抗性缺失、本体掉落池未核实 |
| malbatross_hard | 掉率缺失、抽取规则未核实 |
| malbatross_nightmare | 掉率缺失、抽取规则未核实 |
| mewcat | 掉率缺失、抽取规则未核实 |
| mewmeworm | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| mewmeworm_mewcelot | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| mewmeworm_mewcelot02 | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| meworm | 掉率缺失、抽取规则未核实 |
| minotaur | 血量缺失、掉率缺失、本体掉落池未核实 |
| minotaur_easy | 本体掉落池未核实 |
| minotaur_hard | 本体掉落池未核实 |
| minotaur_nightmare | 本体掉落池未核实 |
| minotaur_nightmare_sandbox | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| moose | 血量缺失、掉率缺失、本体掉落池未核实 |
| moose_cbt6 | 掉率缺失、抽取规则未核实 |
| moose_easy | 本体掉落池未核实、抽取规则未核实 |
| moose_hard | 抽取规则未核实 |
| moose_nightmare | 抽取规则未核实 |
| moose2 | 血量缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| perd_king | 掉率缺失、抽取规则未核实 |
| perd_king01 | 掉率缺失、抽取规则未核实 |
| rhinocebro | 血量缺失、抗性缺失、掉率缺失、本体掉落池未核实 |
| rhinocebro_easy | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| rhinocebro_hard | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| rhinocebro2 | 血量缺失、抗性缺失、掉率缺失、本体掉落池未核实 |
| rhinocebro2_easy | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| rhinocebro2_hard | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| roc_head | 血量缺失、掉率缺失、本体掉落池未核实 |
| roc_head_easy | 血量缺失、抗性缺失、本体掉落池未核实 |
| roc_head_hard | 血量缺失、抗性缺失、本体掉落池未核实 |
| roc_head_nightmare | 血量缺失、抗性缺失、本体掉落池未核实 |
| shadow_bishop | 血量缺失、掉率缺失、本体掉落池未核实、战斗阶段血量未核实 |
| shadow_bishop_easy | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| shadow_bishop_hard | 抽取规则未核实 |
| shadow_bishop_nightmare | 抽取规则未核实 |
| shadow_bishop2 | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| shadow_knight | 血量缺失、掉率缺失、本体掉落池未核实、战斗阶段血量未核实 |
| shadow_knight_easy | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| shadow_knight_hard | 抽取规则未核实 |
| shadow_knight_nightmare | 抽取规则未核实 |
| shadow_knight2 | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| shadow_rook | 血量缺失、掉率缺失、本体掉落池未核实、战斗阶段血量未核实 |
| shadow_rook_easy | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| shadow_rook_hard | 抽取规则未核实 |
| shadow_rook_nightmare | 抽取规则未核实 |
| shadow_rook2 | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| spiderprincess | 抽取规则未核实 |
| spiderprincess2 | 掉率缺失、抽取规则未核实 |
| spiderqueen | 血量缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| spiderqueen_hard | 抽取规则未核实 |
| spiderqueen_nightmare | 抽取规则未核实 |
| spiderqueen_rl | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| stalker | 血量缺失、掉率缺失、本体掉落池未核实 |
| stalker_atrium | 血量缺失、掉率缺失、本体掉落池未核实 |
| stalker_atrium_4 | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| stalker_atrium_easy | 本体掉落池未核实 |
| stalker_atrium_hard | 抽取规则未核实 |
| stalker_atrium_nightmare | 抽取规则未核实 |
| stalker_easy | 本体掉落池未核实 |
| stalker_forest | 血量缺失、抗性缺失、掉率缺失、本体掉落池未核实 |
| swineclops | 血量缺失、抗性缺失、掉率缺失、本体掉落池未核实 |
| swineclops_easy | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| swineclops_hard | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| toadstool | 本体掉落池未核实 |
| toadstool_dark | 本体掉落池未核实 |
| walrus_bagpiper_nightmare | 抽取规则未核实 |
| walrus_berserk_nightmare | 掉率缺失、抽取规则未核实 |
| warg | 血量缺失、掉率缺失、本体掉落池未核实 |
| warg_easy | 本体掉落池未核实 |
| warg_hard | 抽取规则未核实 |
| warg_nightmare | 抽取规则未核实 |
| warg_rl | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| wilosnstatue_luhao | 血量缺失、抗性缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| wilsonstatue_quange | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| alterguardian_phase1 | 血量缺失、抗性缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| alterguardian_phase2 | 血量缺失、抗性缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| alterguardian_phase3 | 血量缺失、抗性缺失、掉率缺失、本体掉落池未核实 |
| ccmd_mewmeworm_mewcelot | 掉率缺失、抽取规则未核实 |
| alterguardian_phase1_hard | 掉率缺失、抽取规则未核实 |
| alterguardian_phase2_hard | 掉率缺失、抽取规则未核实 |
| alterguardian_phase3_hard | 抽取规则未核实 |
| spider_dropper_easy | 本体掉落池未核实、抽取规则未核实 |
| spider_dropper_hard | 抽取规则未核实 |
| spider_dropper_nightmare | 抽取规则未核实 |
| spider_hider_easy | 本体掉落池未核实、抽取规则未核实 |
| spider_hider_hard | 抽取规则未核实 |
| spider_hider_nightmare | 抽取规则未核实 |
| spider_spitter_easy | 本体掉落池未核实、抽取规则未核实 |
| spider_spitter_hard | 抽取规则未核实 |
| spider_spitter_nightmare | 抽取规则未核实 |
| alterguardian_phase1_easy | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| alterguardian_phase2_easy | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| alterguardian_phase3_easy | 本体掉落池未核实 |
| alterguardian_phase1_nightmare | 掉率缺失、抽取规则未核实 |
| alterguardian_phase2_nightmare | 掉率缺失、抽取规则未核实 |
| alterguardian_phase3_nightmare | 抽取规则未核实 |
| antlion_sp_easy | 本体掉落池未核实 |
| antlion_sp_hard | 本体掉落池未核实 |
| antlion_sp_nightmare | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| lamassu_new | 血量缺失、抗性缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| lamassu_new_easy | 血量缺失、抗性缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| lamassu_new_hard | 血量缺失、抗性缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| lamassu_new_nightmare | 血量缺失、抗性缺失、掉落物缺失、掉率缺失、本体掉落池未核实 |
| beefalo_easy | 本体掉落池未核实、抽取规则未核实 |
| beefalo_hard | 抽取规则未核实 |
| beefalo_nightmare | 抽取规则未核实 |
| chessboard_king2 | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| deerclops_td03 | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| lamassu_td01 | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| lamassu_td02 | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| leif_sparse_easy | 本体掉落池未核实 |
| leif_sparse_hard | 本体掉落池未核实 |
| leif_sparse_nightmare | 本体掉落池未核实 |
| merm | 血量缺失、本体掉落池未核实 |
| pigguard | 血量缺失、本体掉落池未核实 |
| spider_warrior_sp_sandbox | 抽取规则未核实 |
| tallbird_sp_sandbox | 抽取规则未核实 |
| walrus_bagpiper | 抽取规则未核实 |
| walrus_easy | 本体掉落池未核实 |
| walrus_hard | 抽取规则未核实 |
| warg_fossil_easy | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| warg_fossil_hard | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| warg_fossil_nightmare | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| warg_hard_rl | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| warg_nightmare2 | 掉率缺失、抽取规则未核实 |
| warg_rock | 掉落物缺失、掉率缺失、本体掉落池未核实 |
| worm_sp_sandbox | 抽取规则未核实 |
