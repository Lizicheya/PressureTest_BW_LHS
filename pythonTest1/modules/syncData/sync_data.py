# -*- coding: utf-8 -*-
import random
import json
import time
import math

from localData.errDef import GameErrIds
from modules.city.city_def import *
# from modules.gameQueue.game_queue_defs import queue_main_type, TrainQueueTypeList, QueueType
# from modules.scene.scene_def import SceneObjStatusType
from .sync_config import push
# from modules.common.Types import get_task_info

ALLIANCE_MASS_TROOP = {}  # 联盟集结队列


class SyncData():
    """领主信息任务集"""

    def __init__(self, client):
        self.client = client

        self.set_global_spro = False  # 初始化全局推送

        self.building_list = []  # 建筑列表
        self.build_lv_0_list = []  # lv0建筑列表
        self.res_build_list = []  # 资源建筑列表
        self.built_res_counts = []  # 资源建筑数量
        self.building_idx_list = []  # 建筑Idx列表
        self.building_idx_dic = {}  # 建筑字典
        self.res_build_id_list = []  # 资源建筑列表
        self.army_build_id_list = []  # 士兵建筑列表
        self.skin_build_id_list = []  # 可升级装扮列表
        self.all_task_table_data = {}  # 玩家task数据 allianceNoviceTaskData, dayTaskData, radarLevelTaskData, achievementTaskData, chapterTaskData, branchTaskData, mainTaskData
        self.alliance_id = 0  # 联盟ID
        self.all_troop_table_data = {}  # 部队信息

        self.login_match_time = 0  # 当前测试服务器时间
        self.cur_server_time = 0  # 当前服务器时间
        self.cur_server_day = 1  # 当前服务器天数
        self.cur_minute = 0  # 当前服务器分钟数
        # 获取服务端同步数据
        self.player_all_module_info = {}  # 玩家所有模块信息
        self.serverTime = 0  # 服务器时间
        self.serverOpenTime = 0  # 服务器开服时间
        self.army = {}  # 士兵信息
        self.upgradeArmy = {}  # 升级士兵信息
        self.lord = {}  # 玩家基础信息
        self.hero = {}  # 英雄信息
        self.world = {}  # 世界信息
        self.item = {}  # 物品信息
        self.attribute = {}  # 属性信息
        self.city = {}  # 建筑信息
        self.queue = {}  # 队列信息
        self.openQueueCfgIds = {}  # 开放的队列配置id信息
        self.buff = {}  # buff信息
        self.unlockArmyCfgIds = {}  # 已解锁士兵列表
        self.pendingArmy = {}  # 待收取士兵
        self.resProduce = {}  # 资源生产
        self.mailUnRead = {}  # 未读邮件
        self.task = {}  # 任务信息
        self.warehouse = {}  # 仓库
        self.formations = {}  # 布阵
        self.technology = {}  # 科技
        self.shop = {}  # 商店
        self.systemOpen = {}  # 系统开启ID
        self.recycleBuildings = {}  # 回收建筑
        self.heads = {}  # 头像
        self.headFrames = {}  # 头像框
        self.physicalStrength = {}  # 体力
        self.woundedArmy = {}  # 伤兵信息
        self.pendingHealArmy = {}  # 待收取治疗士兵
        self.taskDay = {}  # 每日任务
        self.taskChapter = {}  # 章节任务
        self.recruitPoint = {}  # 招募积分
        self.barrierData = {}  # 副本数据
        self.radarEvents = {}  # 雷达事件
        self.radarBase = {}  # 雷达基本数据
        self.lordStat = {}  # 领主统计
        self.power = {}  # 战力
        self.allianceTechnology = {}  # 联盟科技
        self.allianceInvite = {}  # 联盟邀请
        self.allianceGift = {}  # 联盟邀请
        self.heroBackground = {}  # 联盟礼物与宝箱
        self.taskAllianceNovice = {}  # 英雄背景数据
        self.heroLevelResonance = {}  # 联盟新手任务
        self.resonanceHeroTemplate = {}  # 英雄等级共鸣
        self.achievementBadges = {}  # 共鸣英雄模版
        self.achievementBadgesShow = {}  # 获得的成就徽章
        self.cityMonster = {}  # 成就徽章展示列表
        self.vip = {}  # 内城怪物刷新时间
        self.achievementPoints = {}  # vip数据
        self.achievementBoxs = {}  # 成就积分
        self.heroRelationshipRewardList = {}  # 成就宝箱
        self.assetsLimit = {}  # 英雄羁绊已经领取奖励列表
        self.activity = {}  # 资产获得限制
        self.activityAgenda = {}  # 活动列表
        self.activityTaskComp = {}  # 活动日程列表
        self.fateWheelList = {}  # 战力达标活动
        self.fateWheel = {}  # 战力达标活动
        self.cityPveData = {}  # 内城PVE挂机数据
        self.activityShop = {}  # 活动商店数据
        self.activityNewbieGrowth = {}  # 新手成长活动
        self.tide = {}  # 潮汐数据
        self.tideRuins = {}  # 潮汐废墟数据
        self.activityTotalSignIn = {}  # 累计签到活动
        self.recruitComp = {}  # 招募组件
        self.activityDungeonReward = {}  # 副本额外奖励
        self.activityPersonalScore = {}  # 个人积分
        self.tideSuccess = {}  # 潮汐废墟数据
        self.cityAreaUnlock = {}  # 区域解锁
        self.pay = {}  # 支付
        self.activityAchieveCastle = {}  # 城堡等级达标活动
        self.activityAllianceScore = {}  # 联盟积分活动
        self.activityExtraDrop = {}  # 掉落活动
        self.activityKraken = {}  # 克拉肯的复仇活动
        self.lordKillNormalMonsterStat = {}  # 玩家杀怪数据
        self.clientData = {}  # 客户端数据
        self.applySkins = {}  # 皮肤(装饰)数据
        self.payFirstReward = {}  # 首充奖励
        self.activityAccumulateRecharge = {}  # 累计充值
        self.activityContinuousRecharge = {}  # 连续充值
        self.privilegeCard = {}  # 特权卡数据
        self.campongData = {}  # 聚落战争数据
        self.kingWarData = {}  # 王战数据
        self.mileStoneData = {}  # 里程碑数据
        self.allianceJoin = {}  # 加入联盟数据
        self.activityPass = {}  # 通行证活动数据
        self.activitySkinCollect = {}  # 皮肤收集活动
        self.activityGift = {}  # 自选礼包活动
        self.cityBlock = {}  # 内城积木数据
        self.push = {}  # 推送事件开关数据
        self.freeList = {}  # 领地增益数据
        self.guideData = {}  # 引导数据
        self.onlineReward = {}  # 在线奖励数据
        self.lordOutfit = {}  # 领主装备数据
        self.activityAncientSearch = {}  # 新手古迹探险活动
        # =============新增
        self.allianceBlock = {}  # 联盟积木
        self.actBoss = {}  # boss活动
        self.lordTalent = {}  # 领主天赋数据
        self.barrierRogue = {}  # 肉鸽副本
        self.allianceAltar = {}  # 联盟祭坛
        self.invitedMoveCastle = {}  # 被邀请迁城
        self.allianceCreate = {}  # 联盟创建变化
        self.svrItems = {}  # 全服物品信息
        self.freeResurrectArmy = {}  # 免费可复活士兵(募兵营)
        self.paidResurrectArmy = {}  # 付费可复活士兵(募兵营)
        self.resurrectInfo = {}  # 复活信息(募兵营)
        self.kingWarResurrectArmy = {}  # 王战复活士兵(当前剩余)
        self.kingWarResurrectInfo = {}  # 王战复活士兵信息
        self.arena = {}  # 竞技场信息
        self.kingWarResurrectHelp = {}  # 王战复活士兵帮助信息
        self.serverSettings = {}  # 后台设置
        self.cityWall = {}  # 城墙数据
        self.equip = {}  # 装备操作数据
        self.npcTrailData = {}  # 怪物试炼数据
        self.activityPeakArena = {}  # 巅峰竞技场
        self.activityParade = {}  # 游园会活动
        self.seasonData = {}  # 赛季数据
        self.personPvp = {}  # 赛季个人pvp
        self.gvgTeam = {}  # 联盟 gvg队伍
        self.crossWarData = {}  # 跨服战数据
        self.sandBoxChest = {}  # 沙盘宝箱
        self.resource = {}  # 资源
        self.produce = {}  # 生产建筑列表
        self.heroArtifact = {}  # 英雄神器
        self.heroArtifactPackLv = {}  # 英雄神器背包等级
        self.unlockFormationIds = {}  # 已经解锁的编队id
        self.invasionBoss = {}  # 沙盘boss
        self.buildThemeReward = {}  # 主题建筑奖励
        self.buildBlueprint = {}  # 建筑组合
        self.buildingPos = {}  # 建筑摆放信息
        self.buildingRecord = {}  # 拥有建筑记录
        self.fishing = {}  # 钓鱼
        self.fishingGear = {}  # 钓鱼装备
        self.fishingAtlas = {}  # 钓鱼图鉴
        self.fishingUnlock = {}  # 钓鱼解锁id
        self.garrison = {}  # 英雄驻防信息
        self.garrisonCD = {}  # 英雄驻防cd信息
        self.towerBabel = {}  # 通天塔信息
        self.towerBabelMaterial = {}  # 通天塔材料信息
        self.buildingAttr = {}  # 建筑属性列表
        self.allianceCalendar = {}  # 联盟日历
        self.recruit = {}  # 招募数据
        self.recruitWishPool = {}  # 招募许愿池数据
        self.pveBossTower = {}  # pve boss 塔信息
        self.allianceTransport = {}  # 玩家联盟押镖
        self.allianceTrains = {}  # 联盟列车数据
        self.pveMechanism = {}  # pve机制副本信息
        self.floors = {}  # 内城地板信息 {[x][y]=build.id}

        self.allianceBasis = {}  # 联盟基础信息

        # 更新模块数据

        self.alliance_info = {}  # 获取登录的联盟信息
        self.hero_list = []  # 拥有的英雄信息 根据所有英雄及出征英雄变化
        self.hero_used_list = []  # 已使用英雄
        self.hero_org_list = []  # 初始拥有英雄
        self.total_troop_army = {}  # 所有行军的部队信息
        self.troop_can_speed_up = []  # 可以加速的队列
        self.troop_can_mass = []  # 可以加入集结的队伍
        self.all_self_troop = {}  # 所有行军队列
        self.all_self_troop_target = {}  # 所有部队目标
        self.all_res_troop = {}  # 所有资源队列
        self.radar_troop = {}  # 雷达部队
        self.troop_num = 0  # 队列数量
        self.all_mass_troop = {}  # 所有集结队列
        self.my_mass_troop_count = 0  # 自己发起的集结队列
        self.join_mass_troop_count = 0  # 加入的集结队列
        self.hero_in_troop_list = []  # 行军中的英雄
        # self.alliance_basis = {}    # 联盟数据
        self.item_info_dic = {}  # 物品信息字典
        self.troop_capacity = 0  # 部队出征上限
        self.troop_capacity_battle = 0  # 战斗士兵上限
        self.troop_capacity_res = 0  # 采集士兵上限
        self.army_train_max_battle = 0  # 战车训练上限
        self.army_train_max_res = 0  # 采集车训练上限
        self.army_train_max_num = 0  # 士兵训练数量
        self.troop_max_num = 0  # 行军队列上限

        self.max_client = 0  # 客户端登录数
        self.logout_client = 0  # 客户端退出数
        self.login_ing_client = 0  # 游戏中的客户端数

        # 校验模块
        self.check_troop_dict = {}  # 校验的部队信息

    # ==========================初始化模块数据==============================
    def init_lord_info(self):
        self.login_match_time = time.time()

        # 这下面初次赋值是都是None（因为player_all_module_info定义时为空字典），在后不确定在哪里更新信息

        self.client.LogDbg("player_all_module_info is {}".format(self.player_all_module_info))
        self.serverTime = self.player_all_module_info.get("serverTime")
        self.serverOpenTime = self.player_all_module_info.get("serverOpenTime")
        self.army = self.player_all_module_info.get("army")
        self.upgradeArmy = self.player_all_module_info.get("upgradeArmy")
        self.lord = self.player_all_module_info.get("lord")
        self.hero = self.player_all_module_info.get("hero")
        self.world = self.player_all_module_info.get("world")
        self.item = self.player_all_module_info.get("item")
        self.attribute = self.player_all_module_info.get("attribute")
        self.city = self.player_all_module_info.get("city")
        self.queue = self.player_all_module_info.get("queue")
        self.openQueueCfgIds = self.player_all_module_info.get("openQueueCfgIds")
        self.buff = self.player_all_module_info.get("buff")
        self.unlockArmyCfgIds = self.player_all_module_info.get("unlockArmyCfgIds")
        self.pendingArmy = self.player_all_module_info.get("pendingArmy")
        self.resProduce = self.player_all_module_info.get("resProduce")
        self.mailUnRead = self.player_all_module_info.get("mailUnRead")
        self.task = self.player_all_module_info.get("task")
        self.warehouse = self.player_all_module_info.get("warehouse")
        self.formations = self.player_all_module_info.get("formations")
        self.technology = self.player_all_module_info.get("technology")
        self.shop = self.player_all_module_info.get("shop")
        self.systemOpen = self.player_all_module_info.get("systemOpen")
        self.recycleBuildings = self.player_all_module_info.get("recycleBuildings")
        self.heads = self.player_all_module_info.get("heads")
        self.headFrames = self.player_all_module_info.get("headFrames")
        self.physicalStrength = self.player_all_module_info.get("physicalStrength")
        self.woundedArmy = self.player_all_module_info.get("woundedArmy")
        self.pendingHealArmy = self.player_all_module_info.get("pendingHealArmy")
        self.taskDay = self.player_all_module_info.get("taskDay")
        self.taskChapter = self.player_all_module_info.get("taskChapter")
        self.recruitPoint = self.player_all_module_info.get("recruitPoint")
        self.barrierData = self.player_all_module_info.get("barrierData")
        self.radarEvents = self.player_all_module_info.get("radarEvents")
        self.radarBase = self.player_all_module_info.get("radarBase")
        self.lordStat = self.player_all_module_info.get("lordStat")
        self.power = self.player_all_module_info.get("power")
        self.allianceTechnology = self.player_all_module_info.get("allianceTechnology")
        self.allianceInvite = self.player_all_module_info.get("allianceInvite")
        self.allianceGift = self.player_all_module_info.get("allianceGift")
        self.heroBackground = self.player_all_module_info.get("heroBackground")
        self.taskAllianceNovice = self.player_all_module_info.get("taskAllianceNovice")
        self.heroLevelResonance = self.player_all_module_info.get("heroLevelResonance")
        self.resonanceHeroTemplate = self.player_all_module_info.get("resonanceHeroTemplate")
        self.achievementBadges = self.player_all_module_info.get("achievementBadges")
        self.achievementBadgesShow = self.player_all_module_info.get("achievementBadgesShow")
        self.cityMonster = self.player_all_module_info.get("cityMonster")
        self.vip = self.player_all_module_info.get("vip")
        self.achievementPoints = self.player_all_module_info.get("achievementPoints")
        self.achievementBoxs = self.player_all_module_info.get("achievementBoxs")
        self.heroRelationshipRewardList = self.player_all_module_info.get("heroRelationshipRewardList")
        self.assetsLimit = self.player_all_module_info.get("assetsLimit")
        self.activity = self.player_all_module_info.get("activity")
        self.activityAgenda = self.player_all_module_info.get("activityAgenda")
        self.activityTaskComp = self.player_all_module_info.get("activityTaskComp")
        self.fateWheelList = self.player_all_module_info.get("fateWheelList")
        self.fateWheel = self.player_all_module_info.get("fateWheel")
        self.cityPveData = self.player_all_module_info.get("cityPveData")
        self.activityShop = self.player_all_module_info.get("activityShop")
        self.activityNewbieGrowth = self.player_all_module_info.get("activityNewbieGrowth")
        self.tide = self.player_all_module_info.get("tide")
        self.tideRuins = self.player_all_module_info.get("tideRuins")
        self.activityTotalSignIn = self.player_all_module_info.get("activityTotalSignIn")
        self.recruitComp = self.player_all_module_info.get("recruitComp")
        self.activityDungeonReward = self.player_all_module_info.get("activityDungeonReward")
        self.activityPersonalScore = self.player_all_module_info.get("activityPersonalScore")
        self.tideSuccess = self.player_all_module_info.get("tideSuccess")
        self.cityAreaUnlock = self.player_all_module_info.get("cityAreaUnlock")
        self.pay = self.player_all_module_info.get("pay")
        self.activityAchieveCastle = self.player_all_module_info.get("activityAchieveCastle")
        self.activityAllianceScore = self.player_all_module_info.get("activityAllianceScore")
        self.activityExtraDrop = self.player_all_module_info.get("activityExtraDrop")
        self.activityKraken = self.player_all_module_info.get("activityKraken")
        self.lordKillNormalMonsterStat = self.player_all_module_info.get("lordKillNormalMonsterStat")
        self.clientData = self.player_all_module_info.get("clientData")
        self.applySkins = self.player_all_module_info.get("applySkins")
        self.payFirstReward = self.player_all_module_info.get("payFirstReward")
        self.activityAccumulateRecharge = self.player_all_module_info.get("activityAccumulateRecharge")
        self.activityContinuousRecharge = self.player_all_module_info.get("activityContinuousRecharge")
        self.privilegeCard = self.player_all_module_info.get("privilegeCard")
        self.campongData = self.player_all_module_info.get("campongData")
        self.kingWarData = self.player_all_module_info.get("kingWarData")
        self.mileStoneData = self.player_all_module_info.get("mileStoneData")
        self.allianceJoin = self.player_all_module_info.get("allianceJoin")
        self.activityPass = self.player_all_module_info.get("activityPass")
        self.activitySkinCollect = self.player_all_module_info.get("activitySkinCollect")
        self.activityGift = self.player_all_module_info.get("activityGift")
        self.cityBlock = self.player_all_module_info.get("cityBlock")
        self.push = self.player_all_module_info.get("push")
        self.freeList = self.player_all_module_info.get("freeList")
        self.guideData = self.player_all_module_info.get("guideData")
        self.onlineReward = self.player_all_module_info.get("onlineReward")
        self.lordOutfit = self.player_all_module_info.get("lordOutfit")
        self.activityAncientSearch = self.player_all_module_info.get("activityAncientSearch")

        # ====================新增
        self.allianceBlock = self.player_all_module_info.get("allianceBlock")  # 联盟积木
        self.actBoss = self.player_all_module_info.get("actBoss")  # boss活动
        self.lordTalent = self.player_all_module_info.get("lordTalent")  # 领主天赋数据
        self.barrierRogue = self.player_all_module_info.get("barrierRogue")  # 肉鸽副本
        self.allianceAltar = self.player_all_module_info.get("allianceAltar")  # 联盟祭坛
        self.invitedMoveCastle = self.player_all_module_info.get("invitedMoveCastle")  # 被邀请迁城
        self.allianceCreate = self.player_all_module_info.get("allianceCreate")  # 联盟创建变化
        self.svrItems = self.player_all_module_info.get("svrItems")  # 全服物品信息
        self.freeResurrectArmy = self.player_all_module_info.get("freeResurrectArmy")  # 免费可复活士兵(募兵营)
        self.paidResurrectArmy = self.player_all_module_info.get("paidResurrectArmy")  # 付费可复活士兵(募兵营)
        self.resurrectInfo = self.player_all_module_info.get("resurrectInfo")  # 复活信息(募兵营)
        self.kingWarResurrectArmy = self.player_all_module_info.get("kingWarResurrectArmy")  # 王战复活士兵(当前剩余)
        self.kingWarResurrectInfo = self.player_all_module_info.get("kingWarResurrectInfo")  # 王战复活士兵信息
        self.arena = self.player_all_module_info.get("arena")  # 竞技场信息
        self.kingWarResurrectHelp = self.player_all_module_info.get("kingWarResurrectHelp")  # 王战复活士兵帮助信息
        self.serverSettings = self.player_all_module_info.get("serverSettings")  # 后台设置
        self.cityWall = self.player_all_module_info.get("cityWall")  # 城墙数据
        self.equip = self.player_all_module_info.get("equip")  # 装备操作数据
        self.npcTrailData = self.player_all_module_info.get("npcTrailData")  # 怪物试炼数据
        self.activityPeakArena = self.player_all_module_info.get("activityPeakArena")  # 巅峰竞技场
        self.activityParade = self.player_all_module_info.get("activityParade")  # 游园会活动
        self.seasonData = self.player_all_module_info.get("seasonData")  # 赛季数据
        self.personPvp = self.player_all_module_info.get("personPvp")  # 赛季个人pvp
        self.gvgTeam = self.player_all_module_info.get("gvgTeam")  # 联盟 gvg队伍
        self.crossWarData = self.player_all_module_info.get("crossWarData")  # 跨服战数据
        self.sandBoxChest = self.player_all_module_info.get("sandBoxChest")  # 沙盘宝箱
        self.resource = self.player_all_module_info.get("resource")  # 资源
        self.produce = self.player_all_module_info.get("produce")  # 生产建筑列表
        self.heroArtifact = self.player_all_module_info.get("heroArtifact")  # 英雄神器
        self.heroArtifactPackLv = self.player_all_module_info.get("heroArtifactPackLv")  # 英雄神器背包等级
        self.unlockFormationIds = self.player_all_module_info.get("unlockFormationIds")  # 已经解锁的编队id
        self.invasionBoss = self.player_all_module_info.get("invasionBoss")  # 沙盘boss
        self.buildThemeReward = self.player_all_module_info.get("buildThemeReward")  # 主题建筑奖励
        self.buildBlueprint = self.player_all_module_info.get("buildBlueprint")  # 建筑组合
        self.buildingPos = self.player_all_module_info.get("buildingPos")  # 建筑摆放信息
        self.buildingRecord = self.player_all_module_info.get("buildingRecord")  # 拥有建筑记录
        self.fishing = self.player_all_module_info.get("fishing")  # 钓鱼
        self.fishingGear = self.player_all_module_info.get("fishingGear")  # 钓鱼装备
        self.fishingAtlas = self.player_all_module_info.get("fishingAtlas")  # 钓鱼图鉴
        self.fishingUnlock = self.player_all_module_info.get("fishingUnlock")  # 钓鱼解锁id
        self.garrison = self.player_all_module_info.get("garrison")  # 英雄驻防信息
        self.garrisonCD = self.player_all_module_info.get("garrisonCD")  # 英雄驻防cd信息
        self.towerBabel = self.player_all_module_info.get("towerBabel")  # 通天塔信息
        self.towerBabelMaterial = self.player_all_module_info.get("towerBabelMaterial")  # 通天塔材料信息
        self.buildingAttr = self.player_all_module_info.get("buildingAttr")  # 建筑属性列表
        self.allianceCalendar = self.player_all_module_info.get("allianceCalendar")  # 联盟日历
        self.recruit = self.player_all_module_info.get("recruit")  # 招募数据
        self.recruitWishPool = self.player_all_module_info.get("recruitWishPool")  # 招募许愿池数据
        self.pveBossTower = self.player_all_module_info.get("pveBossTower")  # pve boss 塔信息
        self.allianceTransport = self.player_all_module_info.get("allianceTransport")  # 玩家联盟押镖
        self.allianceTrains = self.player_all_module_info.get("allianceTrains")  # 联盟列车数据
        self.pveMechanism = self.player_all_module_info.get("pveMechanism")  # pve机制副本信息
        self.floors = self.player_all_module_info.get("floors")  # 内城地板信息 {[x][y]=build.id}

        self.allianceBasis = self.player_all_module_info.get("allianceBasis")
        self.alliance_member_list = []  # 联盟成员列表

    # ============================更新模块数据
    def get_server_time(self):
        """
        通过计算，获取当前服务器时间
        """
        self.serverTime = self.client.heart_task.get_heart_time()
        self.client.LogDbg("server_time is {}".format(self.serverTime))
        self.cur_server_time = self.serverTime

        self.client.LogDbg("login_match_time is {}, serverTime is {}".format(self.login_match_time, self.serverTime))
        now_time = time.time()
        # self.cur_server_time = self.serverTime + (now_time - self.login_match_time)
        self.cur_server_day = math.floor((self.serverTime - self.serverOpenTime) / (3600 * 24) + 1)
        self.cur_minute = ((self.serverTime - self.serverOpenTime) % (3600 * 24))
        self.client.LogDbg("cur_server_day is {}".format(self.cur_server_day))
        self.client.LogDbg("cur_minute is {}".format(self.cur_minute))
        return self.cur_server_time

    def update_module(self, target_key):
        update_method = getattr(self, f"update_{target_key}", None)
        self.client.LogDbg("player_all_module_info is {}".format(self.player_all_module_info))
        if callable(update_method):
            update_method()

    def update_serverTime(self):
        """
        更新serverTime数据
        """
        self.serverTime = self.player_all_module_info.get("serverTime")
        self.cur_server_day = (self.serverTime - self.serverOpenTime) / 3600 + 1
        self.client.LogDbg("cur_server_day is {}".format(self.cur_server_day))
        self.client.LogDbg("After update_serverTime serverTime info is {}".format(self.serverTime))

    def update_serverOpenTime(self):
        """
        更新serverOpenTime数据
        """
        self.serverOpenTime = self.player_all_module_info.get("serverOpenTime")
        self.client.LogDbg("After update_serverOpenTime serverOpenTime info is {}".format(self.serverOpenTime))

    def update_army(self):
        """
        更新army数据
        """
        self.army = self.player_all_module_info.get("army")
        self.client.LogDbg("After update_army army info is {}".format(self.army))

    def update_lord(self):
        """
        更新army数据
        """
        self.lord = self.player_all_module_info.get("lord")
        self.client.LogDbg("After update_lord lord info is {}".format(self.lord))
        self.client.scene_task.set_aoi = False
        self.client.LogDbg("scene_task.set_aoi is {}".format(self.client.scene_task.set_aoi))

    def update_hero(self):
        """
        更新hero数据
        """
        self.hero = self.player_all_module_info.get("hero")
        # self.client.LogDbg("After update_hero hero info is {}".format(self.hero))
        self.get_hero_info()

    def update_world(self):
        """
        更新world数据
        """
        self.world = self.player_all_module_info.get("world")
        self.client.LogDbg("After update_world hero info is {}".format(self.world))

    def update_item(self):
        """
        更新item数据
        """
        self.item = self.player_all_module_info.get("item")
        # self.client.LogDbg("After update_item item info is {}".format(self.item))

    def update_attribute(self):
        """
        更新attribute数据
        """
        self.attribute = self.player_all_module_info.get("attribute")
        # self.client.LogDbg("After update_attribute attribute info is {}".format(self.attribute))
        self.get_troop_base_info()

    def update_city(self):
        """
        更新city数据
        """
        self.city = self.player_all_module_info.get("city")
        # self.client.LogDbg("After update_city city info is {}".format(self.city))

    def update_queue(self):
        """
        更新队列数据
        """
        self.queue = self.player_all_module_info.get("queue")
        self.client.LogDbg("After update_queue queue info is {}".format(self.queue))

    def update_openQueueCfgIds(self):
        """
        更新队列配置数据
        """
        self.openQueueCfgIds = self.player_all_module_info.get("openQueueCfgIds")
        # self.client.LogDbg("After update_openQueueCfgIds openQueueCfgIds info is {}".format(self.openQueueCfgIds))

    def update_buff(self):
        """
        更新任务数据
        """
        self.buff = self.player_all_module_info.get("buff")
        # self.client.LogDbg("After update_buff  buff is {}".format(self.buff))

    def update_unlockArmyCfgIds(self):
        """
        更新unlockArmyCfgIds数据
        """
        self.unlockArmyCfgIds = self.player_all_module_info.get("unlockArmyCfgIds")
        # self.client.LogDbg("After update_unlockArmyCfgIds  unlockArmyCfgIds is {}".format(self.unlockArmyCfgIds))

    def update_pendingArmy(self):
        """
        更新待收取士兵
        """
        self.pendingArmy = self.player_all_module_info.get("pendingArmy")
        # self.client.LogDbg("After update_pendingArmy  pendingArmy is {}".format(self.pendingArmy))

    def update_resProduce(self):
        """
        更新resProduce数据
        """
        self.resProduce = self.player_all_module_info.get("resProduce")
        # self.client.LogDbg("After update_resProduce  resProduce is {}".format(self.resProduce))

    def update_mailUnRead(self):
        """
        更新 mailUnRead 数据
        """
        self.mailUnRead = self.player_all_module_info.get("mailUnRead")
        # self.client.LogDbg("After update_mailUnRead  mailUnRead is {}".format(self.mailUnRead))

    def update_task(self):
        """
        更新任务数据
        """
        self.client.LogDbg("Before update_task  task is {}".format(self.task))
        self.task = self.player_all_module_info.get("task")
        # self.client.LogDbg("After update_task  task is {}".format(self.task))

    def update_warehouse(self):
        """
        更新warehouse数据
        """
        self.warehouse = self.player_all_module_info.get("warehouse")
        self.client.LogDbg("After update_warehouse  warehouse is {}".format(self.warehouse))

    def update_formations(self):
        """
        更新formations数据
        """
        self.formations = self.player_all_module_info.get("formations")
        self.client.LogDbg("After update_formations  formations is {}".format(self.formations))

    def update_technology(self):
        """
        更新update_technology数据
        """
        self.technology = self.player_all_module_info.get("technology")
        self.client.LogDbg("After update_technology  technology is {}".format(self.technology))

    def update_shop(self):
        """
        更新shop数据
        """
        self.shop = self.player_all_module_info.get("shop")
        self.client.LogDbg("After update_shop  shop is {}".format(self.shop))

    def update_recycleBuildings(self):
        """
        更新recycleBuildings数据
        """
        self.recycleBuildings = self.player_all_module_info.get("recycleBuildings")
        self.client.LogDbg("After update_recycleBuildings  recycleBuildings is {}".format(self.recycleBuildings))

    def update_heads(self):
        """
        更新heads数据
        """
        self.heads = self.player_all_module_info.get("heads")
        self.client.LogDbg("After update_heads  heads is {}".format(self.heads))

    def update_headFrames(self):
        """
        更新headFrames数据
        """
        self.headFrames = self.player_all_module_info.get("headFrames")
        self.client.LogDbg("After update_headFrames  headFrames is {}".format(self.headFrames))

    def update_physicalStrength(self):
        """
        更新physicalStrength数据
        @return:
        """
        self.physicalStrength = self.player_all_module_info.get("physicalStrength")
        self.client.LogDbg("After update_physicalStrength  physicalStrength is {}".format(self.physicalStrength))

    def update_woundedArmy(self):
        """
        更新physicalStrength数据
        """
        self.woundedArmy = self.player_all_module_info.get("woundedArmy")
        self.client.LogDbg("After update_woundedArmy  woundedArmy is {}".format(self.woundedArmy))

    def update_pendingHealArmy(self):
        """
        更新 pendingHealArmy 数据
        """
        self.pendingHealArmy = self.player_all_module_info.get("pendingHealArmy")
        self.client.LogDbg("After update_pendingHealArmy  pendingHealArmy is {}".format(self.pendingHealArmy))

    def update_taskDay(self):
        """
        更新 taskDay 数据
        """
        self.taskDay = self.player_all_module_info.get("taskDay")
        self.client.LogDbg("After update_taskDay  taskDay is {}".format(self.taskDay))

    def update_taskChapter(self):
        """
        更新 taskChapter 数据
        """
        self.taskChapter = self.player_all_module_info.get("taskChapter")
        self.client.LogDbg("After update_taskChapter  taskChapter is {}".format(self.taskChapter))

    def update_recruitPoint(self):
        """
        更新 recruitPoint 数据
        """
        self.recruitPoint = self.player_all_module_info.get("recruitPoint")
        self.client.LogDbg("After update_recruitPoint  recruitPoint is {}".format(self.recruitPoint))

    def update_barrierData(self):
        """
        更新 barrierData 数据
        """
        self.barrierData = self.player_all_module_info.get("barrierData")
        self.client.LogDbg("After update_barrierData  barrierData is {}".format(self.barrierData))

    def update_radarEvents(self):
        """
        更新 radarEvents 数据
        """
        self.radarEvents = self.player_all_module_info.get("radarEvents")
        self.client.LogDbg("After update_radarEvents  radarEvents is {}".format(self.radarEvents))

    def update_radarBase(self):
        """
        更新 radarBase 数据
        """
        self.radarBase = self.player_all_module_info.get("radarBase")
        self.client.LogDbg("After update_radarBase  radarBase is {}".format(self.radarBase))

    def update_lordStat(self):
        """
        更新 lordStat 数据
        """
        self.lordStat = self.player_all_module_info.get("lordStat")
        self.client.LogDbg("After update_lordStat  lordStat is {}".format(self.lordStat))

    def update_power(self):
        """
        更新 power 数据
        """
        self.power = self.player_all_module_info.get("power")
        self.client.LogDbg("After update_power  power is {}".format(self.power))

    def update_allianceTechnology(self):
        """
        更新 allianceTechnology 数据
        """
        self.allianceTechnology = self.player_all_module_info.get("allianceTechnology")
        self.client.LogDbg("After update_allianceTechnology  allianceTechnology is {}".format(self.allianceTechnology))

    def update_allianceInvite(self):
        """
        更新 allianceInvite 数据
        """
        self.allianceInvite = self.player_all_module_info.get("allianceInvite")
        self.client.LogDbg("After update_allianceInvite  allianceInvite is {}".format(self.allianceInvite))

    def update_allianceGift(self):
        """
        更新 allianceGift 数据
        """
        self.allianceGift = self.player_all_module_info.get("allianceGift")
        self.client.LogDbg("After update_allianceGift  allianceGift is {}".format(self.allianceGift))

    def update_heroBackground(self):
        """
        更新 heroBackground 数据
        """
        self.heroBackground = self.player_all_module_info.get("heroBackground")
        self.client.LogDbg("After update_heroBackground  heroBackground is {}".format(self.heroBackground))

    def update_taskAllianceNovice(self):
        """
        更新 taskAllianceNovice 数据
        """
        self.taskAllianceNovice = self.player_all_module_info.get("taskAllianceNovice")
        self.client.LogDbg("After update_taskAllianceNovice taskAllianceNovice is {}".format(self.taskAllianceNovice))

    def update_heroLevelResonance(self):
        """
        更新 heroLevelResonance 数据
        """
        self.heroLevelResonance = self.player_all_module_info.get("heroLevelResonance")
        self.client.LogDbg("After update_heroLevelResonance heroLevelResonance is {}".format(self.heroLevelResonance))

    def update_resonanceHeroTemplate(self):
        """
        更新 resonanceHeroTemplate 数据
        """
        self.resonanceHeroTemplate = self.player_all_module_info.get("resonanceHeroTemplate")
        self.client.LogDbg(
            "After update_resonanceHeroTemplate resonanceHeroTemplate is {}".format(self.resonanceHeroTemplate))

    def update_achievementBadges(self):
        """
        更新 achievementBadges 数据
        """
        self.achievementBadges = self.player_all_module_info.get("achievementBadges")
        self.client.LogDbg("After update_achievementBadges achievementBadges is {}".format(self.achievementBadges))

    def update_achievementBadgesShow(self):
        """
        更新 achievementBadgesShow 数据
        """
        self.achievementBadgesShow = self.player_all_module_info.get("achievementBadgesShow")
        self.client.LogDbg(
            "After update_achievementBadgesShow achievementBadgesShow is {}".format(self.achievementBadgesShow))

    def update_cityMonster(self):
        """
        更新 cityMonster 数据
        """
        self.cityMonster = self.player_all_module_info.get("cityMonster")
        self.client.LogDbg("After update_cityMonster cityMonster is {}".format(self.cityMonster))

    def update_vip(self):
        """
        更新 vip 数据
        """
        self.vip = self.player_all_module_info.get("vip")
        self.client.LogDbg("After update_vip vip is {}".format(self.vip))

    def update_achievementPoints(self):
        """
        更新 achievementPoints 数据
        """
        self.achievementPoints = self.player_all_module_info.get("achievementPoints")
        self.client.LogDbg("After update_achievementPoints achievementPoints is {}".format(self.achievementPoints))

    def update_achievementBoxs(self):
        """
        更新 achievementBoxs 数据
        """
        self.achievementBoxs = self.player_all_module_info.get("achievementBoxs")
        self.client.LogDbg("After update_achievementBoxs achievementBoxs is {}".format(self.achievementBoxs))

    def update_heroRelationshipRewardList(self):
        """
        更新 heroRelationshipRewardList 数据
        """
        self.heroRelationshipRewardList = self.player_all_module_info.get("heroRelationshipRewardList")
        self.client.LogDbg("After update_heroRelationshipRewardList heroRelationshipRewardList is {}".format(
            self.heroRelationshipRewardList))

    def update_assetsLimit(self):
        """
        更新 assetsLimit 数据
        """
        self.assetsLimit = self.player_all_module_info.get("assetsLimit")
        self.client.LogDbg("After update_assetsLimit assetsLimit is {}".format(self.assetsLimit))

    def update_activity(self):
        """
        更新 activity 数据
        """
        self.activity = self.player_all_module_info.get("activity")
        self.client.LogDbg("After update_activity activity is {}".format(self.activity))

    def update_activityAgenda(self):
        """
        更新 activityAgenda 数据
        """
        self.activityAgenda = self.player_all_module_info.get("activityAgenda")
        self.client.LogDbg("After update_activityAgenda activityAgenda is {}".format(self.activityAgenda))

    def update_fateWheelList(self):
        """
        更新 fateWheelList 数据
        """
        self.fateWheelList = self.player_all_module_info.get("fateWheelList")
        self.client.LogDbg("After update_fateWheelList fateWheelList is {}".format(self.fateWheelList))

    def update_fateWheel(self):
        """
        更新 fateWheel 数据
        """
        self.fateWheel = self.player_all_module_info.get("fateWheel")
        self.client.LogDbg("After update_fateWheel fateWheel is {}".format(self.fateWheel))

    def update_cityPveData(self):
        """
        更新 cityPveData 数据
        """
        self.cityPveData = self.player_all_module_info.get("cityPveData")
        self.client.LogDbg("After update_cityPveData cityPveData is {}".format(self.cityPveData))

    def update_activityShop(self):
        """
        更新 activityShop 数据
        """
        self.activityShop = self.player_all_module_info.get("activityShop")
        self.client.LogDbg("After update_activityShop activityShop is {}".format(self.activityShop))

    def update_activityNewbieGrowth(self):
        """
        更新 activityNewbieGrowth 数据
        """
        self.activityNewbieGrowth = self.player_all_module_info.get("activityNewbieGrowth")
        self.client.LogDbg(
            "After update_activityNewbieGrowth activityNewbieGrowth is {}".format(self.activityNewbieGrowth))

    def update_tide(self):
        """
        更新 tide 数据
        """
        self.tide = self.player_all_module_info.get("tide")
        self.client.LogDbg("After update_tide tide is {}".format(self.tide))

    def update_tideRuins(self):
        """
        更新 tideRuins 数据
        """
        self.tideRuins = self.player_all_module_info.get("tideRuins")
        self.client.LogDbg("After update_tideRuins tideRuins is {}".format(self.tideRuins))

    def update_activityTotalSignIn(self):
        """
        更新 activityTotalSignIn 数据
        """
        self.activityTotalSignIn = self.player_all_module_info.get("activityTotalSignIn")
        self.client.LogDbg(
            "After update_activityTotalSignIn activityTotalSignIn is {}".format(self.activityTotalSignIn))

    def update_recruitComp(self):
        """
        更新 recruitComp 数据
        """
        self.recruitComp = self.player_all_module_info.get("recruitComp")
        self.client.LogDbg("After update_recruitComp recruitComp is {}".format(self.recruitComp))

    def update_activityDungeonReward(self):
        """
        更新 activityDungeonReward 数据
        """
        self.activityDungeonReward = self.player_all_module_info.get("activityDungeonReward")
        self.client.LogDbg(
            "After update_activityDungeonReward activityDungeonReward is {}".format(self.activityDungeonReward))

    def update_activityPersonalScore(self):
        """
        更新 activityPersonalScore 数据
        """
        self.activityPersonalScore = self.player_all_module_info.get("activityPersonalScore")
        self.client.LogDbg(
            "After update_activityPersonalScore activityPersonalScore is {}".format(self.activityPersonalScore))

    def update_tideSuccess(self):
        """
        更新 tideSuccess 数据
        """
        self.tideSuccess = self.player_all_module_info.get("tideSuccess")
        self.client.LogDbg("After update_tideSuccess tideSuccess is {}".format(self.tideSuccess))

    def update_cityAreaUnlock(self):
        """
        更新 cityAreaUnlock 数据
        """
        self.cityAreaUnlock = self.player_all_module_info.get("cityAreaUnlock")
        # self.client.LogDbg("After update_cityAreaUnlock cityAreaUnlock is {}".format(self.cityAreaUnlock))

    def update_pay(self):
        """
        更新 pay 数据
        """
        self.pay = self.player_all_module_info.get("pay")
        self.client.LogDbg("After update_pay pay is {}".format(self.pay))

    def update_activityAchieveCastle(self):
        """
        更新 cityAreaUnlock 数据
        """
        self.activityAchieveCastle = self.player_all_module_info.get("activityAchieveCastle")
        self.client.LogDbg("After update_activityAchieveCastle cityAreaUnlock is {}".format(self.activityAchieveCastle))

    def update_activityAllianceScore(self):
        """
        更新 activityAllianceScore 数据
        """
        self.activityAllianceScore = self.player_all_module_info.get("activityAllianceScore")
        self.client.LogDbg(
            "After update_activityAllianceScore activityAllianceScore is {}".format(self.activityAllianceScore))

    def update_activityExtraDrop(self):
        """
        更新 activityExtraDrop 数据
        """
        self.activityExtraDrop = self.player_all_module_info.get("activityExtraDrop")
        self.client.LogDbg("After update_activityExtraDrop activityExtraDrop is {}".format(self.activityExtraDrop))

    def update_activityKraken(self):
        """
        更新 activityKraken 数据
        """
        self.activityKraken = self.player_all_module_info.get("activityKraken")
        self.client.LogDbg("After update_activityKraken activityKraken is {}".format(self.activityKraken))

    def update_lordKillNormalMonsterStat(self):
        """
        更新 lordKillNormalMonsterStat 数据
        """
        self.lordKillNormalMonsterStat = self.player_all_module_info.get("lordKillNormalMonsterStat")
        self.client.LogDbg("After update_lordKillNormalMonsterStat lordKillNormalMonsterStat is {}".format(
            self.lordKillNormalMonsterStat))

    def update_clientData(self):
        """
        更新 clientData 数据
        """
        self.clientData = self.player_all_module_info.get("clientData")
        self.client.LogDbg("After update_clientData clientData is {}".format(self.clientData))

    def update_applySkins(self):
        """
        更新 applySkins 数据
        """
        self.applySkins = self.player_all_module_info.get("applySkins")
        self.client.LogDbg("After update_applySkins applySkins is {}".format(self.applySkins))

    def update_payFirstReward(self):
        """
        更新 payFirstReward 数据
        """
        self.payFirstReward = self.player_all_module_info.get("payFirstReward")
        self.client.LogDbg("After update_payFirstReward payFirstReward is {}".format(self.payFirstReward))

    def update_activityAccumulateRecharge(self):
        """
        更新 activityAccumulateRecharge 数据
        """
        self.activityAccumulateRecharge = self.player_all_module_info.get("activityAccumulateRecharge")
        self.client.LogDbg("After update_activityAccumulateRecharge activityAccumulateRecharge is {}".format(
            self.activityAccumulateRecharge))

    def update_activityContinuousRecharge(self):
        """
        更新 activityContinuousRecharge 数据
        """
        self.activityContinuousRecharge = self.player_all_module_info.get("activityContinuousRecharge")
        self.client.LogDbg("After update_activityContinuousRecharge activityContinuousRecharge is {}".format(
            self.activityContinuousRecharge))

    def update_privilegeCard(self):
        """
        更新 privilegeCard 数据
        """
        self.privilegeCard = self.player_all_module_info.get("privilegeCard")
        self.client.LogDbg("After update_privilegeCard privilegeCard is {}".format(self.privilegeCard))

    def update_campongData(self):
        """
        更新 campongData 数据
        """
        self.campongData = self.player_all_module_info.get("campongData")
        self.client.LogDbg("After update_campongData campongData is {}".format(self.campongData))

    def update_kingWarData(self):
        """
        更新 kingWarData 数据
        """
        self.kingWarData = self.player_all_module_info.get("kingWarData")
        self.client.LogDbg("After update_kingWarData kingWarData is {}".format(self.kingWarData))

    def update_mileStoneData(self):
        """
        更新 mileStoneData 数据
        """
        self.mileStoneData = self.player_all_module_info.get("mileStoneData")
        self.client.LogDbg("After update_mileStoneData mileStoneData is {}".format(self.mileStoneData))

    def update_allianceJoin(self):
        """
        更新 allianceJoin 数据
        """
        self.allianceJoin = self.player_all_module_info.get("allianceJoin")
        self.client.LogDbg("After update_allianceJoin allianceJoin is {}".format(self.allianceJoin))

    def update_activityPass(self):
        """
        更新 activityPass 数据
        """
        self.activityPass = self.player_all_module_info.get("activityPass")
        self.client.LogDbg("After update_activityPass activityPass is {}".format(self.activityPass))

    def update_activitySkinCollect(self):
        """
        更新 activitySkinCollect 数据
        """
        self.update_activitySkinCollect = self.player_all_module_info.get("activitySkinCollect")
        self.client.LogDbg(
            "After update_activitySkinCollect activitySkinCollect is {}".format(self.activitySkinCollect))

    def update_activityGift(self):
        """
        更新 activityGift 数据
        """
        self.activityGift = self.player_all_module_info.get("activityGift")
        self.client.LogDbg("After update_activityGift activityGift is {}".format(self.activityGift))

    def update_cityBlock(self):
        """
        更新 cityBlock 数据
        """
        self.cityBlock = self.player_all_module_info.get("cityBlock")
        self.client.LogDbg("After update_cityBlock cityBlock is {}".format(self.cityBlock))

    def update_push(self):
        """
        更新 push 数据
        """
        self.push = self.player_all_module_info.get("push")
        self.client.LogDbg("After update_push push is {}".format(self.push))

    def update_freeList(self):
        """
        更新 freeList 数据
        """
        self.freeList = self.player_all_module_info.get("freeList")
        self.client.LogDbg("After update_freeList freeList is {}".format(self.freeList))

    def update_guideData(self):
        """
        更新 guideData 数据
        """
        self.guideData = self.player_all_module_info.get("guideData")
        self.client.LogDbg("After update_guideData guideData is {}".format(self.guideData))

    def update_onlineReward(self):
        """
        更新 onlineReward 数据
        """
        self.onlineReward = self.player_all_module_info.get("onlineReward")
        self.client.LogDbg("After update_onlineReward onlineReward is {}".format(self.onlineReward))

    def update_lordOutfit(self):
        """
        更新 lordOutfit 数据
        """
        self.lordOutfit = self.player_all_module_info.get("lordOutfit")
        self.client.LogDbg("After update_lordOutfit lordOutfit is {}".format(self.lordOutfit))

    def update_activityAncientSearch(self):
        """
        更新 activityAncientSearch 数据
        """
        self.activityAncientSearch = self.player_all_module_info.get("activityAncientSearch")
        self.client.LogDbg(
            "After update_activityAncientSearch activityAncientSearch is {}".format(self.activityAncientSearch))

    # ============================新增
    def update_allianceBlock(self):
        """
        更新 allianceBlock 数据
        """
        self.allianceBlock = self.player_all_module_info.get("allianceBlock")
        self.client.LogDbg("After update_allianceBlock allianceBlock is {}".format(self.allianceBlock))

    def update_actBoss(self):
        """
        更新 actBoss 数据
        """
        self.actBoss = self.player_all_module_info.get("actBoss")
        self.client.LogDbg("After update_actBoss actBoss is {}".format(self.actBoss))

    def update_lordTalent(self):
        """
        更新 lordTalent 数据
        """
        self.lordTalent = self.player_all_module_info.get("lordTalent")
        self.client.LogDbg("After update_lordTalent lordTalent is {}".format(self.lordTalent))

    def update_barrierRogue(self):
        """
        更新 barrierRogue 数据
        """
        self.barrierRogue = self.player_all_module_info.get("barrierRogue")
        self.client.LogDbg("After update_barrierRogue barrierRogue is {}".format(self.barrierRogue))

    def update_allianceAltar(self):
        """
        更新 allianceAltar 数据
        """
        self.allianceAltar = self.player_all_module_info.get("allianceAltar")
        self.client.LogDbg("After update_allianceAltar allianceAltar is {}".format(self.allianceAltar))

    def update_invitedMoveCastle(self):
        """
        更新 invitedMoveCastle 数据
        """
        self.invitedMoveCastle = self.player_all_module_info.get("invitedMoveCastle")
        self.client.LogDbg("After update_invitedMoveCastle invitedMoveCastle is {}".format(self.invitedMoveCastle))

    def update_allianceCreate(self):
        """
        更新 allianceCreate 数据
        """
        self.allianceCreate = self.player_all_module_info.get("allianceCreate")
        self.client.LogDbg("After update_allianceCreate allianceCreate is {}".format(self.allianceCreate))

    def update_svrItems(self):
        """
        更新 svrItems 数据
        """
        self.svrItems = self.player_all_module_info.get("svrItems")
        self.client.LogDbg("After update_svrItems svrItems is {}".format(self.svrItems))

    def update_freeResurrectArmy(self):
        """
        更新 freeResurrectArmy 数据
        """
        self.freeResurrectArmy = self.player_all_module_info.get("freeResurrectArmy")
        self.client.LogDbg("After update_freeResurrectArmy freeResurrectArmy is {}".format(self.freeResurrectArmy))

    def update_paidResurrectArmy(self):
        """
        更新 paidResurrectArmy 数据
        """
        self.paidResurrectArmy = self.player_all_module_info.get("paidResurrectArmy")
        self.client.LogDbg("After update_paidResurrectArmy paidResurrectArmy is {}".format(self.paidResurrectArmy))

    def update_resurrectInfo(self):
        """
        更新 resurrectInfo 数据
        """
        self.resurrectInfo = self.player_all_module_info.get("resurrectInfo")
        self.client.LogDbg("After update_resurrectInfo resurrectInfo is {}".format(self.resurrectInfo))

    def update_kingWarResurrectArmy(self):
        """
        更新 kingWarResurrectArmy 数据
        """
        self.kingWarResurrectArmy = self.player_all_module_info.get("kingWarResurrectArmy")
        self.client.LogDbg(
            "After update_kingWarResurrectArmy kingWarResurrectArmy is {}".format(self.kingWarResurrectArmy))

    def update_kingWarResurrectInfo(self):
        """
        更新 kingWarResurrectInfo 数据
        """
        self.kingWarResurrectInfo = self.player_all_module_info.get("kingWarResurrectInfo")
        self.client.LogDbg(
            "After update_kingWarResurrectInfo kingWarResurrectInfo is {}".format(self.kingWarResurrectInfo))

    def update_arena(self):
        """
        更新 arena 数据
        """
        self.arena = self.player_all_module_info.get("arena")
        self.client.LogDbg("After update_arena arena is {}".format(self.arena))

    def update_kingWarResurrectHelp(self):
        """
        更新 kingWarResurrectHelp 数据
        """
        self.kingWarResurrectHelp = self.player_all_module_info.get("kingWarResurrectHelp")
        self.client.LogDbg(
            "After update_kingWarResurrectHelp kingWarResurrectHelp is {}".format(self.kingWarResurrectHelp))

    def update_serverSettings(self):
        """
        更新 serverSettings 数据
        """
        self.serverSettings = self.player_all_module_info.get("serverSettings")
        self.client.LogDbg("After update_serverSettings serverSettings is {}".format(self.serverSettings))

    def update_cityWall(self):
        """
        更新 cityWall 数据
        """
        self.cityWall = self.player_all_module_info.get("cityWall")
        self.client.LogDbg("After update_cityWall cityWall is {}".format(self.cityWall))

    def update_equip(self):
        """
        更新 equip 数据
        """
        self.equip = self.player_all_module_info.get("equip")
        self.client.LogDbg("After update_equip equip is {}".format(self.equip))

    def update_npcTrailData(self):
        """
        更新 npcTrailData 数据
        """
        self.npcTrailData = self.player_all_module_info.get("npcTrailData")
        self.client.LogDbg("After update_npcTrailData npcTrailData is {}".format(self.npcTrailData))

    def update_activityPeakArena(self):
        """
        更新 activityPeakArena 数据
        """
        self.activityPeakArena = self.player_all_module_info.get("activityPeakArena")
        self.client.LogDbg("After update_activityPeakArena activityPeakArena is {}".format(self.activityPeakArena))

    def update_activityParade(self):
        """
        更新 activityParade 数据
        """
        self.activityParade = self.player_all_module_info.get("activityParade")
        self.client.LogDbg("After update_activityParade activityParade is {}".format(self.activityParade))

    def update_seasonData(self):
        """
        更新 seasonData 数据
        """
        self.seasonData = self.player_all_module_info.get("seasonData")
        self.client.LogDbg("After update_seasonData seasonData is {}".format(self.seasonData))

    def update_personPvp(self):
        """
        更新 personPvp 数据
        """
        self.personPvp = self.player_all_module_info.get("personPvp")
        self.client.LogDbg("After update_personPvp personPvp is {}".format(self.personPvp))

    def update_gvgTeam(self):
        """
        更新 gvgTeam 数据
        """
        self.gvgTeam = self.player_all_module_info.get("gvgTeam")
        self.client.LogDbg("After update_gvgTeam gvgTeam is {}".format(self.gvgTeam))

    def update_crossWarData(self):
        """
        更新 crossWarData 数据
        """
        self.crossWarData = self.player_all_module_info.get("crossWarData")
        self.client.LogDbg("After update_crossWarData crossWarData is {}".format(self.crossWarData))

    def update_sandBoxChest(self):
        """
        更新 sandBoxChest 数据
        """
        self.sandBoxChest = self.player_all_module_info.get("sandBoxChest")
        self.client.LogDbg("After update_sandBoxChest sandBoxChest is {}".format(self.sandBoxChest))

    def update_resource(self):
        """
        更新 resource 数据
        """
        self.resource = self.player_all_module_info.get("resource")
        self.client.LogDbg("After update_resource resource is {}".format(self.resource))

    def update_produce(self):
        """
        更新 produce 数据
        """
        self.produce = self.player_all_module_info.get("produce")
        # self.client.LogDbg("After update_produce produce is {}".format(self.produce))

    def update_heroArtifact(self):
        """
        更新 heroArtifact 数据
        """
        self.heroArtifact = self.player_all_module_info.get("heroArtifact")
        self.client.LogDbg("After update_heroArtifact heroArtifact is {}".format(self.heroArtifact))

    def update_heroArtifactPackLv(self):
        """
        更新 heroArtifactPackLv 数据
        """
        self.heroArtifactPackLv = self.player_all_module_info.get("heroArtifactPackLv")
        self.client.LogDbg("After update_heroArtifactPackLv heroArtifactPackLv is {}".format(self.heroArtifactPackLv))

    def update_unlockFormationIds(self):
        """
        更新 unlockFormationIds 数据
        """
        self.unlockFormationIds = self.player_all_module_info.get("unlockFormationIds")
        self.client.LogDbg("After update_unlockFormationIds unlockFormationIds is {}".format(self.unlockFormationIds))

    def update_invasionBoss(self):
        """
        更新 invasionBoss 数据
        """
        self.invasionBoss = self.player_all_module_info.get("invasionBoss")
        self.client.LogDbg("After update_invasionBoss invasionBoss is {}".format(self.invasionBoss))

    def update_buildThemeReward(self):
        """
        更新 buildThemeReward 数据
        """
        self.buildThemeReward = self.player_all_module_info.get("buildThemeReward")
        self.client.LogDbg("After update_buildThemeReward buildThemeReward is {}".format(self.buildThemeReward))

    def update_buildBlueprint(self):
        """
        更新 buildBlueprint 数据
        """
        self.buildBlueprint = self.player_all_module_info.get("buildBlueprint")
        self.client.LogDbg("After update_buildBlueprint buildBlueprint is {}".format(self.buildBlueprint))

    def update_buildingPos(self):
        """
        更新 buildingPos 数据
        """
        self.buildingPos = self.player_all_module_info.get("buildingPos")
        self.client.LogDbg("After update_buildingPos buildingPos is {}".format(self.buildingPos))

    def update_buildingRecord(self):
        """
        更新 buildingRecord 数据
        """
        self.buildingRecord = self.player_all_module_info.get("buildingRecord")
        self.client.LogDbg("After update_buildingRecord buildingRecord is {}".format(self.buildingRecord))

    def update_fishing(self):
        """
        更新 fishing 数据
        """
        self.fishing = self.player_all_module_info.get("fishing")
        self.client.LogDbg("After update_fishing fishing is {}".format(self.fishing))

    def update_fishingGear(self):
        """
        更新 fishingGear 数据
        """
        self.fishingGear = self.player_all_module_info.get("fishingGear")
        self.client.LogDbg("After update_fishingGear fishingGear is {}".format(self.fishingGear))

    def update_fishingAtlas(self):
        """
        更新 fishingAtlas 数据
        """
        self.fishingAtlas = self.player_all_module_info.get("fishingAtlas")
        self.client.LogDbg("After update_fishingAtlas fishingAtlas is {}".format(self.fishingAtlas))

    def update_fishingUnlock(self):
        """
        更新 fishingUnlock 数据
        """
        self.fishingUnlock = self.player_all_module_info.get("fishingUnlock")
        self.client.LogDbg("After update_fishingUnlock fishingUnlock is {}".format(self.fishingUnlock))

    def update_garrison(self):
        """
        更新 garrison 数据
        """
        self.garrison = self.player_all_module_info.get("garrison")
        self.client.LogDbg("After update_garrison garrison is {}".format(self.garrison))

    def update_garrisonCD(self):
        """
        更新 garrisonCD 数据
        """
        self.garrisonCD = self.player_all_module_info.get("garrisonCD")
        self.client.LogDbg("After update_garrisonCD garrisonCD is {}".format(self.garrisonCD))

    def update_towerBabel(self):
        """
        更新 towerBabel 数据
        """
        self.towerBabel = self.player_all_module_info.get("towerBabel")
        self.client.LogDbg("After update_towerBabel towerBabel is {}".format(self.towerBabel))

    def update_towerBabelMaterial(self):
        """
        更新 towerBabelMaterial 数据
        """
        self.towerBabelMaterial = self.player_all_module_info.get("towerBabelMaterial")
        self.client.LogDbg("After update_towerBabelMaterial towerBabelMaterial is {}".format(self.towerBabelMaterial))

    def update_buildingAttr(self):
        """
        更新 buildingAttr 数据
        """
        self.buildingAttr = self.player_all_module_info.get("buildingAttr")
        self.client.LogDbg("After update_buildingAttr buildingAttr is {}".format(self.buildingAttr))

    def update_allianceCalendar(self):
        """
        更新 allianceCalendar 数据
        """
        self.allianceCalendar = self.player_all_module_info.get("allianceCalendar")
        self.client.LogDbg("After update_allianceCalendar allianceCalendar is {}".format(self.allianceCalendar))

    def update_recruit(self):
        """
        更新 recruit 数据
        """
        self.recruit = self.player_all_module_info.get("recruit")
        self.client.LogDbg("After update_recruit recruit is {}".format(self.recruit))

    def update_recruitWishPool(self):
        """
        更新 recruitWishPool 数据
        """
        self.recruitWishPool = self.player_all_module_info.get("recruitWishPool")
        self.client.LogDbg("After update_recruitWishPool recruitWishPool is {}".format(self.recruitWishPool))

    def update_pveBossTower(self):
        """
        更新 pveBossTower 数据
        """
        self.pveBossTower = self.player_all_module_info.get("pveBossTower")
        self.client.LogDbg("After update_pveBossTower pveBossTower is {}".format(self.pveBossTower))

    def update_allianceTransport(self):
        """
        更新 allianceTransport 数据
        """
        self.allianceTransport = self.player_all_module_info.get("allianceTransport")
        self.client.LogDbg("After update_allianceTransport allianceTransport is {}".format(self.allianceTransport))

    def update_allianceTrains(self):
        """
        更新 allianceTrains 数据
        """
        self.allianceTrains = self.player_all_module_info.get("allianceTrains")
        self.client.LogDbg("After update_allianceTrains allianceTrains is {}".format(self.allianceTrains))

    def update_pveMechanism(self):
        """
        更新 pveMechanism 数据
        """
        self.pveMechanism = self.player_all_module_info.get("pveMechanism")
        self.client.LogDbg("After update_pveMechanism pveMechanism is {}".format(self.pveMechanism))

    def update_floors(self):
        """
        更新 floors 数据
        """
        self.floors = self.player_all_module_info.get("floors")
        self.client.LogDbg("After update_floors floors is {}".format(self.floors))

    def update_allianceBasis(self):
        """
        更新 allianceBasis 数据
        """
        self.allianceBasis = self.player_all_module_info.get("allianceBasis")
        # self.client.LogDbg("After update_allianceBasis allianceBasis is {}".format(self.allianceBasis))

    # =====================================================================
    def update_sync_module_data(self, sproto_name, source_dict, target_key=None, check_key=False):
        self.client.LogDbg("player_all_module_info is {}".format(self.player_all_module_info))
        global ALLIANCE_MASS_TROOP
        if sproto_name == "syncAddSceneObj":
            # SceneObjType.lua[TROOP_PLAYER 玩家部队，TROOP_RADAR雷达部队， TROOP_RADAR_MONTAGE拼接部队 ]
            # 队列相关处理， 增加队列
            # self.client.LogDbg("source_dict is {}".format(source_dict))
            # 102为队列类型
            if source_dict.get("sceneObj").get(
                    "ownerId") == self.client.uid:  # and source_dict.get("sceneObj").get("type") == 102
                # self.all_self_troop.append(source_dict)
                # SceneObjType TROOP_PLAYER        = 102,    -- 玩家部队  TROOP_RALLY         = 105,    -- 集结部队
                if source_dict.get("sceneObj").get("type") == 102:
                    self.update_all_self_troop(source_dict)
                    troop_id = source_dict.get("sceneObj").get("id")
                    troop_type = source_dict.get("sceneObj").get("type")
                    rally_wait_time = source_dict.get("sceneObj").get("troop").get("rallyWaitTime")
                    if rally_wait_time:
                        self.add_mass_troop(source_dict.get("sceneObj"))
                    if troop_id not in self.troop_can_speed_up:  # and troop_type in [SceneObjStatusType.get("MARCHING"), SceneObjStatusType.get("RALLYING")]
                        self.troop_can_speed_up.append(troop_id)
                    self.client.LogDbg(
                        "speed up count is {}, troop_can_speed_up is {}".format(len(self.troop_can_speed_up),
                                                                                self.troop_can_speed_up))
                elif source_dict.get("sceneObj").get("type") in [107, 106]:
                    self.update_radar_troop(source_dict)
                    self.client.LogDbg(
                        "radar_troop is {}".format(self.radar_troop))
                self.get_hero_in_troop()

            # self.client.LogDbg("troop_can_speed_up is {}".format(self.troop_can_speed_up))
            # self.client.LogDbg("all_self_troop is {}".format(self.all_self_troop))
        elif sproto_name == "syncRemoveSelfTroop":
            # 队列相关处理， 移除队列
            troop_id = source_dict.get("id")
            self.remove_from_all_self_troop(troop_id)
            if troop_id in self.troop_can_speed_up:
                self.troop_can_speed_up.remove(troop_id)
            self.client.LogDbg("After remove troop_can_speed_up is {}".format(self.troop_can_speed_up))
        elif sproto_name == "syncAddBattlePanelInfo":
            # 集结和个人都会推送syncAddBattlePanelInfo，battlePanelType等于1为集结，2为个人
            if source_dict.get("battlePanelInfo").get("battlePanelType") == 1:
                # 增加集结队列
                troop_id = source_dict.get("battlePanelInfo").get("id")
                owner_id = source_dict.get("battlePanelInfo").get("attackTroop").get("playerUId")
                attack_aid = source_dict.get("battlePanelInfo").get("attackTroop").get("aid")
                # troop_type = source_dict.get("battlePanelInfo").get("battlePanelType")
                if troop_id not in self.troop_can_mass and self.client.uid != owner_id and self.client.aid == attack_aid:
                    self.troop_can_mass.append(troop_id)
                self.client.LogDbg("111 troop_can_mass is {}".format(self.troop_can_mass))
            else:
                self.client.LogDbg("syncAddBattlePanelInfo type is 2")
        elif sproto_name == "syncAoiUpdateData":
            self.init_all_self_troop(source_dict)
        # elif sproto_name == "syncPlayerInfo" and target_key == "task":
        #     # task需要特殊处理，获取到task的类型

        elif sproto_name in push:
            # 其余推送的统一处理
            # self.client.LogDbg("sproto_name is {}, request_dic is {}, check_key is {}".format(sproto_name, source_dict, check_key))
            config = push[sproto_name]
            # self.client.LogDbg("config is {}".format(config))
            update_type_class = config["updateType"]
            # self.client.LogDbg("Before update player_all_module_info is {}".format(self.player_all_module_info))

            keys_to_extract = ['changes', 'news', 'removes']
            # source = source_dict.get("result")
            source = source_dict
            operation_source = self.extract_keys_recursive(source, keys_to_extract, target_key)
            self.client.LogDbg("player_all_module_info is {}".format(self.player_all_module_info))
            # self.client.LogDbg("source is {}".format(source))
            # self.client.LogDbg("operation_source is {}".format(operation_source))
            if target_key == "task":
                return
            if operation_source.get("update", 0):
                del operation_source["update"]
                # 如果包含指定键，进一步解析
                for key, value in operation_source.items():
                    # self.client.LogDbg("key is {}, value is {}".format(key, value))
                    # task特殊处理

                    # if check_key == "task":
                    #     if key == 'changes':
                    #         changes_info = self.player_all_module_info["task"][]
                    #
                    #         task_id = next(iter(task_id_info.keys()))

                    if key == 'changes':
                        route_type = 'update'
                    elif key == 'removes':
                        route_type = 'removes'
                        if list(value.keys())[0] in ["item", "attribute"]:
                            break
                    else:
                        route_type = 'update'
                    if key == "update":
                        break
                    self.client.LogDbg(
                        "value is {}, config is {}, sproto_name is {}, route_type is {}".format(value, config,
                                                                                                sproto_name,
                                                                                                route_type))
                    update_type_instance = update_type_class(value, self.player_all_module_info, config, sproto_name,
                                                             route_type)
                    # self.client.LogDbg("update_type_instance is {}".format(update_type_instance))
                    try:
                        update_type_instance.filter_data()
                        self.handle_operation_type(update_type_instance, config)
                    except Exception as e:
                        self.handle_exception(e, source, config, update_type_instance)
            else:
                # 否则直接调用 update_type_class 函数
                update_type_instance = update_type_class(source, self.player_all_module_info, config, sproto_name)
                try:
                    update_type_instance.filter_data()
                    self.handle_operation_type(update_type_instance, config)
                except Exception as e:
                    self.handle_exception(e, source, config, update_type_instance)
            self.update_module(target_key)
            # self.client.LogDbg("After update player_all_module_info is {}".format(self.player_all_module_info))

    def handle_operation_type(self, update_type_instance, config):
        
        # player_all_module_info = 的数据是在对应sync_config中的update_data()更新的
        
        self.client.LogDbg("player_all_module_info is {}".format(self.player_all_module_info))
        if config['routeType'] == 'new':
            update_type_instance.new_data()
            self.client.LogDbg("player_all_module_info is new {}".format(self.player_all_module_info))
        elif config['routeType'] == 'update':
            update_type_instance.make_data()
            update_type_instance.update_data()
            self.client.LogDbg("player_all_module_info is update {}".format(self.player_all_module_info))
        elif config['routeType'] == 'del':
            update_type_instance.del_data()
            self.client.LogDbg("player_all_module_info is del {}".format(self.player_all_module_info))
        elif config['routeType'] == 'add':
            update_type_instance.add_data()
            self.client.LogDbg("player_all_module_info is add {}".format(self.player_all_module_info))
        else:
            self.client.LogDbg("没有找到合适的 routeType")

    def handle_exception(self, exception, source, config, update_type_instance):
        self.client.LogDbg(f"===================================> route err {exception}:")
        self.client.LogDbg(f"source is {source}")
        self.client.LogDbg(f"config is {config}")
        self.client.LogDbg(f"logS is {json.dumps(update_type_instance.source)}")
        self.client.LogDbg(f"logT is {json.dumps(update_type_instance.target)}")
        raise 'push err' from exception

    def extract_keys_recursive(self, dictionary, keys_to_extract, target_key=None):
        """
        根据传入的字典数据及key对数据进行处理
        @param dictionary:
        @param keys_to_extract:
        @return:
        """
        # self.client.LogDbg("dictionary is {}".format(dictionary))
        # self.client.LogDbg("keys_to_extract is {}".format(keys_to_extract))
        result = {}
        for key, value in dictionary.items():
            if isinstance(value, dict):
                for second_key, second_value in value.items():
                    if second_key in keys_to_extract:
                        if second_value:
                            temp_dict = {key: second_value}
                            if target_key == "task":
                                self.update_task_module_info(dictionary, second_key)
                            # temp_dict[key] = second_value
                            result[second_key] = temp_dict
                            result["update"] = True
                    # else:
                    #     self.client.LogDbg("second_key is {}".format(second_key))
        #     else:
        #         self.client.LogDbg("value is {}".format(value))
        #         self.client.LogDbg("key is {}".format(key))
        # self.client.LogDbg("result is {}".format(result))
        return result

    def create_custom_dict(self, task_info, task_type):
        new_dict = {}
        new_dict["task"] = {task_type: {"task": {}}}
        new_dict["task"][task_type] = task_info
        self.client.LogDbg("new_task_info is {}".format(new_dict))
        return new_dict

    def get_highest_digit(self, number):
        while number >= 10:
            number //= 10
        return number

    def update_task_module_info(self, dictionary, second_key):
        def update_task_info(task_id, second_key):
            # self.client.LogDbg("task_id is {}, second_key is {}".format(task_id, second_key))
            # task_type = get_task_info(task_id).type
            # task_type = self.client.task_task.get_task_info(task_id).type
            task_info = self.client.task_task.get_task_info(task_id)
            if task_info is not None:
                task_type = task_info.type
                if second_key == "changes":
                    # self.client.LogDbg(
                    # "*** Before changes player_all_module_info is {}".format(self.player_all_module_info))
                    # 使用 dict.get() 方法避免 KeyError
                    module_info = self.player_all_module_info.get("task")
                    # self.client.LogDbg("*** Before changes module_info is {}".format(module_info))
                    if module_info:
                        task_type_data = module_info.get(task_type)
                        # self.client.LogDbg(
                        #     "task_type_data is {}, task_type is {}".format(task_type_data, task_type))
                        if task_type_data and "tasks" in task_type_data:
                            task_data = task_type_data["tasks"]
                            task_data[task_id] = dictionary.get("task", {}).get(second_key, {}).get(
                                task_id, None)
                        # else:
                        #     self.client.LogDbg(
                        #         "'task' key not found in player_all_module_info['task'][{}]".format(
                        #             task_type))
                    else:
                        self.client.LogDbg("'task' key not found in player_all_module_info")
                    # self.client.LogDbg("*** After changes player_all_module_info is {}".format(
                    #     self.player_all_module_info))
                    module_info = self.player_all_module_info.get("task")
                    # self.client.LogDbg("*** After changes module_info is {}".format(module_info))

                elif second_key == "removes":
                    # self.client.LogDbg("*** Before removes player_all_module_info is {}".format(
                    #     self.player_all_module_info))
                    # 使用 dict.get() 方法避免 KeyError
                    task_data = self.player_all_module_info.get("task")
                    # self.client.LogDbg("task_data is {}".format(task_data))
                    if task_data:
                        task_type_data = task_data.get(task_type)
                        # self.client.LogDbg("task_type_data is {}, task_type is {}".format(task_type_data, task_type))
                        if task_type_data and "tasks" in task_type_data:
                            task_info = task_type_data["tasks"]
                            if task_id in task_info:
                                del task_info[task_id]
                            # else:
                            #     self.client.LogDbg(
                            #         "Task ID {} not found in player_all_module_info".format(task_id))
                        else:
                            self.client.LogDbg(
                                "'task' key not found in player_all_module_info['task'][{}]".format(
                                    task_type))
                    else:
                        self.client.LogDbg("'task' key not found in player_all_module_info")
                    # self.client.LogDbg("*** After removes player_all_module_info is {}".format(
                    #     self.player_all_module_info))
                elif second_key == "news":
                    # self.client.LogDbg("*** Before news player_all_module_info is {}".format(
                    #     self.player_all_module_info))
                    # 使用 dict.get() 方法避免 KeyError
                    module_info = self.player_all_module_info.get("task")
                    # self.client.LogDbg("module_info is {}".format(module_info))
                    if module_info:
                        task_type_data = module_info.get(task_type)
                        # self.client.LogDbg(
                        #     "org task_type_data is {}, task_type is {}".format(task_type_data, task_type))
                        if task_type_data and "tasks" in task_type_data:
                            task_data = task_type_data["tasks"]
                            if task_id not in task_data:
                                task_data[task_id] = dictionary.get("task", {}).get(second_key, {}).get(
                                    task_id, None)
                            else:
                                self.client.LogDbg(
                                    "Task ID {} not found in player_all_module_info['task'][{}]".format(
                                        task_id, task_type))
                        else:
                            self.client.LogDbg(
                                "'task' key not found in player_all_module_info['task'][{}]".format(
                                    task_type))
                    else:
                        self.client.LogDbg("'task' key not found in player_all_module_info")
                # self.client.LogDbg("*** After news player_all_module_info is {}".format(
                #     self.player_all_module_info))
                module_info = self.player_all_module_info.get("task")
                # self.client.LogDbg("*** After news task module_info is {}".format(module_info))
                # self.client.LogDbg("task_id is {}, task_type is {}".format(task_id, task_type))

        task_id_info = dictionary.get("task").get(second_key)
        # self.client.LogDbg("task_id_info is {}".format(task_id_info))
        if isinstance(task_id_info, list):
            # task_id = task_id_info[0]
            for task_id in task_id_info:
                update_task_info(task_id, second_key)
        else:
            #  isinstance(task_id_info, dict):
            task_num = len(task_id_info)
            if task_num == 1:
                task_id = next(iter(task_id_info.keys()))
                # self.client.LogDbg("If *** task_id_info is {}".format(task_id_info))
                update_task_info(task_id, second_key)
            else:
                # self.client.LogDbg("***** More task info to update")
                for task_key, task_value in task_id_info.items():
                    # self.client.LogDbg("Else *** task_key is {}, task_value is {}".format(task_key, task_value))
                    # task_id = next(iter(task_dict.keys()))
                    task_id = task_key
                    # task_id = next(iter(task_id_info.keys()))
                    update_task_info(task_id, second_key)
                # self.client.LogDbg("After update task module is {}".format(self.player_all_module_info.get("task")))
                # self.client.LogDbg("task_id is {}".format(task_id))

    def remove_task_module(self, task_id):
        """
        移除task
        @param task_type: 类型
        @param task_id: 任务ID
        """
        # self.client.LogDbg("*** Before removes player_all_module_info is {}".format(
        #     self.player_all_module_info))
        # 使用 dict.get() 方法避免 KeyError
        task_info = self.client.task_task.get_task_info(task_id)
        if task_info:
            task_type = task_info.type
            # task_type = self.client.task_task.get_task_info(task_id).type
            task_data = self.player_all_module_info.get("task")
            # self.client.LogDbg("task_data is {}".format(task_data))
            if task_data:
                task_type_data = task_data.get(task_type)
                self.client.LogDbg("task_type_data is {}, task_type is {}".format(task_type_data, task_type))
                if task_type_data and "tasks" in task_type_data:
                    task_info = task_type_data["tasks"]
                    if task_id in task_info:
                        del task_info[task_id]
                    else:
                        self.client.LogDbg(
                            "Task ID {} not found in player_all_module_info".format(task_id))
                else:
                    self.client.LogDbg(
                        "'task' key not found in player_all_module_info['task'][{}]".format(
                            task_type))
            else:
                self.client.LogDbg("'task' key not found in player_all_module_info")
            # self.client.LogDbg("*** After removes player_all_module_info is {}".format(
            #     self.player_all_module_info))

    def add_check_troop(self, troop_id, troop_info):
        """
        增加校验的部队信息
        @param troop_id:
        @param troop_info:
        """
        self.client.LogAuto("Before add_check_troop is {}".format(self.check_troop_dict))
        if troop_id in self.check_troop_dict:
            self.client.LogAuto("Check failed troop_id is {}".format(troop_id))
        else:
            self.check_troop_dict[troop_id] = troop_info
            self.client.LogAuto("After add_check_troop is {}".format(self.check_troop_dict))

    def update_check_troop(self, troop_id, troop_info):
        self.client.LogDbg("Before update_check_troop is {}".format(self.check_troop_dict))
        self.client.LogDbg("troop_id is {}, troop_info is {}".format(troop_id, troop_info))
        if troop_id not in self.check_troop_dict:
            self.client.LogDbg("Check failed troop_id is {}".format(troop_id))
        else:
            before_troop_info = self.check_troop_dict.get(troop_id)
            self.client.LogDbg("Run here")
            self.client.LogDbg("before_troop_info is {}".format(before_troop_info))
            troop_time = int(before_troop_info.get("sceneObj").get("troop").get("path")[-1].get("time"))
            now_time = time.time()
            if troop_time < now_time:
                self.client.LogDbg("Check failed troop_id is {}".format(troop_id))
            else:
                self.client.LogAuto("troop_time is {}, now_time is {}".format(troop_time, now_time))
                self.check_troop_dict[troop_id] = troop_info
                self.client.LogDbg("After update_check_troop is {}".format(self.check_troop_dict))
                len_troop = len(self.check_troop_dict)
                # if len_troop > 5:
                #     self.client.LogAuto("Troop num check failed, troop num is {}".format(len_troop))

    def remove_check_troop(self, troop_id):
        self.client.LogAuto("Before remove_check_troop is {}".format(self.check_troop_dict))
        if troop_id not in self.check_troop_dict:
            self.client.LogAuto("Check failed troop_id is {}".format(troop_id))
        else:
            del self.check_troop_dict[troop_id]
            self.client.LogAuto("After remove check_troop_dict is {}".format(self.check_troop_dict))

    def remove_mass_troop(self, troop_id):
        if troop_id in self.troop_can_mass:
            self.troop_can_mass.remove(troop_id)

    # ============================= 同步数据获取信息 ==========================================
    def get_module_login_info(self):
        # 获取玩家城堡信息
        self.get_base_info()
        # 获取英雄信息
        self.get_hero_info()
        self.client.lord_task.get_default_troop_list()
        client_info = "'uid':{}, 'user':{}, 'nickName':{} ".format(self.client.uid, self.client.user_lt_id,
                                                                   self.client.nick_name)
        # 写账号信息
        self.client.LogRobot(client_info)
        # 获取建筑信息
        self.get_building_list()

    def set_login_global_sync(self):
        if self.client.re_login:
            self.set_global_spro = False
        if not self.set_global_spro:
            if "syncAoiUpdateData" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncAoiUpdateData")
            self.set_global_spro = True

    def del_login_global_sync(self):
        if "syncAoiUpdateData" in self.client.global_sync_pro_list:
            self.client.global_sync_pro_list.remove("syncAoiUpdateData")

    def get_base_info(self):
        """
        登录获取玩家相关信息
        """
        # self.client.scene_task.enterScene()
        if self.lord:
            self.client.kid = self.lord.get("serverId")
            self.client.nick_name = self.lord.get("nickName")

        if self.world:
            self.client.castle_x = self.world.get("castleX")
            self.client.castle_y = self.world.get("castleY")
            print("设置aoi时获取玩家主堡坐标 self.client.castle_x =  ", self.client.castle_x)
            print("设置aoi时获取玩家主堡坐标 self.client.castle_y = ", self.client.castle_y)

        if self.allianceBasis:
            self.client.aid = self.allianceBasis.get("base").get("aid")
            self.client.LogDbg("aid is {}".format(self.client.aid))
            alliance_members = self.player_all_module_info.get("allianceBasis").get("members")
            self.alliance_member_list = list(alliance_members.keys())
            self.client.LogDbg("self.alliance_member_list is {}, type is {}".format(self.alliance_member_list,
                                                                                    type(self.alliance_member_list)))
        self.client.LogDbg("kid is {}".format(self.client.kid))
        self.get_troop_base_info()

    def get_troop_base_info(self):
        if self.attribute:
            troop_capacity_battle = self.attribute.get(10434)
            if troop_capacity_battle:
                self.troop_capacity_battle = troop_capacity_battle.get("value")
            self.client.LogDbg("capacity_battle is {}".format(self.troop_capacity))
            troop_capacity_res = self.attribute.get(20434)
            if troop_capacity_res:
                self.troop_capacity_res = troop_capacity_res.get("value")
            self.client.LogDbg("troop_capacity_res is {}".format(self.troop_capacity_res))
            army_train_max_battle = self.attribute.get(10411)
            if army_train_max_battle:
                self.army_train_max_battle = army_train_max_battle.get("value")

            troop_max_num_info = self.attribute.get(436)
            if troop_max_num_info:
                self.troop_max_num = troop_max_num_info.get("value")
            # train_army_max = self.attribute.get(10411)
            self.army_train_max_res = 1
        # self.troop_capacity = 5000

    def get_hero_info(self):
        self.client.LogDbg("Run in get_hero_info")
        if self.hero:
            # self.hero_list = list(self.hero.keys())

            self.hero_org_list = list(self.hero.keys())
            self.client.LogDbg("hero_org_list is {}".format(self.hero_org_list))
        if self.hero_org_list:
            self.client.LogDbg("Before hero_used_list is {}".format(self.hero_used_list))
            self.client.LogDbg("Before hero_list is {}".format(self.hero_list))
            for hero in self.hero_org_list:
                if hero not in self.hero_used_list and hero not in self.hero_list:
                    self.hero_list.append(hero)
            self.client.LogDbg("After hero_used_list is {}".format(self.hero_used_list))
            self.client.LogDbg("After hero_list is {}".format(self.hero_list))

    def get_base_troop_info(self):
        """
        登录获取初始部队信息
        """
        troop_list = []
        self.client.scene_task.setAoiPos(self.client.castle_x, self.client.castle_y)
        # self.client.scene_task.enterScene()
        new_scene_objs = self.player_all_module_info.get("newSceneObjs")
        self.client.LogDbg("new_scene_objs is {}".format(new_scene_objs))
        if new_scene_objs:
            for troop_info in new_scene_objs:
                if troop_info.get("ownerId") == self.client.uid and troop_info.get("type") == 102:
                    troop_id = troop_info.get("id")
                    troop_list.append(troop_id)
        self.troop_can_speed_up = troop_list
        self.client.LogDbg("troop_list is {}".format(troop_list))
        return troop_list

    def get_alliance_aid(self):
        if self.player_all_module_info.get("allianceBasis"):
            aid = self.player_all_module_info.get("allianceBasis").get("base").get("aid")

    def remove_troop(self, troop_id):
        """
        移除不可加速队列
        @param troop_id:
        """
        if troop_id in self.troop_can_speed_up:
            self.troop_can_speed_up.remove(troop_id)
        # self.remove_from_all_self_troop(troop_id)

    def init_all_self_troop(self, aoi_update_data):
        self.client.LogDbg("Run in init_all_self_troop")
        new_scene_objs = aoi_update_data.get("newSceneObjs")
        # self.client.LogDbg("new_scene_objs is {}".format(new_scene_objs))
        # troop_list = []
        if new_scene_objs:
            for troop_info in new_scene_objs:
                if troop_info.get("ownerId") == self.client.uid and troop_info.get("type") == 102:
                    troop_id = troop_info.get("id")
                    troop_target = troop_info.get("troop").get("targetId")
                    self.client.LogDbg("troop_target is {}".format(troop_target))
                    if troop_id not in self.troop_can_speed_up:
                        self.troop_can_speed_up.append(troop_id)
                    self.all_self_troop[troop_id] = troop_info
                    self.all_self_troop_target[troop_id] = troop_target
                    if troop_info.get("troop").get("rallyWaitTime"):
                        self.all_mass_troop[troop_id] = troop_info
                    if troop_target and troop_target > 30000000000000000:
                        self.all_res_troop[troop_id] = troop_target

        # self.troop_can_speed_up = troop_list
        self.get_hero_in_troop()
        self.update_mass_troop_info()
        self.client.LogDbg("troop_can_speed_up is {}".format(self.troop_can_speed_up))
        self.client.LogDbg(
            "troop count is {}, all_self_troop is {}".format(len(self.all_self_troop), self.all_self_troop))
        self.client.LogDbg(
            "mass_troop count is {}, all_mass_troop is {}, ".format(len(self.all_mass_troop), self.all_mass_troop))
        self.client.global_sync_pro_list.remove("syncAoiUpdateData")
        self.client.LogDbg("all_res_troop is {}".format(self.all_res_troop))

    def update_all_self_troop(self, push_info):
        """
        更新玩家部队信息
        @param push_info:
        """
        scene_obj = push_info.get('sceneObj')
        troop_id = scene_obj.get('id')
        self.all_self_troop[troop_id] = scene_obj
        troop_target = scene_obj.get("troop").get("targetId")
        self.client.LogDbg("troop_target is {}".format(troop_target))
        if troop_target and troop_target > 30000000000000000:
            self.all_res_troop[troop_id] = troop_target
        self.all_self_troop_target[troop_id] = troop_target
        self.client.LogDbg("all_self_troop is {}".format(self.all_self_troop))
        self.client.LogDbg("all_self_troop_target is {}".format(self.all_self_troop_target))
        self.client.LogDbg("Troop count is {}".format(len(self.all_self_troop)))
        self.client.LogDbg("all_res_troop is {}".format(self.all_res_troop))
        self.client.LogDbg("scene_obj ******** is {}".format(scene_obj))
        self.update_used_hero(scene_obj)

    def update_radar_troop(self, push_info):
        """
        更新玩家雷达部队信息
        @param push_info:
        """
        scene_obj = push_info.get('sceneObj')
        troop_id = scene_obj.get('id')
        self.radar_troop[troop_id] = scene_obj
        self.client.LogDbg("radar_troop is {}".format(self.radar_troop))

    def remove_from_all_self_troop(self, troop_id):
        """
        删除
        @param troop_id:
        """
        scene_obj = self.all_self_troop.get(troop_id)
        if troop_id in self.all_self_troop:
            self.update_left_hero(troop_id)
            del self.all_self_troop[troop_id]
        if troop_id in self.all_mass_troop:
            del self.all_mass_troop[troop_id]
        if troop_id in self.radar_troop:
            del self.radar_troop[troop_id]
        if troop_id in self.all_self_troop_target:
            del self.all_self_troop_target[troop_id]
        if troop_id in self.all_res_troop:
            del self.all_res_troop[troop_id]
        self.client.LogDbg(
            "{} remove_from_all_self_troop all_self_troop is {}".format(len(self.all_self_troop), self.all_self_troop))
        self.client.LogDbg(
            "{} remove_from_all_self_troop all_mass_troop is {}".format(len(self.all_mass_troop), self.all_mass_troop))
        self.client.LogDbg("***** all_self_troop_target is {}".format(self.all_self_troop_target))
        self.client.LogDbg("***** radar_troop is {}".format(self.radar_troop))
        self.client.LogDbg("***** all_res_troop is {}".format(self.all_res_troop))
        self.update_mass_troop_info()
        self.get_hero_in_troop()

    def update_used_hero(self, scene_obj):
        """
        更新已使用英雄信息
        @param scene_obj:
        """
        troop_info = scene_obj.get("troop")
        hero_info_list = troop_info.get("heros")
        self.client.LogDbg("Before update hero_list is {}".format(self.hero_list))
        self.client.LogDbg("Before update hero_used_list is {}".format(self.hero_used_list))
        if hero_info_list:
            for hero_info in hero_info_list:
                hero = hero_info.get("heroId")
                if hero in self.hero_list:
                    self.hero_list.remove(hero)
                if hero not in self.hero_used_list:
                    self.hero_used_list.append(hero)
        self.client.LogDbg("After update hero_list is {}".format(self.hero_list))
        self.client.LogDbg("After update hero_used_list is {}".format(self.hero_used_list))

    def update_left_hero(self, troop_id):
        """
        更新剩余英雄【将移除队列中的英雄加入】
        @param troop_id:
        """
        self.client.LogDbg("troop_id is {}, all_self_troop is {}".format(troop_id, self.all_self_troop))
        troop_info = self.all_self_troop.get(troop_id)
        self.client.LogDbg("troop_info is {}".format(troop_info))
        if troop_info:
            hero_info_list = troop_info.get("troop").get("heros")
            self.client.LogDbg("hero_info_list ****** is {}".format(hero_info_list))
            if hero_info_list:
                for hero_info in hero_info_list:
                    hero = hero_info.get("heroId")
                    if hero in self.hero_used_list:
                        self.hero_used_list.remove(hero)

                    # if hero not in self.hero_list:
                    #     self.hero_list.append(hero)
                self.client.LogDbg("After update_left_hero hero_used_list is {}".format(self.hero_used_list))
                self.get_hero_info()
            self.client.LogDbg("After update_left_hero hero_list is {}".format(self.hero_list))
        else:
            self.client.LogDbg("******")

    def add_mass_troop(self, scene_obj):
        self.client.LogDbg("scene_obj is {}".format(scene_obj))
        troop_id = scene_obj.get('id')
        self.all_mass_troop[troop_id] = scene_obj
        self.client.LogDbg("all_mass_troop is {}".format(self.all_mass_troop))
        self.client.LogDbg("Mass Troop count is {}".format(len(self.all_mass_troop)))
        self.update_mass_troop_info()

    def update_mass_troop_info(self):
        """
        通过集结队列数据，判断自己集结数量及加入集结队伍的数量
        """
        self.my_mass_troop_count = 0
        self.join_mass_troop_count = 0
        for mass_id, mass_info in self.all_mass_troop.items():
            target_aid = mass_info.get("troop").get("targetAid")
            if target_aid != self.client.aid:
                self.my_mass_troop_count += 1
            elif target_aid == self.client.aid:
                self.join_mass_troop_count += 1
        self.client.LogDbg("my_mass_troop_count is {}, join_mass_troop_count is {}".format(self.my_mass_troop_count,
                                                                                           self.join_mass_troop_count))

    def get_all_troop_num(self):
        self.troop_num = len(self.all_self_troop)
        return self.troop_num

    def get_hero_in_troop(self):
        """
        获取行军中的英雄
        """
        self.client.LogDbg("before get_hero_in_troop hero_list is {}".format(self.hero_list))
        self.client.LogDbg("before get_hero_in_troop hero_used_list is {}".format(self.hero_used_list))
        self.client.LogDbg("all_self_troop is {}".format(self.all_self_troop))
        self.total_troop_army = {}
        for troop_key, troop_value in self.all_self_troop.items():
            troop_info = troop_value.get("troop")
            hero_info_list = troop_info.get("heros")
            army_num = troop_info.get("totalArmyNum")
            self.client.LogDbg("army_num is {}".format(army_num))
            if hero_info_list:
                for hero_info in hero_info_list:
                    hero = hero_info.get("heroId")
                    if hero not in self.hero_used_list:
                        self.hero_used_list.append(hero)
            # 部队信息不保留士兵信息了
            # for army_id, army_data in army_info.items():
            #     if army_id in self.total_troop_army:
            #         self.total_troop_army[army_id]["num"] += army_data["num"]
            #     else:
            #         self.total_troop_army[army_id] = {'id': army_id, 'num': army_data['num']}

        if self.hero_used_list:
            for hero in self.hero_used_list:
                if hero in self.hero_list:
                    self.hero_list.remove(hero)
        # self.client.LogDbg("hero_in_troop_list is {}".format(self.hero_in_troop_list))
        self.client.LogDbg("After get_hero_in_troop hero_list is {}".format(self.hero_list))
        self.client.LogDbg("After get_hero_in_troop hero_used_list is {}".format(self.hero_used_list))
        self.client.LogDbg("After get_hero_in_troop total_troop_army is {}".format(self.total_troop_army))

    def init_city_info(self, req_new=False):
        if req_new:
            self.city = self.player_all_module_info.get("city")
        elif not self.city:
            self.city = self.player_all_module_info.get("city")
        return self.city

    def get_building_list(self, req_new=False):
        """
        获取建筑列表
        :return:building_list
        """
        self.init_city_info(req_new=req_new)
        # self.client.LogDbg("self.city is {}".format(self.city))
        self.built_res_counts = {}
        if self.city:
            for city_data in self.city.values():
                build_id = city_data.get("buildCfgId")
                b_id = city_data.get("id")
                if build_id not in self.building_list:
                    self.building_list.append(build_id)
                if build_id in res_build_list and build_id not in self.res_build_id_list:
                    self.res_build_list.append(b_id)
                    self.built_res_counts[build_id] = self.built_res_counts.get(build_id, 0) + 1
                elif build_id in army_build_list and build_id not in self.army_build_id_list:
                    self.army_build_id_list.append(b_id)
                elif build_id in build_skin_list and build_id not in self.skin_build_id_list:
                    self.skin_build_id_list.append(b_id)
                elif build_id in [119]:
                    self.built_res_counts[build_id] = self.built_res_counts.get(build_id, 0) + 1

        self.client.LogDbg("self.building_list is {}".format(self.building_list))
        self.client.LogDbg("self.res_build_list is {}".format(self.res_build_list))
        self.client.LogDbg("self.army_build_id_list is {}".format(self.army_build_id_list))
        self.client.LogDbg("self.skin_build_id_list is {}".format(self.skin_build_id_list))
        return self.building_list

    def get_build_lv_0_list(self, req_new=False):
        """
        获取建筑0级列表
        :return:building_list
        """
        self.init_city_info(req_new=req_new)
        # self.client.LogDbg("self.city is {}".format(self.city))
        if self.city:
            for city_data in self.city.values():
                build_id = city_data.get("buildCfgId")
                b_id = city_data.get("id")
                build_lv = city_data.get("lv")
                if build_lv == 0:
                    if build_id not in self.build_lv_0_list:
                        self.build_lv_0_list.append(build_id)

        self.client.LogDbg("self.building_list is {}".format(self.build_lv_0_list))
        return self.build_lv_0_list

    def get_building_info(self, target_build_id, req_new=True, sub_index=1):
        """
        获取建筑等级
        :return:get_building_info
        """
        # self.client.LogDbg("self.city is {}".format(self.city))
        # if target_build_id in [114, 115, 116]:
        if target_build_id == 158:
            target_build_id = 118

        build_index = int(str(target_build_id) + str(sub_index))
        # self.client.LogDbg("self.city is {}".format(self.city))
        target_build_lv = -1
        if req_new:
            if self.city:
                if self.city.get(build_index):
                    target_build_lv = self.city.get(build_index).get("lv")

                # for city_data in self.city.values():
                #     build_id = city_data.get("buildCfgId")
                #     build_lv = city_data.get("lv")
                #     if target_build_id == build_id:
                #         target_build_lv = build_lv
                #         break
        # if not target_build_lv:
        #     target_build_lv = -1
        self.client.LogDbg("target_build_id is {} build_lv is {}".format(target_build_id, target_build_lv))
        return target_build_lv

    def get_building_idx_dic(self, req_new=False):
        """
        获取建筑下标列表
        :return:building_idx_list
        """
        # self.building_list = []
        self.client.LogDbg("self.city is {}".format(self.city))
        if req_new:
            for city_data in self.city.values():
                build_idx = city_data.get("id")
                build_id = city_data.get("buildCfgId")
                self.building_idx_dic[build_id] = build_idx
        else:
            if not self.building_idx_dic:
                for city_data in self.city.values():
                    build_idx = city_data.get("id")
                    build_id = city_data.get("buildCfgId")
                    self.building_idx_dic[build_id] = build_idx

        self.client.LogDbg("self.building_idx_dic is {}".format(self.building_idx_dic))
        return self.building_idx_dic

    def get_building_idx(self, build_id, req_new=False):
        """
        获取建筑字典
        build_idx为3 是工人小屋，不能升级
        :return:building_idx_list
        """
        # self.building_list = []
        self.get_building_idx_dic(req_new=req_new)
        build_idx = 0
        if self.building_idx_dic:
            build_idx = self.building_idx_dic.get(build_id, 0)
        return build_idx

    def get_building_idx_list(self, req_new=False):
        """
        获取建筑下标列表
        build_idx为3 是工人小屋，不能升级
        :return:building_idx_list
        """
        # self.building_list = []
        self.client.LogDbg("self.city is {}".format(self.city))
        if not self.building_idx_list:
            for city_data in self.city.values():
                build_idx = city_data.get("id")
                build_cfg_id = city_data.get("buildCfgId")
                if build_idx not in self.building_idx_list and build_cfg_id not in city_cannot_upgrade:
                    self.building_idx_list.append(build_idx)
        else:
            if req_new:
                for city_data in self.city.values():
                    build_idx = city_data.get("id")
                    build_cfg_id = city_data.get("buildCfgId")
                    if build_idx not in self.building_idx_list and build_cfg_id not in city_cannot_upgrade:
                        self.building_idx_list.append(build_idx)
        self.client.LogDbg("self.building_idx_list is {}".format(self.building_idx_list))
        return self.building_idx_list

    def get_remove_build(self):
        """
        获取城内可以移除的建筑
        @return:
        """
        remove_build_list = []
        remove_type = [301, 302, 303, 304, 305, 306]
        if self.city:
            for build_info in self.city.values():
                # self.client.LogDbg("build_info is {}".format(build_info))
                if build_info.get("buildCfgId") in remove_type:
                    build_id = build_info.get('id')
                    remove_build_list.append(build_id)
            self.client.LogDbg("remove_build_list is {}".format(remove_build_list))
        return remove_build_list

    def get_res_build_info(self):
        """
        :return:city
        """
        if not self.res_build_id_list:
            self.get_building_list()
            for build_id in self.building_list:
                if build_id in res_build_list and build_id not in self.res_build_id_list:
                    self.res_build_id_list.append(build_id)
            self.client.LogDbg("res_build_id_list is {}".format(self.res_build_id_list))
        return self.res_build_id_list

    def get_alliance_login_data(self):
        """
        获取联盟登录信息
        """
        alliance_info = self.player_all_module_info.get("allianceBasis")
        self.client.LogDbg("alliance_info is {}".format(alliance_info))
        if alliance_info:
            self.alliance_info = alliance_info

        return self.alliance_info

    def get_all_item_info(self):
        """
        将Item转换为以itemCfgId为key的新字典
        @param req_new:
        """
        self.item = self.player_all_module_info.get("item")
        if self.item:
            self.item_info_dic = {item_info['itemCfgId']: item_info for item_info in self.item.values()}
        # self.client.LogDbg("item_info_dic is {}".format(self.item_info_dic))

    def get_target_item_info(self, item_id):
        """
        获取目标的item信息
        @param item_id:
        @return:
        """
        self.get_all_item_info()
        item_info = self.item_info_dic.get(item_id, {})
        return item_info

    def get_target_item_num(self, item_id):
        """
        获取目标的item信息
        @param item_id:
        @return:
        """
        item_num = 0
        self.get_all_item_info()
        item_info = self.item_info_dic.get(item_id, {})
        self.client.LogDbg("item_info is {}".format(item_info))
        if item_info:
            item_num = item_info.get("num", 0)
        return item_num

    def get_all_radar_events(self, req_new=False):
        """
        获取雷达
        """
        if req_new:
            self.radarEvents = self.player_all_module_info.get("radarEvents")
        self.client.LogDbg("radarEvents is {}".format(self.radarEvents))

    def get_radar_events(self, req_new=False, target_event_type=1):
        """
        根据类型获取相应的事件
        @param req_new: 是否获取最新的
        @param target_event_type: 事件类型
        """
        radar_event_list = []
        radar_commit_list = []
        radar_event_dic = {}
        radar_special_event = []
        to_do_event = False
        if req_new:
            self.radarEvents = self.player_all_module_info.get("radarEvents")
        self.client.LogDbg("radarEvents is {}".format(self.radarEvents))
        if self.radarEvents:
            radar_event_dic = {i: [] for i in range(1, 6)}  # 初始化 event_type 对应的空列表
            for radar_event in self.radarEvents.values():
                event_id = radar_event.get("eventId")
                event_type = int(str(radar_event.get("eventId"))[0])
                event_status = radar_event.get("status")
                if event_type == target_event_type and event_status == 1:
                    if 100 <= event_id <= 150:
                        radar_special_event.append(radar_event)
                    else:
                        radar_event_list.append(radar_event)
                # elif event_type == target_event_type and event_status == 2:
                if event_status == 2:
                    radar_commit_list.append(radar_event)
                # 将事件按照 event_type 存储到对应的列表中
                if event_type in radar_event_dic and event_status == 1:
                    radar_event_dic[event_type].append(radar_event)
                    to_do_event = True
        self.client.LogDbg("radar_event_list is {}".format(radar_event_list))
        self.client.LogDbg("radar_commit_list is {}".format(radar_commit_list))
        self.client.LogDbg("radar_event_dic is {}".format(radar_event_dic))
        if not to_do_event:
            radar_event_dic = {}
        return radar_event_list, radar_commit_list, radar_event_dic, radar_special_event

    def get_radar_commit_events(self, req_new=True):
        """
        获取可以提交的任务
        @param req_new:
        """
        commit_radar_event_list = []
        if req_new:
            self.radarEvents = self.player_all_module_info.get("radarEvents")
        for radar_event in self.radarEvents.values():
            event_status = radar_event.get("status")
            if event_status == 2:
                commit_radar_event_list.append(radar_event)
        self.client.LogDbg("commit_radar_event_list is {}".format(commit_radar_event_list))

    def get_tech_info(self, req_new=True):
        """
        获取技能信息
        @param req_new:
        """
        if req_new:
            self.technology = self.player_all_module_info.get("technology")

    def get_tech_lv(self, tech_id):
        """
        获取技能信息
        @param tech_id:科技ID
        """
        self.technology = self.player_all_module_info.get("technology")
        # self.client.LogDbg("tech_id is {}, technology is {}".format(tech_id, self.technology))
        tech_info = self.technology.get(tech_id)
        if not tech_info:
            tech_lv = 0
        else:
            tech_lv = tech_info.get("lv", 0)
        self.client.LogDbg("tech_id is {}, tech_lv is {}".format(tech_id, tech_lv))
        return tech_lv

    # =============队列相关====

    def get_max_kill_monster(self):
        """
        获取当前打的最高级怪
        @return: 返回可以打的最高级怪物等级 目前最高30级
        """
        max_monster_dic = self.player_all_module_info.get("lordKillNormalMonsterStat")
        self.client.LogDbg("max_monster_dic is {}".format(max_monster_dic))
        if max_monster_dic:
            max_lv = max(max_monster_dic.keys()) + 1
            if max_lv == 31:
                max_lv = 30
        else:
            max_lv = 1
        return max_lv

    # ==========================region 内部方法
    def _RandomNewName(self):
        return "lord" + str(random.randint(10000000, 99999999))

    # region _RandomSpechars
    def _RandomSpechars(self):
        Seed = "1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ !@#$%^&*()_+=-?/|\',.~`"
        sa = []
        lenth = random.randint(2, 22)  # 使用 random.randint() 生成随机整数
        for _ in range(lenth):
            sa.append(random.choice(Seed))
        Spechars = ''.join(sa)
        return Spechars

    __Dummy = None


