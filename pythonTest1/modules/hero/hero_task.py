# -*- coding: utf-8 -*-
"""
@file   army_taskset.py
@brief:

"""
import random
import json

from localData.errDef import GameErrIds
from modules.hero.hero_defs import *
from modules.common.Types import Tables


class HeroTask():
    """英雄模块"""
    _shared_table_hero = None

    def __init__(self, client):
        self.client = client

        self.table_hero = self.get_shared_hero()  # 英雄
        self.hero_index = 0
        self.hero_org_list = []

        self.set_global_spro = True  # 是否设置全局推送

    def set_hero_global_sync(self):
        if not self.set_global_spro:
            if "syncPlayerInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPlayerInfo")
                self.client.global_sync_key_list.append("hero")
            else:
                if "hero" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("hero")

            self.set_global_spro = True

    @classmethod
    def get_shared_hero(cls):
        """
        初始化 hero
        @return:
        """
        if cls._shared_table_hero is None:
            cls._shared_table_hero = Tables.get_shared_table_hero()
        return cls._shared_table_hero
    
    def recruitOne(self, id=1):
        """
        招募id1普通招募
        id2英雄自选
        id3高级招募
        @param id:
        """
        sproto_name = "recruitOne"
        msg = {
                "id": id,
                # "subId": sub_id
            }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.NUM_NOT_ENOUGH,
            GameErrIds.CONDITION_NOT_MET,
        ])
        self.client.LogDbg("recruitOne res_pkt is {}".format(res_pkt))
        return res_pkt

    def recruitMultiple(self, id=2):
        """
        招募id1普通招募
        id2高级招募
        @param id:
        """
        sproto_name = "recruitOne"
        msg = {
                "id": id,
                "num": 10,
                # "subId": sub_id
            }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.NUM_NOT_ENOUGH,
            GameErrIds.CONDITION_NOT_MET,
        ])
        self.client.LogDbg("recruitMultiple res_pkt is {}".format(res_pkt))
        return res_pkt

    def upgradeHeroStarLv(self, heroCfgId=64102):
        """升级英雄星级
        @param heroCfgId: 英雄配置表id
        """
        sproto_name = "upgradeHeroStarLv"
        msg = {
                "heroCfgId": heroCfgId,
            }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.NUM_NOT_ENOUGH,
            GameErrIds.CONDITION_NOT_MET,
        ])
        self.client.LogDbg("upgradeHeroStarLv res_pkt is {}".format(res_pkt))
        return res_pkt
    
    def getHeroBackgroundReward(self, heroCfgId=0, id=0):
        """获取英雄背景奖励
        @param heroCfgId: 英雄配置表id
        @param id: 背景ID
        """
        sproto_name = "getHeroBackgroundReward"
        msg = {"heroCfgId": heroCfgId, "id": id}
        res_pkt, _ = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.STATUS_CHANGE,
            GameErrIds.NUM_NOT_ENOUGH
        ])
        self.client.LogDbg(f"[HeroTask] getHeroBackgroundReward res_pkt: {res_pkt}")
        return res_pkt
    
    def resetHeroLv(self, heroCfgId=0):
        """重置英雄等级
        @param heroCfgId: 英雄配置表id
        """
        sproto_name = "resetHeroLv"
        msg = {"heroCfgId": heroCfgId}
        res_pkt, _ = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.STATUS_CHANGE,
            GameErrIds.NUM_NOT_ENOUGH
        ])
        self.client.LogDbg(f"[HeroTask] resetHeroLv res_pkt: {res_pkt}")
        return res_pkt
    
    def beginHeroLevelResonance(self, heroCfgId=0, id=0):
        """开始英雄等级共鸣
        @param heroCfgId: 英雄配置表id
        @param id: 共鸣配置表id
        """
        sproto_name = "beginHeroLevelResonance"
        msg = {"heroCfgId": heroCfgId, "id": id}
        res_pkt, _ = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.STATUS_CHANGE
        ])
        self.client.LogDbg(f"[HeroTask] beginHeroLevelResonance res_pkt: {res_pkt}")
        return res_pkt

    def endHeroLevelResonance(self, id=0):
        """结束英雄等级共鸣
        @param id: 共鸣配置表id
        """
        sproto_name = "endHeroLevelResonance"
        msg = {"id": id}
        res_pkt, _ = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.STATUS_CHANGE
        ])
        self.client.LogDbg(f"[HeroTask] endHeroLevelResonance res_pkt: {res_pkt}")
        return res_pkt

    def resetHeroLevelResonanceCd(self, id=0):
        """重置英雄等级共鸣CD
        @param id: 共鸣配置表id
        """
        sproto_name = "resetHeroLevelResonanceCd"
        msg = {"id": id}
        res_pkt, _ = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.STATUS_CHANGE
        ])
        self.client.LogDbg(f"[HeroTask] resetHeroLevelResonanceCd res_pkt: {res_pkt}")
        return res_pkt

    def upgradeHeroLv(self, heroCfgId=0):
        """升级英雄等级
        @param heroCfgId: 英雄配置表id
        """
        sproto_name = "upgradeHeroLv"
        msg = {"heroCfgId": heroCfgId}
        res_pkt, _ = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.STATUS_CHANGE,
            GameErrIds.NUM_NOT_ENOUGH
        ])
        self.client.LogDbg(f"[HeroTask] upgradeHeroLv res_pkt: {res_pkt}")
        return res_pkt

    def upgradeHeroExclusiveEquipLv(self, heroCfgId=0):
        """升级英雄专属装备等级
        @param heroCfgId: 英雄配置表id
        """
        sproto_name = "upgradeHeroExclusiveEquipLv"
        msg = {"heroCfgId": heroCfgId}
        res_pkt, _ = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.STATUS_CHANGE,
            GameErrIds.NUM_NOT_ENOUGH
        ])
        self.client.LogDbg(f"[HeroTask] upgradeHeroExclusiveEquipLv res_pkt: {res_pkt}")
        return res_pkt

    def unlockHeroLevelResonance(self, id=0):
        """解锁共鸣槽位
        @param id: 共鸣配置表id
        """
        sproto_name = "unlockHeroLevelResonance"
        msg = {"id": id}
        res_pkt, _ = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.STATUS_CHANGE
        ])
        self.client.LogDbg(f"[HeroTask] unlockHeroLevelResonance res_pkt: {res_pkt}")
        return res_pkt

    def changeTemplateResonance(self, heroIds={}):
        """调整共鸣模板
        @param heroIds: {模版槽位id: 英雄id} 的字典
        """
        sproto_name = "changeTemplateResonance"
        msg = {
            "heroIds": list(heroIds.items())  # 转换为列表形式的键值对
        }
        res_pkt, _ = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.STATUS_CHANGE
        ])
        self.client.LogDbg(f"[HeroTask] changeTemplateResonance res_pkt: {res_pkt}")
        return res_pkt
    
    def upgradeHeroSkill(self, heroCfgId=0, slotId=0):
        """升级英雄技能
        @param heroCfgId: 英雄配置表id
        @param slotId: 技能槽位id
        """
        sproto_name = "upgradeHeroSkill"
        msg = {
            "heroCfgId": heroCfgId,
            "slotId": slotId
        }
        res_pkt, _ = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.STATUS_CHANGE,
            GameErrIds.NUM_NOT_ENOUGH
        ])
        self.client.LogDbg(f"[HeroTask] upgradeHeroSkill res_pkt: {res_pkt}")
        return res_pkt
    
    def adjustBuildCell(self, build_id):
        """
        调整建筑槽中的英雄配置。
        @param build_id: 阵型ID (uint32)
        """
        sproto_name = "adjustBuildCell"
        hero_list = self.client.sync_data.hero_list
        
        # 构造 hero_info，槽位从 1~3，英雄ID从 hero_list 中获取
        hero_info = [{"k": slot, "v": hero_list[slot - 1]} for slot in range(1, 4)]
        
        msg = {
            "buildId": build_id,
            "heros": hero_info
        }
        
        res_pkt, _ = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.STATUS_CHANGE,
            GameErrIds.NUM_NOT_ENOUGH
        ])
        self.client.LogDbg(f"[HeroTask] adjustBuildCell res_pkt: {res_pkt}")
        return res_pkt
    
    def setGarrisonHeros(self):
        """
        调整建筑槽中的英雄配置。
        @param build_id: 阵型ID (uint32)
        """
        sproto_name = "setGarrisonHeros"
        hero_list = self.client.sync_data.hero_list
        hero_info = random.sample(hero_list, 5)
        hero_info_dic = {"heroIds": hero_info}
        msg = {           
            "garrisonHeros": hero_info_dic
        }
        
        res_pkt, _ = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.STATUS_CHANGE,
            GameErrIds.NUM_NOT_ENOUGH
        ])
        self.client.LogDbg(f"[HeroTask] setGarrisonHeros res_pkt: {res_pkt}")
        return res_pkt

    
    # =========================封装英雄模块

    def exchange_hero(self):
        """
        兑换英雄
        """
        self.client.backpack_task.get_hero_piece_item()
        for hero_id in HERO_LIST:
            if hero_id not in self.client.sync_data.hero_org_list:
                # 将 62303  修改为 302303
                replacement_prefix = 30
                last_four_digits = hero_id % 10000
                # 构建新数字，将前两位替换为30
                hero_piece_id = replacement_prefix * 10000 + last_four_digits
                self.client.LogDbg("hero_piece_id is {}".format(hero_piece_id))
                hero_piece_num = self.client.backpack_task.hero_piece_32.get(hero_piece_id)
                self.client.LogDbg("hero_piece_num is {}".format(hero_piece_num))
                if hero_piece_num and hero_piece_num >= 10:
                    self.client.exchange_task.resExchangeOne(item_id=hero_id, count=1)

    def set_troop_hero_info(self, count=5, random_num=False, troop_type=1):
        # 确保随机抽取的数量不超过英雄列表的长度
        self.client.LogDbg("set_troop_hero_info, troop_type is {}".format(troop_type))
        if random_num:
            count = random.randint(1, len(hero_list))
        else:
            hero_list = self.client.sync_data.hero_list
            if count > len(hero_list):
                count = len(hero_list)

        # 随机选择不重复的英雄 ID
        # if 64306 in hero_list:
        #     hero_list.remove(64306)
        selected_heroes = random.sample(hero_list, count)

        hero_info = []
        # army_info = {
        #     230011: 6
        # }
        if troop_type==2:
            army_info = {}
        else:
            army_info = self.client.army_task.set_troop_army_random_info(max_army=True)
        # 生成每个选中的英雄的信息
        for hero_id in selected_heroes:
            hero_data = {
                "army": army_info,
                "heroId": hero_id,
                "index": selected_heroes.index(hero_id) + 1  # 为了确保索引从1开始
            }
            hero_info.append(hero_data)
        self.client.LogDbg("hero_info is {}, type is {}".format(hero_info, type(hero_info)))
        # json.dumps(hero_info, indent=4)  # 返回格式化的JSON字符串
        return hero_info

    # def set_troop_hero_info(self, count=3):
    #     # global taken_items
    #     # if 'taken_items' not in globals():
    #     #     taken_items = []
    #     hero_list = self.client.sync_data.hero_list
    #     self.client.LogDbg("hero_list is {}".format(hero_list))
    #     # select_hero_list = []
    #     # available_items = [hero_id for hero_id in hero_list if hero_id not in taken_items]
    #     #
    #     # for _ in range(count):
    #     #     if len(available_items) == 0:
    #     #         print("No more items available.")
    #     #         break
    #     #     selected_item = available_items.pop(0)
    #     #     taken_items.append(selected_item)
    #     #     select_hero_list.append(selected_item)
    #     hero_num = len(hero_list)
    #     min_num = min(hero_num, count)
    #     select_hero_list = random.sample(hero_list, min_num)
    #     self.client.LogDbg("select_hero_list is {}".format(select_hero_list))
    #     return select_hero_list



    def useItems(self, item_id_1=120002, num_1=5, hero_id=61301, item_id_2=0, num_2=0):
        sproto_name = "useItems"
        msg = {
            "optionalItems2use": [
                {
                    "itemCfgId": item_id_1,
                    "num": num_1,
                    "params": {
                        "heroExpParam": {
                            "heroCfgId": hero_id
                        }
                    }
                },
                {
                    "itemCfgId": item_id_2,
                    "num": num_2,
                    "params": {
                        "heroExpParam": {
                            "heroCfgId": hero_id
                        }
                    }
                }
            ]
        }
        if not item_id_2:
            del msg["optionalItems2use"][1]
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
            GameErrIds.NUM_NOT_ENOUGH,
            GameErrIds.HERO_MAX_LEVEL,
        ])
        self.client.LogDbg("use_items res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt

    def random_up_hero_lv(self):
        """
        随机升级英雄等级
        """
        hero_org_list = self.client.sync_data.hero_org_list
        self.client.LogDbg("hero_org_list is {}".format(hero_org_list))
        if hero_org_list:
            hero_id = random.choice(hero_org_list)
            self.upgradeHeroLv(hero_id)

    def update_hero_lv(self, target_hero_id=None, target_hero_lv=1):
        """
        升级英雄等级
        @param target_hero_id: 英雄ID
        @param target_hero_lv: 英雄等级
        """
        self.set_hero_global_sync()
        self.client.LogDbg("target_hero_id is {}, target_hero_lv is {}".format(target_hero_id, target_hero_lv))
        if not target_hero_id:
            self.client.LogDbg("hero_org_list is {}".format(self.client.sync_data.hero_org_list))
            if self.client.sync_data.hero_org_list:
                target_hero_id = random.choice(self.client.sync_data.hero_org_list)

        self.client.LogDbg("target_hero_id is {}, target_hero_lv is {}".format(target_hero_id, target_hero_lv))
        hero_info = self.client.sync_data.player_all_module_info.get("hero")
        self.client.LogDbg("hero_info is {}".format(hero_info))
        if hero_info and target_hero_id in hero_info and "lv" in hero_info[target_hero_id]:
            hero_lv = hero_info[target_hero_id]["lv"]
            self.client.LogDbg("hero_lv is {}".format(hero_lv))
            
            while hero_lv < target_hero_lv:
                res_pkt = self.upgradeHeroLv(target_hero_id)
                
                if res_pkt.get("err") == GameErrIds.SUCCESS:
                    hero_lv = self.client.sync_data.player_all_module_info.get("hero").get(target_hero_id).get("lv")
                elif res_pkt.get("err") == GameErrIds.HERO_LV_UP_PRECOND:
                    cur_lv = self.client.sync_data.get_building_info(152)
                    up_res = self.client.city_task.BuildBuilding(build_id=152, build_lev=cur_lv + 1, is_fast=True)
                    # upgrade_hero = self.client.city_task.upgrade_city(build_id=152, is_fast=True,
                    #                                                   sync_pro="syncPlayerInfo",
                    #                                                   sync_key="city", cur_lv=cur_lv)
                    if not up_res.get("isSuccessed"):
                        break
                else:
                    break

    def update_many_hero_lv(self, target_hero_num, target_hero_lv):
        """
        升级多个英雄等级
        @param target_hero_num: 英雄数量
        @param target_hero_lv: 英雄等级
        """
        self.set_hero_global_sync()
        self.hero_org_list = self.client.sync_data.hero_org_list
        if target_hero_num <= len(self.client.sync_data.hero_org_list):
            hero_org_list = random.sample(self.hero_org_list, target_hero_num)
            for hero_id in hero_org_list:
                hero_lv = self.client.sync_data.player_all_module_info.get("hero").get(hero_id).get("lv")
                while hero_lv < target_hero_lv:
                    res_pkt = self.upgradeHeroLv(hero_id)
                
                    if res_pkt.get("err") == GameErrIds.SUCCESS:
                        hero_lv = self.client.sync_data.player_all_module_info.get("hero").get(hero_id).get("lv")
                    elif res_pkt.get("err") == GameErrIds.HERO_LV_UP_PRECOND:
                        cur_lv = self.client.sync_data.get_building_info(152)
                        up_res = self.client.city_task.BuildBuilding(build_id=152, build_lev=cur_lv + 1, is_fast=True)                   
                        if not up_res.get("isSuccessed"):
                            break
                    else:
                        break
        else:
            self.client.LogDbg("exchange_hero")
            self.client.hero_task.exchange_hero()

    def update_hero_star_lv(self, target_hero_lv=0, target_hero_id=None, up_count=1):
        """
        升级英雄星级
        @param target_hero_id: 升级的英雄ID
        @param target_hero_lv: 升级英雄星级
        @param up_count: 升级数量
        """
        self.client.LogDbg("target_hero_lv is {}, target_hero_id is {}".format(target_hero_lv, target_hero_id))
        self.set_hero_global_sync()
        if target_hero_id:
            hero_info = self.client.sync_data.hero.get(target_hero_id)
            hero_count = 1
        else:
            if up_count == 2:
                target_hero_id = 62201
                self.client.exchange_task.resExchangeOne(item_id=target_hero_id, count=1)
                hero_info = self.client.sync_data.hero.get(target_hero_id)
                hero_count = 1
            else:
                self.client.LogDbg("hero_org_list is {}".format(self.client.sync_data.hero_org_list))
                if self.client.sync_data.hero_org_list:
                    hero_count = len(self.client.sync_data.hero_org_list)
                    target_hero_id = random.choice(self.client.sync_data.hero_org_list)
                    hero_info = self.client.sync_data.hero.get(target_hero_id)
                else:
                    hero_count = 0
                    # hero_info = {}
        self.client.LogDbg("target_hero_id is {}".format(target_hero_id))
        self.client.LogDbg("hero is {}".format(self.client.sync_data.hero))
        # self.client.LogDbg("hero_info is {}".format(hero_info))
        self.client.LogDbg("hero_org_list is {}".format(self.client.sync_data.hero_org_list))

        if not target_hero_lv:
            # 没指定等级的时候，随便升级
            if target_hero_id:
                # self.upgradeHeroStarLv(target_hero_id)
                self.up_here_star_lv_times(target_hero_id)
            else:
                target_hero_id = random.choice(self.client.sync_data.hero_org_list)
                self.up_here_star_lv_times(target_hero_id)
                # self.upgradeHeroStarLv(target_hero_id)
        else:
            if hero_count == 1:
                hero_star_lv = hero_info.get("starLv")
                while hero_star_lv < target_hero_lv:
                    self.client.LogDbg("Run in while update_hero_star_lv 1")
                    res_pkt = self.upgradeHeroStarLv(target_hero_id)
                    if res_pkt.get("err") == GameErrIds.HERO_STAR_LV_UP_PRECOND:
                        break
                    elif res_pkt.get("err") == GameErrIds.NUM_NOT_ENOUGH:
                        break
                    elif res_pkt.get("err") == GameErrIds.CFG_ID_ERROR:
                        break
                    hero_info = self.client.sync_data.hero.get(target_hero_id)
                    hero_star_lv = hero_info.get("starLv")
            elif hero_count > 1:
                for target_hero_id in self.client.sync_data.hero_org_list:
                    hero_info = self.client.sync_data.hero.get(target_hero_id)
                    hero_star_lv = hero_info.get("starLv")
                    while hero_star_lv < target_hero_lv:
                        self.client.LogDbg("Run in while update_hero_star_lv 2")
                        res_pkt = self.upgradeHeroStarLv(target_hero_id)
                        if res_pkt.get("err") == GameErrIds.HERO_STAR_LV_UP_PRECOND:
                            break
                        elif res_pkt.get("err") == GameErrIds.NUM_NOT_ENOUGH:
                            break
                        hero_info = self.client.sync_data.hero.get(target_hero_id)
                        hero_star_lv = hero_info.get("starLv")

    def hero_wear_equip(self, hero_equip_list=None):
        """
        给英雄戴装备
        """
        if hero_equip_list:
            hero_org_list = hero_equip_list
        else:
            hero_org_list = self.client.sync_data.hero_org_list

        if hero_org_list:
            hero_id = random.choice(hero_org_list)
            self.client.LogDbg("hero_id is {}".format(hero_id))
            self.client.backpack_task.get_equip_item()
            # hero_type = int(str(hero_id)[-4])            
            equip_hero_list = list(self.client.backpack_task.equip_hero_item.keys())
            self.client.LogDbg("equip_hero_list is {}".format(equip_hero_list))

            if hero_id not in equip_hero_list:
                hero_type = self.table_hero.get(hero_id).professionType
                self.client.LogDbg("hero_type is {}".format(hero_type))

                # 处理 item_type_41
                equip_item_41 = self.client.backpack_task.equip_item_41.get(hero_type)
                if equip_item_41 and isinstance(equip_item_41, list):
                    item_type_41 = random.choice(equip_item_41)
                    item_id = item_type_41.get("id")
                    self.client.backpack_task.equipWear(hero_id, item_id)

                # 处理 item_type_42
                equip_item_42 = self.client.backpack_task.equip_item_42.get(hero_type)
                self.client.LogDbg("equip_item_42 is {}".format(equip_item_42))
                self.client.LogDbg("isinstance is {}".format(isinstance(equip_item_42, list)))
                if equip_item_42 and isinstance(equip_item_42, list):
                    item_type_42 = random.choice(equip_item_42)
                    self.client.LogDbg("item_type_42 is {}".format(item_type_42))
                    item_id = item_type_42.get("id")
                    self.client.backpack_task.equipWear(hero_id, item_id)

                # 处理 item_type_43
                equip_item_43 = self.client.backpack_task.equip_item_43.get(hero_type)
                if equip_item_43 and isinstance(equip_item_43, list):
                    item_type_43 = random.choice(equip_item_43)
                    item_id = item_type_43.get("id")
                    self.client.backpack_task.equipWear(hero_id, item_id)

                # 处理 item_type_44
                equip_item_44 = self.client.backpack_task.equip_item_44.get(hero_type)
                if equip_item_44 and isinstance(equip_item_44, list):
                    item_type_44 = random.choice(equip_item_44)
                    item_id = item_type_44.get("id")
                    self.client.backpack_task.equipWear(hero_id, item_id)

    def hero_wear_all_equip(self):
        """
        给所有英雄戴装备
        """
        hero_org_list = self.client.sync_data.hero_org_list
        if hero_org_list:
            for hero_id in hero_org_list:
                # hero_id = random.choice(hero_org_list)
                self.client.backpack_task.get_equip_item()
                hero_type = int(str(hero_id)[-4])
                # 处理 item_type_41
                equip_item_41 = self.client.backpack_task.equip_item_41.get(hero_type)
                if equip_item_41 and isinstance(equip_item_41, list):
                    item_type_41 = random.choice(equip_item_41)
                    item_id = item_type_41.get("id")
                    self.client.backpack_task.equipWear(hero_id, item_id)

                # 处理 item_type_42
                equip_item_42 = self.client.backpack_task.equip_item_42.get(hero_type)
                if equip_item_42 and isinstance(equip_item_42, list):
                    item_type_42 = random.choice(equip_item_42)
                    item_id = item_type_42.get("id")
                    self.client.backpack_task.equipWear(hero_id, item_id)

                # 处理 item_type_43
                equip_item_43 = self.client.backpack_task.equip_item_43.get(hero_type)
                if equip_item_43 and isinstance(equip_item_43, list):
                    item_type_43 = random.choice(equip_item_43)
                    item_id = item_type_43.get("id")
                    self.client.backpack_task.equipWear(hero_id, item_id)

                # 处理 item_type_44
                equip_item_44 = self.client.backpack_task.equip_item_44.get(hero_type)
                if equip_item_44 and isinstance(equip_item_44, list):
                    item_type_44 = random.choice(equip_item_44)
                    item_id = item_type_44.get("id")
                    self.client.backpack_task.equipWear(hero_id, item_id)

    def up_all_hero_equip_lv(self):
        """
        给所有英雄装备升星
        """
        # self.client.cheat_task.add_hero_equip_item()
        self.client.cheat_task.add_hero_item()
        self.client.backpack_task.get_equip_item()
        self.hero_wear_all_equip()
        equip_hero_list = list(self.client.backpack_task.equip_hero_item.keys())
        for equip_hero in equip_hero_list:
            equip_id_list = self.client.backpack_task.equip_hero_item.get(equip_hero)
            for equip_id in equip_id_list:
                up_times = random.randint(80, 110)
                for i in range(1, up_times):
                    # equip_id = random.choice(self.client.backpack_task.equip_hero_item.get(equip_hero))
                    if self.client.backpack_task.cost_item_list:
                        cost_item_id = random.choice(self.client.backpack_task.cost_item_list)
                        if equip_id and cost_item_id:
                            res_pkt = self.client.backpack_task.equipLvUp(equip_id, cost_item_id=cost_item_id)
                            if res_pkt.get("err") == GameErrIds.ITEM_NOT_EXIST:
                                self.client.backpack_task.cost_item_list.remove(cost_item_id)
                # if self.client.backpack_task.cost_equip_list:
                #     cost_equip_id = random.choice(self.client.backpack_task.cost_equip_list)
                #     if equip_id and cost_equip_id:
                #         res_pkt = self.client.backpack_task.equipLvUp(equip_id, cost_equip_id=cost_equip_id)
                #         if res_pkt.get("err") == GameErrIds.ITEM_NOT_EXIST:
                #             self.client.backpack_task.cost_equip_list.remove(cost_equip_id)

    def up_hero_equip_lv(self):
        """
        给英雄装备升星
        """
        self.client.backpack_task.get_equip_item()
        self.client.LogDbg("backpack_task.equip_hero_item is *** {}".format(self.client.backpack_task.equip_hero_item))
        if not self.client.backpack_task.equip_hero_item:
            self.client.LogDbg("hero_wear_equip")
            self.hero_wear_equip()
            self.client.backpack_task.get_equip_item()
        else:
            org_hero_list = self.client.sync_data.hero_org_list
            equip_hero_list = list(self.client.backpack_task.equip_hero_item.keys())
            self.client.LogDbg("equip_hero_list is {}".format(equip_hero_list))
            set_org_hero_list = set(org_hero_list)
            set_equip_hero_list = set(equip_hero_list)
            not_equip_hero_list = list(set_org_hero_list - set_equip_hero_list)
            self.client.LogDbg("set_org_hero_list is {}, set_equip_hero_list is {}, not_equip_hero_list is {}".format(set_org_hero_list, set_equip_hero_list, not_equip_hero_list))
            if not_equip_hero_list:
                self.hero_wear_equip(not_equip_hero_list)
                self.client.backpack_task.get_equip_item()
        self.client.LogDbg("backpack_task.equip_hero_item is ### {}".format(self.client.backpack_task.equip_hero_item))
        if self.client.backpack_task.equip_hero_item:
            equip_hero = random.choice(list(self.client.backpack_task.equip_hero_item.keys()))
            equip_id = random.choice(self.client.backpack_task.equip_hero_item.get(equip_hero))
            if self.client.backpack_task.cost_item_list:
                cost_item_id = random.choice(self.client.backpack_task.cost_item_list)
                if equip_id and cost_item_id:
                    res_pkt = self.client.backpack_task.equipLvUp(equip_id, cost_item_id=cost_item_id)
                    if res_pkt.get("err") == GameErrIds.ITEM_NOT_EXIST:
                        self.client.backpack_task.cost_item_list.remove(cost_item_id)
            # if self.client.backpack_task.cost_equip_list:
            #     cost_equip_id = random.choice(self.client.backpack_task.cost_equip_list)
            #     if equip_id and cost_equip_id:
            #         res_pkt = self.client.backpack_task.equipLvUp(equip_id, cost_equip_id=cost_equip_id)
            #         if res_pkt.get("err") == GameErrIds.ITEM_NOT_EXIST:
            #             self.client.backpack_task.cost_equip_list.remove(cost_equip_id)

    def recruit_times(self, recruit_time=1, recruit_type=0):
        """
        抽取英雄碎片
        @param recruit_time:
        @param sub_type:
        """
        while recruit_time > 0:
            if not recruit_type:
                recruit_type = random.randint(1, 3)
            res_pkt = self.recruitOne(recruit_type)
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                recruit_time -= 1
            else:
                break

    def random_recruit(self):
        """
        随机抽奖
        """
        random_time = random.choice([1, 10])
        recruit_type = random.randint(1, 2)
        if random_time == 1:
            self.recruitOne(recruit_type)
        else:
            self.recruitMultiple(recruit_type)
        self.exchange_hero()

    def get_hero_item_value(self, hero_lv, hero_item_dic):
        """
        获取英雄等级对于的经验书
        @param hero_lv:
        @param hero_item_dic:
        @return:
        """
        for key in sorted(hero_item_dic.keys()):  # , reverse=True
            self.client.LogDbg("key is {}".format(key))
            if hero_lv <= key:
                return hero_item_dic[key]

        # 如果 hero_lv 大于字典中所有的键，则返回 None 或其他默认值
        return None

    def up_all_hero_lv(self, up_times=5):
        if self.client.sync_data.hero_org_list:
            for target_hero_id in self.client.sync_data.hero_org_list:
                hero_info = self.client.sync_data.hero.get(target_hero_id)
                hero_star_lv = hero_info.get("starLv")
                while up_times > 0:
                    self.client.LogDbg("Run in while update_hero_star_lv")
                    res_pkt = self.upgradeHeroStarLv(target_hero_id)
                    if res_pkt.get("err") == GameErrIds.HERO_STAR_LV_UP_PRECOND:
                        break
                    elif res_pkt.get("err") == GameErrIds.NUM_NOT_ENOUGH:
                        break
                    elif res_pkt.get("err") == GameErrIds.SUCCESS:
                        up_times -= 1
                    hero_info = self.client.sync_data.hero.get(target_hero_id)
                    hero_star_lv = hero_info.get("starLv")

    def up_hero_power(self):
        """
        提升英雄战力
        """
        castle_lv = self.client.sync_data.get_building_info(100)
        self.client.LogDbg("castle_lv is {}".format(castle_lv))
        if castle_lv >= 10:
            self.exchange_hero()
            self.update_hero_star_lv()
            self.up_here_lv_times()
            if castle_lv >= 12:
                self.up_hero_equip_lv()

    def up_here_star_lv_times(self, hero_id=61302, up_times=10):
        """
        升级英雄星级
        @param hero_id:
        @param up_times:
        """
        self.client.LogDbg("Run in up_here_star_lv_times")
        hero_info = self.client.sync_data.hero.get(hero_id)
        star_lv = hero_info.get("starLv")
        while star_lv < 55 and up_times > 0:
            res_pkt = self.upgradeHeroStarLv(hero_id)
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                up_times -= 1
            elif res_pkt.get("err") == GameErrIds.HERO_STAR_LV_UP_PRECOND:
                break
            elif res_pkt.get("err") == GameErrIds.NUM_NOT_ENOUGH:
                break
            hero_info = self.client.sync_data.hero.get(hero_id)
            star_lv = hero_info.get("starLv")

    def up_here_lv_times(self, up_lv=5):
        """
        随机升级英雄等级
        @param up_lv:
        """
        self.client.LogDbg("Run in up_here_lv_times")
        hero_org_list = self.client.sync_data.hero_org_list
        if hero_org_list:
            hero_id = random.choice(hero_org_list)
            hero_info = self.client.sync_data.hero.get(hero_id)
            hero_lv = hero_info.get("lv")
            target_lv = min(80, hero_lv + up_lv)
            self.update_hero_lv(hero_id, target_lv)









