
taskStatType = {
    1: "BUILD_LEVEL",                    # 建筑等级
    2: "BUILD_LEVEL_COUNT",              # 建筑等级计数
    3: "BUILD_UNLOCK",                   # 建筑解锁
    7: "BUILD_COMPLETE_PUT_UP",          # 放置指定类型x建筑(0 任意类型建筑; 1 任意经济类; 2 任意军事类; 3任意装饰类)，数量达到n个
    8:  "BUILD_GARRISON_SET",            # 在指定类型x建筑(0 任意类型建筑)，完成英雄驻守次数
    11: "START_TRAIN_ARMY",              # 开始训练部队
    16: "START_TRAIN_ARMY_TYPE",         # 开始训练部队类型
    17: "ARMY_OWN",                      # 兵营拥有 x 兵种，等级不低于 y
    21: "CITY_COLLECT_RESOURCE",         # 开始统计时内城收集资源次数(参数-资源物品ID)
    22: "CITY_COLLECT_RESOURCE_TOTAL_COUNT",  # 内城收集资源总量(历史数量)((参数-资源物品ID))
    23: "SCENE_COLLECT_RESOURCE",        # 场景资源采集((参数-资源物品ID))
    24: "SCENE_TOTAL_COLLECT_RESOURCE",  # 场景总资源采集
    25: "SCENE_ADDTROOP_COLLECT_RES",    # 场景派出部队采集
    26: "CITY_COLLECT_RESOURCE_COUNT",   # 开始统计时内城收集资源数量((参数-资源物品ID))
    27: "CITY_COLLECT_COUNT",            # 内城收集资源N次
    28: "COLLECT_PRODUCE_RESOURCE",      # 内城收获X资源，次数Z次
    29: "COLLECT_CITY_AFK",              # 内城收货挂机建筑资源，次数 Z 次
    30: "COLLECT_PRODUCE_RESOURCE_BY_CFG_ID",  # 内城收获指定 ID资源，次数Z次
    31: "MONSTER_KILL_TYPE",             # 击败的怪物类型(参数怪物类型列表=npcSubType)
    33: "MONSTER_KILL_TYPE_AND_GREATER_LEVEL",  # 击败类型 x,等级不低于 y 的怪物(参数1怪物类型npcSubType，参数2等级)
    36: "PVE_WIN",                       # PVP胜利次数
    46: "HERO_MAX_LEVEL",                # 英雄最大等级
    47: "HERO_STAR_HERO_COUNT",          # 拥有 x 星级的英雄(参数英雄的星级数量)
    48: "HERO_LV_HERO_COUNT",            # 拥有 x 等级的英雄,职业为 y 的英雄(参数1英雄的等级,参数2职业0为所有职业)
    50: "HERO_OWN_HERO",                 # 拥有某个英雄(参数1-英雄ID)
    51: "HERO_QUALITY_COUNT",            # 英雄品质数量
    52: "HERO_HERO_LEVEL",               # 将英雄等级升级到(参数1-英雄ID)
    58: "HERO_STAR_ACHIEVE_LEVEL",       # 将 id 为 x 英雄，升到 z 阶 条件{英雄id，英雄星级}
    60: "HERO_WEAR_QUALITY_PROFESSION_COUNT",       # 英雄穿戴 x品质及以上，y职业的装备N件（x  品质ID,y  职业ID(0为全职业类型)）, 个数n个
    66: "RECRUIT_COUNT",                 # 招募次数()
    67: "RECRUIT_TOTLE_COUNT",           # 招募总次数(招募总次数)
    68: "ARENA_FIGHT_COUNT",             # 竞技场挑战
    76: "TECHNOLOGY_UP_BEGIN",           # 开始科技升级
    77: "TECHNOLOGY_UP_FINISH",           # TECHNOLOGY_UP_FINISH
    78: "TECHNOLOGY_UP",                 # 科技升级
    80: "TECHNOLOGY_POWER",              # 科技战力
    86: "ARMY_HEAL",                     # 兵种医治(无参)
    91: "USE_ITEM_ID",                   # 使用物品id(参数-物品ID)
    92: "USE_ITEM_TYPE",                 # 使用物品类型(参数-物品类型)
    93: "USE_ITEM_TYPE_ITEM_COUNT",      # 使用物品类型(参数1-物品类型,参数2品质)
    94: "USE_ITEM_SPEED_TYPE",           # 在 x 途径使用加速 n 分钟 （x 0为全部，1 建造 2 科技 3 训练/晋升士兵 4 治疗 5 生产积木）
    100: "FINISH_BARRIER",               # 完成副本(参数-副本ID)
    102: "CITY_AREA_UNLOCK",             # 内城地块解锁完成
    103: "CITY_AREA_OPEN",               # 内城地块铺设完成
    104: "BLOCK_WARRIOR_LEVEL",          # 积木战士升到 n 级 参数1:等级
    105: "PRODUCE_BLOCK_TIMES",          # 生产n次积木（开始生产就算）无参数
    110: "CITY_PVE_PASS_COUNT",          # 通关PVE副本z次
    112: "CITY_PVE_PASS_LEVEL",          # 通关PVE关卡(参数1关卡ID)
    115: "CITY_PVE_ONHOOK_SPEED_COUNT",  # PVE快速挂机次数
    116: "CITY_PVE_ONHOOK_ACCUMULATE_TIME",  # PVE累计挂机时长(无参)
    118: "CITY_PVE_COUNT",               # 开启PVE战斗N次
    119: "CITY_PVE_CLEAR_BARRIER",       # 清理指定关卡 x 障碍物
    123: "RADAR_EVENT_FINISH",           # 雷达时间完成（参数1代表雷达事件类型0代表全部类型）
    126: "RADAR_EVENT_FINISH_BY_ID",     # 雷达事件
    130: "TASK_CHAPTER_FINISH",                      # 章节任务完成
    140: "EQUIP_OWN_QUALITY_AND_LV",                 # 拥有超过x品质的英雄装备，等级不低于y(参数1装备品质 100代表所有品质, 参数2等级)
    141: "EQUIP_UP_COUNT",                              # 装备升级参数
    142: "EQUIP_WEAR_QUALITY",                        # 装备穿戴超过x品质的数量(参数1装备品质 100代表所有品质)
    143: "EQUIP_OWN_EXCLUSIVE_AND_LV",               # 装备穿戴超过x品质的数量(参数1装备品质 100代表所有品质)
    144: "EQUIP_OWN_QUALITY_AND_RANK_LV",            # 拥有超过x品质的英雄装备，阶级不低于y(参数1装备品质 100代表所有品质, 参数2等级)
    146: "SKIN_COLLECT",                             # 收集永久皮肤，参数：皮肤id，列表
    150: "PY_ALLIANCE_ASSIST_COUNT",                 # 玩家联盟帮助次数
    151: "PY_ALLIANCE_DONATE_COUNT",                 # 玩家联盟捐献次数
    180: "PY_LORD_LV",                               # 领主等级达到 n 级（n：领主等级）
    202: "BEGIN_COUNT_LOGIN_DAY",                    # 统计开始后登陆总天数
    208: "ADD_POWER",                                # 统计开始后登陆总天数
    213: "ONLINE_REWARD_COUNT",                      # 领取在线奖励 n 次 (气球奖励)
    215: "PHYSICAL_COST",                            # 消耗沙盘体力x点       
    216: "SHOP_BUY_TIMES",                           # 在任意商店购买x次
    301: "KILL_ARMY_POWER",                          # 击杀部队战力
    401: "JOIN_ALLIANCE",                            # 加入联盟
    613: "PVE_BOSS_TOWER_LEVEL_PASS",                # 通关pve boss 塔 x 层（配置关卡id）
    1000: "ALLIANCE_ASSIST",                         # 联盟帮助
    1001: "ALLIANCE_LEVEL",                          # 联盟等级
    1002: "ALLIANCE_MEMBER_COUNT",                   # 联盟人数
    1003: "ALLIANCE_KILL_BOSS_COUNT",                # 联盟击杀x级地图bossy次-联盟集结击败X级以上沙盘怪物Y次(参数1-怪物等级)
    1004: "ALLIANCE_TECH_LEVEL",                     # 联盟人数
    1005: "ALLIANCE_BUILD_BUILD",                    # 建造联盟建筑
    1006: "ALLIANCE_OCCUPY_BUILD_TOTAL",             # 联盟总的占领建筑(参数1联盟建筑类型，0代表所有建筑类型，参数2:等级) 当前所有的建筑
    1014: "ALLIANCE_MEMBER_DONATE_COUNT",            # 联盟成员累计捐献z次
    1015: "ALLIANCE_MEMBER_USE_ITEM_SPEED",          # 联盟成员累计使用x类型加速z分钟
    1016: "ALLIANCE_MEMBER_COLLECT_ARMY",            # 联盟成员累计训练并领取x类型士兵，等级不低于y，数量z个
    1017: "ALLIANCE_MEMBER_KILL_MONSTER_COUNT",      # 联盟成员累计击杀x类型怪物，等级不低于y，数量z个
    1019: "ALLIANCE_MEMBER_COLLECT_RESOURCE_COUNT",  # 联盟成员累计采集x资源，数量z个（x 资源ID   z 数量 ）
    1023: "ALLIANCE_KILL_MONSTER_COUNT_LV",          # 联盟成员累计击杀x类型怪物，等级不低于y
    1024: "ALLIANCE_MEMBER_FINISH_RADAR_COUNT",      # 联盟成员累计完成x类型雷达事件，数量z个（x雷达事件类型 z 数量 ）
    1027: "ALLIANCE_MEMBER_FINISH_ALLIANCE_TASK_COUNT",  # 联盟成员累计完成x类型联盟任务
    1028: "ALLIANCE_RESOURCE_YIELD",                    # 联盟x联盟资源，每小时产量达到数量z单位 条件（x 联盟资源id  z 数量 ）
    1029: "ALLIANCE_JOIN_ACT_COUNT",                    # 参与x活动z次（x 活动id  联盟神兽 怪物攻城 聚落争夺战 z 参与活动次数）
    1030: "ALLIANCE_OWN_MAP_RES_MINE",                 # 联盟占领沙盘上ID为 x 的联盟资源建筑，数量z个（x 建筑ID z 建筑数量）
    1031: "ALLIANCE_MEMBER_DONATE_BLOCK_NUM",          # 联盟成员捐献积木z个
    2002: "SERVER_CASTLE_COUNT",                        # 等级主堡数量 单服 z 个玩家主城升至 x 级
    2003: "SERVER_ARMY_TYPE_COUNT",                     # 单服z个玩家解锁了x级兵种(参数1-x级兵种)
    2004: "SERVER_ALLIANCE_MEMBER_COUNT",               # 单服z个联盟玩家人数达到x个（参数1-人数）
    2006: "SERVER_EQUIP_QUALITY_N_LEVEL_COUNT",         # 单服z个玩家获得了y等级x品质英雄装备（参数1-品质，参数2-等级）
    2008: "SERVER_ALLIANCE_LV_COUNT",                   # 单服z个联盟升至x级（参数1-等级）
    2009: "SERVER_KILL_MONSTER_LEVEL",                 # 单服玩家共杀了 z 个 x 级 y(npcType) 类型野怪
    2010: "SERVER_HERO_LEVEL"                          # 单服z个玩家某英雄升至x级(参数1-英雄cfgId 0为任意英雄，参数2-等级)
}