def recursive_update(default, custom):
    '''Return a dict merged from default and custom

    >>> recursive_update('a', 'b')
    Traceback (most recent call last):
        ...
    TypeError: Params of recursive_update should be dicts

    >>> recursive_update({'a': [1]}, {'a': [2], 'c': {'d': {'c': 3}}})
    {'a': [2], 'c': {'d': {'c': 3}}}

    >>> recursive_update({'a': {'c': 1, 'd': {}}, 'b': 4}, {'b': 5})
    {'a': {'c': 1, 'd': {}}, 'b': 5}

    >>> recursive_update({'a': {'c': 1, 'd': {}}, 'b': 4}, {'a': 2})
    {'a': 2, 'b': 4}
    '''
    if not isinstance(default, dict) or not isinstance(custom, dict):
        raise TypeError('Params of recursive_update should be dicts')

    for key in custom:
        if isinstance(custom[key], dict) and isinstance(
                default.get(key), dict):
            default[key] = recursive_update(default[key], custom[key])
        else:
            default[key] = custom[key]

    return default


class PushFactory(object):
    def __init__(self, client, target, packet, source="data", updateType="dictUpdate"):
        # 变量继承
        self.client = client
        self.updateType = updateType
        self.packet = packet
        self.source = source
        self.target = target
        # 初始化检测
        if target not in self.client.data.keys():
            print(f'出现玩家数据中不存在的data:{target}')
            # raise Exception('出现玩家数据中不存在的data:{}'.format(target))

    def methods(self):
        return (list(filter(lambda m: not m.startswith("__") and not m.endswith("__") and callable(getattr(self, m)),
                            dir(self))))

    def controller(self):
        # print(self.methods())
        if self.updateType in self.methods():
            eval(f"self.{self.updateType}()")
            # self.dictUpdate()
        else:
            raise Exception('没有找到合适数据更新方式')

    def dictUpdate(self):
        _target = self.client.data[self.target]
        # print(self.packet['msg'])
        _source = self.packet['msg'][self.source]  # 推送包挖掘
        _target = recursive_update(_target, _source)

    def dictUpdateBuilding(self):
        _target = self.client.data[self.target]
        slot = self.packet['msg'][self.source]['slot']
        _source = {slot: self.packet['msg'][self.source]}
        _target = recursive_update(_target, _source)

    def dictUpdatepersonalTask(self):  # dictUpdate 区别pkt取到msg层
        _target = self.client.data[self.target]
        _source = self.packet['msg']
        _target = recursive_update(_target, _source)

    def dictUpdateTower(self):  # dictUpdate
        _target = self.client.data[self.target]
        _source = self.packet['msg']
        _target = recursive_update(_target, _source)

    def dictUpdateBuffAdd(self):
        _target = self.client.data[self.target]
        buffId = self.packet['msg'][self.source]['id']
        _source = {buffId: self.packet['msg'][self.source]}
        _target = recursive_update(_target, _source)

    def dictUpdatepersonalTaskGroup(self):
        _target = self.client.data[self.target]
        _source = {"taskGroups": {}}
        taskGroupId = self.packet['msg']['id']
        _source["taskGroups"][taskGroupId] = self.packet['msg']
        _target = recursive_update(_target, _source)

    def dictUpdateBuffDel(self):
        _target = self.client.data[self.target]
        buffId = self.packet['msg'][self.source]
        if buffId in _target.keys():
            del _target[buffId]

    def dictUpdateFeature(self):
        # print(self.packet)
        _target = self.client.data[self.target]
        _target = _target["unlock"]
        _source = self.packet['msg'][self.source]["unlock"]  # 推送包挖掘
        _target = recursive_update(_target, _source)

    def dictUpdateAvatar(self):
        _target = self.client.data[self.target]
        _source = self.packet['msg']
        to_s = {}
        for key, value in _source.items():
            if "list" in key:
                _key = key.replace("list", "")
                to_s[_key] = value
        _source = to_s
        _target = recursive_update(_target, _source)

    def dictUpdateHero(self):
        _target = self.client.data[self.target]
        _source = {"base": self.packet['msg'][self.source]}
        _target = recursive_update(_target, _source)

    def dictUpdateExchangeFreeBuy(self):
        _target = self.client.data[self.target]
        _source = self.packet['msg'][self.source]
        _target["exchangeFreeBuyCount"] = _source

    def dictUpdateMail(self):  # list append
        _mailType = self.packet['msg'][self.source]['mailType']
        _target = self.client.data[self.target][_mailType - 1]['mail']
        _source = self.packet['msg'][self.source]
        _target.append(_source)

    def dictUpdateQueue(self):
        queueId = self.packet['msg'][self.source]['id']
        _target = self.client.data[self.target]
        _source = {queueId: self.packet['msg'][self.source]}
        _target = recursive_update(_target, _source)

    def dictUpdateMap(self):
        _target = self.client.data[self.target]
        _source = {"map": self.packet['msg'][self.source]}
        _target = recursive_update(_target, _source)

    def dictUpdateSoldier(self):
        status = self.packet['msg']['status']
        soldiers = list(self.packet["msg"]["soldiers"].keys())
        _target = self.client.data[self.target]
        if status not in _target.keys():  # 整体更新不应该拆分成单个更新
            _source = {status: self.packet['msg']}
            _target = recursive_update(_target, _source)
        else:
            for soldier in soldiers:
                sourceAmount = self.packet['msg']['soldiers'][soldier]["amount"]
                if soldier in _target[status]["soldiers"].keys():
                    targetAmout = _target[status]["soldiers"][soldier]["amount"]
                    _target[status]["soldiers"][soldier]["amount"] = targetAmout + sourceAmount
                else:
                    _target[status]["soldiers"][soldier] = self.packet['msg']['soldiers'][soldier]

    def dictUpdateSoldierDel(self):
        status = self.packet['msg']['status']
        soldiers = list(self.packet["msg"]["soldiers"].keys())
        _target = self.client.data[self.target]
        for soldier in soldiers:
            sourceAmount = self.packet['msg']['soldiers'][soldier]["amount"]
            targetAmout = _target[status]["soldiers"][soldier]["amount"]
            diffAmout = targetAmout - sourceAmount
            if diffAmout == 0 and soldier in _target[status]["soldiers"].keys():
                del _target[status]["soldiers"][soldier]
            else:
                _target[status]["soldiers"][soldier]["amount"] = diffAmout

    def dictUpdateQuintessence(self):
        _target = self.client.data[self.target]
        _source = self.packet['msg']
        _target = recursive_update(_target, _source)

    def dictUpdateArmyGroup(self):
        _target = self.client.data[self.target]
        armyGroupList = self.packet['msg'][self.source]
        for key, value in armyGroupList.items():
            _target[key] = value
        # 军团可以直接从服务端拉数据 所以放弃这个监听
        # print(_target)
        # print(armyGroupList)
        # for key,value in armyGroupList.items():
        #     if key  > len(_target): #TODO 此处不够严谨，需要考虑是否跳过2 直接更新3的情况 后期优化
        #         _target.append(value)
        #     else:
        #         _target[key-1] = value

    def dictUpdateVehicle(self):
        _target = self.client.data[self.target]
        _source = {'vehicles': self.packet['msg'][self.source]}
        _target = recursive_update(_target, _source)

    def dictUpdateVehicleNewbie(self):
        _target = self.client.data[self.target]
        _source = self.packet['msg']
        _target = recursive_update(_target, _source)

    def dictUpdateAlliance(self):
        _target = self.client.data[self.target]
        _source = self.packet['msg']
        _target = recursive_update(_target, _source)

    def dictUpdateQueueData(self):
        _target = self.client.data[self.target]
        _source = self.packet['msg'][self.source]
        queueId = _source["queueId"]
        _source = {
            queueId: _source
        }
        _target = recursive_update(_target, _source)

    def dictUpdateQueueDataDel(self):
        _target = self.client.data[self.target]
        queueId = self.packet['msg']["queueId"]
        if queueId in _target.keys():
            del _target[queueId]

    def dictUpdateQueueDataUpdateOne(self):
        _target = self.client.data[self.target]
        lenT = len(_target)
        _source = self.packet['msg'][self.source]
        queueId = _source["queueId"]
        if queueId in _target.keys():
            # print(_target[queueId])
            # print(_source)
            _target[queueId] = recursive_update(_target[queueId], _source)
            # print("update,srclen{},updatelen{}".format(len(_target),lenT))

    def dictUpdateActivityTask(self):  # dictUpdate 区别pkt取到msg层
        _target = self.client.data[self.target]
        _source = self.packet['msg']
        _target = recursive_update(_target, _source)

    def dictDelMapObj(self):  # 删除地图对象
        _target = self.client.data[self.target]
        _source = self.packet['msg']
        _key = f"{_source['x']}_{_source['y']}"
        _kid = self.packet['msg'].get('kid', self.client.data['map']['map']['kid'])
        if self.client.data["searchKid"] == _kid:
            if _key in _target.keys():
                del _target[_key]
            # else:
            #     kid = _source.get('kid',0)
            #     if kid > 1000:
            #         print(json.dumps(_source))
            #         print("没有找到需要删除的地图对象")
            #     if kid == self.client.data['map']['map']['kid']:
            #         print(json.dumps(_source))
            #         print("没有找到需要删除的地图对象")
        else:
            self.client.log.debug(
                f"""收到与searchKid不一致的DelMap推送，{json.dumps(self.packet['msg'])},searchKid:{self.client.data["searchKid"]}"""
            )

    def dictAddMapObj(self):  # 增加地图对象 ###TODO 他国数据验证
        _target = self.client.data[self.target]
        _source = self.packet['msg']['objs']
        _kid = self.packet['msg'].get('kid', self.client.data['map']['map']['kid'])
        for _k, _v in _source.items():
            if self.client.data["searchKid"] == _kid:
                _key = f"{_v['x']}_{_v['y']}"
                _type = _v['type']
                # if _type == 7:
                if _key in _target.keys():
                    print("add时发现已存在的地图对象，强制更新")
                _target[_key] = _v
            else:
                self.client.log.debug(
                    f"""收到与searchKid不一致的AddMap推送，{json.dumps(self.packet['msg'])},searchKid:{self.client.data["searchKid"]}"""
                )

    def dictUpdateMapObj(self):  # 地图对象更新 ###TODO 他国数据验证
        _target = self.client.data[self.target]
        _source = self.packet['msg']['obj']
        _kid = self.packet['msg'].get('kid', self.client.data['map']['map']['kid'])
        _key = f"{_source['x']}_{_source['y']}"
        if _key in _target.keys():  # 只有存在缓存的对象才会更新
            if self.client.data["searchKid"] == _kid:
                # 可能会不准确，子集的字典更新？ #采集资源计算会有问题
                _target[_key] = recursive_update(_target[_key], _source)
                # print(_target[_key])
            else:
                self.client.log.debug(
                    f"""收到与searchKid不一致的UpdateMap推送，{json.dumps(self.packet['msg'])},searchKid:{self.client.data["searchKid"]}"""
                )

    def godPush(self):  #
        if 'godMsg' in self.client.data.keys():
            _target = self.client.data[self.target]
            _source = self.packet['msg']
            _target.append(_source)

    def rewardPush(self):
        if 'reward' in self.client.data.keys():
            _target = self.client.data[self.target]
            _source = self.packet['msg']
            _target.append(_source)

    def massBattleInfoUpdate(self):
        # "info":{
        #     "mapObj":{
        #         "id":69155,
        #         "x":737,
        #         "y":75,
        #         "type":6,
        #         "featureId":1,
        #         "kid":1
        #     },
        _target = self.client.data[self.target]
        _source = self.packet['msg'][self.source]
        x = _source["mapObj"]['x']
        y = _source["mapObj"]['y']
        objId = f"{x}_{y}"
        _target[objId] = _source