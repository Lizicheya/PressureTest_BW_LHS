#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
   Info:
       - File: PRJ_aow/modules/guide/condition_type.py
'''


ConditionType = {
    0: "None",  # 无
    1: "Resource",  # 资源(id,num)
    2: "Lord",  # 领主等级(lv)
    3: "Building",  # 建筑(id,lv)，示例：3,101|1,5表示 建筑101等级大于等于5
    4: "Guide",  # 引导步骤(step)
    5: "HeroStarLevel",  # 英雄星级(starLv) 示例 5,1001#1,5 表示英雄1001的星级大于等于5,示例 5#1,5 这样表示英雄参数由服务器指定
    6: "HaveBuff",  # 拥有buff(buffCfgId)，示例：6,180001#0表示 玩家拥有buff180001
    8: "HeroLv",  # 英雄等级 示例 8,1001#1,5 表示英雄1001的等级级大于等于5,示例 8,0#1,5 这样表示任意英雄等级大于等于5
    9: "ScienceLevel",  # 科技等级 示例 9,1001#1,5 表示科技1001的等级级大于等于5
    10: "RecruitCount",  # 招募次数 示例 10,10#2,0 表示招募总次数%10等于0
    11: "ItemCount",  # 物品数量 11,414051#2,0 表示物品iD为414051数量等于0
    12: "KillNormalMonterLevelCount",  # 击杀普通怪物等级数量12,1#1,1
    13: "BarrierComplete",  # 副本完成 示例 13,10001 表示副本 10001 完成
    14: "TaskComplete",  # 任务完成 示例 14,10001#2,3 表示任务 10001 完成已领取奖励 示例14,10001#2,2 表示任务 10001 完成但没有领取奖励
    15: "TideComplete",  # 潮汐完成 示例 15,0 表示潮汐完成ID大于等于
    16: "PlayerRegisterDay",  # 玩家注册天数 示例 16,0#比较类型,比较值
    17: "ServerOpenDay",  # 服务器开启天数 示例 17,0#比较类型,比较值
    18: "VipLevel",  # vip等级， 示例 18,0#比较类型,比较值  0表示不关注vip是否激活种，1表示关注vip是否激活
    19: "PveLevel",  # PVE关卡ID，示例 19,1001#0,0 PVE副本1001通关
    20: "AllianceLv",  # 联盟等级 示例 20,0#比较类型,比较值
    21: "PveChapterComplete",  # 副本完成 示例 21,1 表示章节 1 完成
    22: "TideCompleteCount",  # 潮汐完成数量 示例 22,1#比较类型,比较值
    23: "ChapterTaskComplete",  # 整个章节任务完成 示例 23,1#0,0 表示章节 1 完成已领取奖励 条件参数都填写0
    24: "SystemOneTimeAward",  # 系统一次性奖励 示例 24,10000#0,0 表示系统ID=10000领取了一次性奖励
    25: "SkinUnlock",  # 解锁（激活）某个皮肤 示例 25,300000#0,0 表示有用id为300000的皮肤（装扮）
    26: "ActivityOpen",  # 活动开启 示例 26,11#0,0 表示活动id11的活动开启
    27: "TaskAccept",  # 任务接受 示例 27,10001#2,1 表示任务 10001 接受并处于进行中
    28: "BuildingStartUpgrading",  # 建筑触发升级 示例 28,101#1,2 大于等于2级的建筑101正在升级（建筑1级升2级不触发）
    29: "RadarRefreshLevel",  # 雷达刷新等级提升 29#2,2 刷新等级提升到2级
    30: "TalentLevel",  # 天赋等级 示例 30,1001#1,5 表示天赋1001的等级级大于等于5
    31: "TalentTypeLevel",  # 天赋类型点数 示例 31,1#1,5 表示天赋类型1的投入点数大于等于5
    32: "LoseArmyCount",  # 死亡兵数量 32#1,100 死亡和重伤兵数量大于等于100
    33: "AnyOneBuildingLv",  # 任意指定id的建筑升到指定等级。示例33,100,101,102#2,10表示（100,101,102）中的任意一个建筑升级到10级
    34: "AllBuildingLv",  # 所有指定的建筑升到指定等级。示例34,100,101,102#2,10表示（100,101,102）中的所有建筑升级到10级
    35: "AnyGroupBuildingLv",  # 任意一组内所有建筑升到指定等级。示例34,100,101,0,102,103,0,104,105#2,10,表示（100,101）,（102,103）,（104,105）中任意一组建筑升级到10级，0表示组间隔
    36: "PrivilegeCardActive",  # 激活某个id特权卡 36,1#0,0
    37: "BarrierRogueThrough",  # 肉鸽副本通关难度 示例 37#1,1 表示通关难度大于等于1
    38: "BarrierRogueGearCostSkillPoint",  # 肉鸽副本技能档位消耗点数 示例 38,1#1,10 表示档位1消耗技能点数大于等于10
    99: "LocalStorage",  # 本地存储(key, value)
    100: "SystemUnlock",  # 系统解锁 实例 100,100001#0,0 表示满足SystemUnlock表中id为100001的行所配置的条件
    101: "CityAreaUnlock",  # 地块解锁 2=区域解锁(事件完成) 3=区域地块全部解锁
    102: "CityDefenderLv",  # 内城积木防御者等级 示例 102,0#1,3 表示内城积木防御者等级>=3级
    1001: "AllianceMemberNum",  # 成员数量 示例 1001#1,1 表示联盟成员数量大于等于1
    1002: "AllianceTotalPower",  # 联盟总战力 示例 1002#1,10000 表示联盟总战力大于等于10000
    1003: "AllianceLevel",  # 联盟等级 示例 1003#1,1 表示联盟等级大于等于10000
    1004: "AllianceTechnologyLv",  # 联盟科技等级 示例 1004,1001#1,1 表示联盟科技1001的等级大于等于1
    1005: "AllianceHaveBuild",  # 联盟拥有建筑 示例 1005,100#0,0 表示联盟拥有建筑(AllianceBuild)100
    1006: "AllianceItemCount",  # 物品数量 1006,414051#1,1 表示联盟物品iD为414051数量大于等于1
    1007: "AllianceHaveSceneObjBuild",  # 联盟拥有x类型建筑 1007,201#1,1  表示联盟中心类型建筑数量大于等于1
    2001: "MILE_STONE_STAGE_FINISHED",  # 里程碑
    2002: "MILE_STONE_SHOW_WINDOW",  # 里程弹窗
    2003: "JOIN_ALLIANCE_ACTIVE",  # 加入联盟
    3004: "EventGetAnyOneHeroEquipOfQuality",  # 获得任意一件指定品质的非专属英雄装备。示例3004,0#1,1表示获得一件>=白色英雄装备 (礼包专用)
    3005: "EventUpgradeAnyOneHeroEquip",  # 对任意/指定一件装备进行一次进阶。示例3005#1,1表示对任意一件装备进行一次进阶且进阶后>=1阶 (礼包专用)
    3006: "EventGetAnyOneHeroExclusiveEquip",  # 激活任意一件专属装备。示例3006#0,0表示激活任意一件专属装备 (礼包专用)
    3007: "EventGetSpecifyHeroExclusiveEquip",  # 激活指定专属装备。示例3007,专属装备id#0,0激活拜伦专属装备 (礼包专用)
    3008: "EventFirstUpgradeAnyOneHeroStar",  # 任意/指定英雄升星(6阶=1星 11阶=2星)。示例3008,0#1,6任意英雄升到>=6阶(礼包专用)
    3009: "EventFirstUpgradeAnyOneHeroSkill",  # 任意/指定英雄技能升级(注意技能默认为1级)。示例3009,0#1,2任意英雄技能升级>=2级 (礼包专用)
    3010: "EventFirstSLGBattleLose",  # slg pvp战败单次战斗战损总量达标。示例3010,0#1,100 slg pvp战败且战损数量>=100 (礼包专用)  3010,0#7,100%200
    3011: "EventFirstPlayWheel",  # 参与转盘活动。示例3011,0#0,0参与转盘活动 (礼包专用) fateWheel
    3012: "EventFirstPlayEpicRecruit",  # 参与史诗招募。示例3012,0#0,0参与史诗招募 (礼包专用)
    3013: "EventSLGBattleHospitalLose",  # slg pvp医院伤兵总量达标。示例3013,0#1,100 slg pvp且医院战损数量>=100 (礼包专用)
    9999: "CannotReach",  # 永远不能达成 示例 9999,0#0,0
}
