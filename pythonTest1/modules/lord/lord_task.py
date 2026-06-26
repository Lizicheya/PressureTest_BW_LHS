# -*- coding: utf-8 -*-
import random
import json

from localData.errDef import GameErrIds
from modules.common.Types import Tables


class LordTask():
    """领主信息任务集"""
    _shared_table_lord_talent_lv = None

    def __init__(self, client):
        self.client = client
        self.cur_server_time = 0  # 当前服务器时间
        self.match_time = 0  # 当前测试机器时间

        self.do_curl_cheat = True  # 是否进行curl作弊

        # self.team_id = 0        # 玩家队伍信息
        # self.map_id = 0         # 玩家地图ID
        self.troop_id_min = 1837468647967962377  # 玩家部队的最小值
        self.default_troop_list = []  # 默认的部队ID

        self.max_client = 0  # 客户端登录数
        self.logout_client = 0  # 客户端退出数
        self.login_ing_client = 0  # 游戏中的客户端数

        self.vip_lv = 0  # 玩家VIP等级
        self.active_outfit = False  # 是否激活装备
        self.active_badge = False  # 是否激活宝物

        # 领主天赋
        self.table_lord_talent_lv = self.get_shared_lord_talent_lv()

    # ======================================================
    @classmethod
    def get_shared_lord_talent_lv(cls):
        if cls._shared_table_lord_talent_lv is None:
            cls._shared_table_lord_talent_lv = Tables.get_shared_table_lord_talent_lv()
        return cls._shared_table_lord_talent_lv

    def get_talent_info(self, talent_id, talent_lv):
        talent_pre_id = 0
        talent_info = self.table_lord_talent_lv.get_by_id_lv(talent_id, talent_lv).conditions
        if talent_info:
            talent_info_list = list(talent_info.keys())
            talent_pre_id = random.choice(talent_info_list)
        self.client.LogDbg(
            "talent_info is {}, type is {}, talent_pre_id is {}".format(talent_info, type(talent_info), talent_pre_id))
        return talent_pre_id

    def get_all_talent_list(self, talent_id):
        talent_pre_list = [talent_id]
        talent_pre_id = self.get_talent_info(talent_id, 1)
        while talent_pre_id:
            if talent_pre_id not in talent_pre_list:
                talent_pre_list.append(talent_pre_id)
            talent_pre_id = self.get_talent_info(talent_pre_id, 1)
        self.client.LogDbg("talent_pre_list is {}".format(talent_pre_list))
        sorted_list = sorted(talent_pre_list)
        return sorted_list

    def update_vip_lv(self):
        """
        200803 10000VIP点数
        @return:
        """
        vip_info = self.client.sync_data.player_all_module_info.get("vip")

        if vip_info:
            self.vip_lv = vip_info.get("vipLv")
        if self.vip_lv < 12:
            self.client.LogDbg("Run in update_vip_lv")
            self.client.cheat_task.addAssets(1054, 99999999)
            # self.client.exchange_task.resExchangeMultipleAndUse(200803, 540)

    def update_rand_vip_lv(self):
        """
        200803 10000VIP点数
        @return:
        """
        vip_info = self.client.sync_data.player_all_module_info.get("vip")
        if vip_info:
            self.vip_lv = vip_info.get("vipLv")
        if not self.vip_lv:
            self.client.LogDbg("Run in update_vip_lv")
            random_num = random.randint(100, 540)
            self.client.exchange_task.resExchangeMultipleAndUse(200803, random_num)

    def re_name(self, new_name=None, min_len=3, max_len=15):
        """
        修改名字
        @return:
        """
        self.client.LogDbg("Run here")
        if not new_name:
            new_name = self.client.common_fun.RandomChar(min_len, max_len)
        elif len(new_name) < 3:
            new_name = self.client.common_fun.RandomChar(min_len, max_len)
        self.client.LogDbg("new_name is {}".format(new_name))
        sproto_name = "rename"
        msg = {
            "items2use": {
                "240011": {
                    "key": 240011,
                    "value": 1
                },
            },
            "name": new_name
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
        ])
        self.client.LogDbg("rename res_pkt is {}".format(res_pkt))
    
    def rename_user(self, new_name=None, min_len=3, max_len=15):
        """
        自己改写的修改名字，改为玩家的登录账号
        @return:
        """
        self.client.LogDbg("rename_user")
        if not new_name:
            new_name = self.client.rename_id
            # new_name = self.client.common_fun.RandomChar(min_len, max_len)
        elif len(new_name) < 3:
            new_name = self.client.common_fun.RandomChar(min_len, max_len)
        self.client.LogDbg("new_name is {}".format(new_name))
        sproto_name = "rename"
        msg = {
                "items2use" : {},
                "name" : str(new_name)
                }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
        ])
        self.client.LogDbg("rename res_pkt is {}".format(res_pkt))
    

    def up_lord_lv(self):
        """
        升级领主等级
        @return:
        """
        self.client.exchange_task.resExchangeMultipleAndUse(370001, 10)

    def payCreateGameOrder(self, goods_id=800010):
        sproto_name = "payCreateGameOrder"
        msg = {
            "goodsId": goods_id,
            "useToken": False,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
        ])
        order_id = res_pkt.get("result").get("gameOrderId")
        self.client.LogDbg("payCreateGameOrder order_id is {}".format(order_id))
        return order_id

    def up_random_lord_lv(self):
        item_num = random.randint(50000, 90000)
        self.client.backpack_task.useItem(370005, item_num)

    def reqResetTalentPage(self):
        sproto_name = "reqResetTalentPage"
        msg = {
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
        ])
        self.client.LogDbg("reqResetTalentPage res_pkt is {}".format(res_pkt))

    def reqActiveLordOutfit(self, part_id):
        """
        激活领主装备
        @param part_id:
        @return:
        """
        sproto_name = "reqActiveLordOutfit"
        msg = {
            "part": part_id
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
        ])
        self.client.LogDbg("reqActiveLordOutfit res_pkt is {}".format(res_pkt))

    def reqActiveLordbadge(self, part_id, pos_id):
        """
        激活领主宝物
        @param part_id:部位ID
        @return:
        """
        sproto_name = "reqActiveLordbadge"
        msg = {
            "part": part_id,
            "pos": pos_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
        ])
        self.client.LogDbg("reqActiveLordbadge res_pkt is {}".format(res_pkt))

    def active_all_lord_outfit(self):
        """
        激活所有装备
        @return:
        """
        if not self.active_outfit:
            for i in range(1, 7):
                self.reqActiveLordOutfit(i)
        self.active_outfit = True

    def active_all_lord_badge(self):
        """
        激活所有宝物
        @return:
        """
        if not self.active_badge:
            for i in range(1, 7):
                up_time = random.randint(5, 10)
                for j in range(1, 4):
                    self.reqActiveLordbadge(i, j)
                    for k in range(1, up_time):
                        self.reqUpgradeLordbadge(i, j)
        self.active_badge = True

    def up_lord_outfit(self):
        # self.client.cheat_task.add_badge_item()
        self.active_all_lord_outfit()
        for i in range(1, 7):
            up_time = random.randint(15, 39)
            for j in range(1, up_time):
                self.reqUpgradeLordOutfit(i)

        self.active_all_lord_badge()

    def reqUpgradeLordOutfit(self, part_id):
        """
        升级领主装备
        @param part_id:
        @return:
        """
        sproto_name = "reqUpgradeLordOutfit"
        msg = {
            "part": part_id
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
        ])
        self.client.LogDbg("reqUpgradeLordOutfit res_pkt is {}".format(res_pkt))

    def reqUpgradeLordbadge(self, part_id, pos_id):
        """
        升级领主装备
        @param part_id:
        @param pos_id:
        @return:
        """
        sproto_name = "reqUpgradeLordbadge"
        msg = {
            "part": part_id,
            "pos": pos_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
        ])
        self.client.LogDbg("reqUpgradeLordbadge res_pkt is {}".format(res_pkt))

    def get_default_troop_list(self):
        """
        获取默认的队列列表
        @return:
        """
        # 内存调试
        self.client.sync_data.get_troop_base_info()
        base_troop_id = 1837468654520827905
        base_uid = 100001
        n = self.client.sync_data.troop_max_num
        self.client.LogDbg("troop_max_num is {}".format(self.client.sync_data.troop_max_num))
        self.troop_id_min = (self.client.uid - base_uid) * 65536 + base_troop_id
        self.default_troop_list = [self.troop_id_min + i for i in range(n)]
        self.client.LogDbg("default_troop_list is {}".format(self.default_troop_list))

    def get_target_id_by_uid(self, target_uid):
        """
        根据uid返回玩家的实际ID
        @param target_uid:
        @return:
        """
        base_id = 18014405063147520
        target_id = base_id + (target_uid - 100001) * 65536
        return target_id

    # def speed_up_queue(self, queue_cfg_id=1191, sync_pro=None, sync_key=None):
    #     """
    #     加速队列
    #     :return:
    #     """
    #     sproto_name = "speedupQueue"
    #     msg = {
    #             "queueCfgId": queue_cfg_id,
    #             "resExchanges": {
    #                 "130004": {
    #                     "key": 130004,
    #                     "value": 3
    #                 }
    #             }
    #         }
    #     res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, sync_pro=sync_pro, sync_key=sync_key,
    #                                                    ignoreErrs=[GameErrIds.BUILD_ID_QUEUE, GameErrIds.NUM_NOT_ENOUGH, GameErrIds.NOT_FOUND, GameErrIds.CHECK_COND_FAIL])
    #     self.client.LogDbg("speed_up_queue res_pkt is {}".format(res_pkt))
    #     return res_pkt

    def speed_up_queue(self, queue_cfg_id=1191, sync_pro=None, sync_key=None):
        """
        加速队列
        :return:
        """
        sproto_name = "speedupQueue"
        msg = {
            "queueCfgId": queue_cfg_id,
            "items": {
                "130004": {
                    "key": 130004,
                    "value": 3
                }
            }
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, sync_pro=sync_pro, sync_key=sync_key,
                                                       ignoreErrs=[GameErrIds.BUILD_ID_QUEUE, GameErrIds.NUM_NOT_ENOUGH,
                                                                   GameErrIds.NOT_FOUND, GameErrIds.CHECK_COND_FAIL])
        self.client.LogDbg("speed_up_queue res_pkt is {}".format(res_pkt))
        return res_pkt

    def up_lord_power(self):
        """
        增加领主战力
        """
        self.client.LogDbg("before army info is {}".format(self.client.sync_data.army))
        self.client.army_task.train_army_by_type(is_fast=True)
        self.client.army_task.cure_wounded_army()
        self.client.army_task.update_army_lv()
        self.client.city_task.build_or_upgrade_build(True)
        self.client.tech_task.randomResearchTech()
        self.client.hero_task.random_recruit()
        self.client.LogDbg("after army info is {}".format(self.client.sync_data.army))

    def reqUpgradeLordTalent(self, talent_id):
        """
        升级领主天赋
        @return:
        """
        sproto_name = "reqUpgradeLordTalent"
        msg = {
            "talentId": talent_id,
            "bOneKey": True
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
        ])
        self.client.LogDbg("reqUpgradeLordTalent res_pkt is {}".format(res_pkt))

    def up_lord_talent_random(self, talent_id):
        self.reqResetTalentPage()
        talent_pre_list = self.get_all_talent_list(talent_id)
        if talent_pre_list:
            for talent_pre_id in talent_pre_list:
                self.reqUpgradeLordTalent(talent_pre_id)

    # region 内部方法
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
