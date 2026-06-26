#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   backpack_task.py
'''
from localData.errDef import GameErrIds
import random
import time
from modules.common.Types import Tables


class BackpackTask():
    _shared_table_item = None

    def __init__(self, client):
        self.client = client
        self.backpack_item = {}     # 背包物品
        self.equip_item_list = []   # 装备列表

        self.table_item = self.get_shared_item()

        self.new_item_dict = {}     # 对item根据子类型进行分类
        self.equip_item_41 = {}   # 装备头盔
        self.equip_item_42 = {}  # 装备盔甲
        self.equip_item_43 = {}  # 装备武器
        self.equip_item_44 = {}  # 装备鞋子
        self.equip_item_45 = {}  # 装备专属
        self.hero_piece_32 = {}  # 英雄碎片

        self.cost_equip_list = []  # 升级所需要的装备ID
        self.cost_item_list = []   # 升级所需要的宝石ID

        self.equip_item_slot_41 = {}  # 已装备头盔
        self.equip_item_slot_42 = {}  # 已装备盔甲
        self.equip_item_slot_43 = {}  # 已装备武器
        self.equip_item_slot_44 = {}  # 已装备鞋子

        self.equip_hero_item = {}   # 英雄已戴的装备

        self.set_global_spro = False    # 背包全局推送

    @classmethod
    def get_shared_item(cls):
        if cls._shared_table_item is None:
            cls._shared_table_item = Tables.get_shared_table_item()
        return cls._shared_table_item

    def set_item_global_sync(self):
        if not self.set_global_spro:
            if "syncPlayerInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPlayerInfo")
                self.client.global_sync_key_list.append("item")

            else:
                if "item" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("item")
            self.set_global_spro = True

    def equipLvUp(self, equip_id, cost_equip_id=None, cost_item_id=None, up_times=10):
        sproto_name = "equipLvUp"
        for i in range(up_times):
            if cost_equip_id:
                msg = {
                    "costItems": {
                    },
                    "id": equip_id,
                    "costEquips": [{
                        "id": cost_equip_id

                    }]
                }
            elif cost_item_id:
                msg = {
                    "costItems": [{
                        "itemCfgId": cost_item_id,
                        "num": 1
                    }],
                    "id": equip_id,
                    "costEquips": {}
                }
            res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                        ignoreErrs=[])
            self.client.LogDbg("equipLvUp res_pkt is {}".format(res_pkt))
            if res_pkt.get("err") != GameErrIds.SUCCESS:
                break
        return res_pkt

    def equipWear(self, hero_id, equip_id):
        """
        给英雄穿戴装备
        @param hero_id:
        @param equip_id:
        @return:
        """
        castle_lv = self.client.sync_data.get_building_info(100)
        self.client.LogDbg("castle_lv is {}".format(castle_lv))
        # if castle_lv >= 12:
        sproto_name = "equipWear"
        msg = {
            "heroId": hero_id,
            "id": equip_id

        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                        ignoreErrs=[])
        self.client.LogDbg("equipWear res_pkt is {}".format(res_pkt))
        return res_pkt

    def get_backpack_item(self):
        self.equip_item_list = []  # 装备列表
        item_info_list = self.client.sync_data.item.values()
        for item_info in item_info_list:
            if item_info.get("equip"):
                self.equip_item_list.append(item_info)
        # self.client.LogDbg("equip_item_list is {}".format(self.equip_item_list))

    def get_item_type(self, item_id):
        """
        获取物品的类型
        @param item_id: 物品ID
        @return: 物品大类,物品小类
        """
        # self.client.LogDbg("item_id is {}".format(item_id))
        item_info = self.table_item.get(item_id)
        if item_info:
            item_type = self.table_item.get(item_id).itemType
            item_sub_type = self.table_item.get(item_id).itemSubType
            if not item_sub_type:
                item_sub_type = 0
            # self.client.LogDbg("item_id is {} item_type is {}, item_sub_type is {}".format(item_id, item_type, item_sub_type))
            return item_type, item_sub_type
        else:
            return -1, -1

    def get_all_type_item_info(self):
        self.new_item_dict = {}
        item_info_list = self.client.sync_data.item.values()
        # self.client.LogDbg("item_info_list is {}".format(item_info_list))
        for item_info in item_info_list:
            item_id = item_info.get("itemCfgId")
            item_type, item_sub_type = self.get_item_type(item_id)
            if item_type != -1:
                dict_key = (item_type, item_sub_type)
                if dict_key not in self.new_item_dict:
                    self.new_item_dict[dict_key] = []
                self.new_item_dict[dict_key].append(item_info)
        # self.client.LogDbg("new_item_dict is {}".format(self.new_item_dict))

    def get_item_by_type(self, connect_type=(2, 1), get_new_item=False):
        """
        获取某一个类别的物品(2, 1)其中2为物品的itemType， 1为物品的itemSubType
        @param connect_type: 物品类型
        @param get_new_item: 是否获取最新
        @return:
        """
        if get_new_item:
            self.get_all_type_item_info()
        # self.client.LogDbg("connect_type is {}".format(connect_type))
        # self.client.LogDbg("new_item_dict is {}".format(self.new_item_dict))
        item_type_info = self.new_item_dict.get(connect_type)
        # self.client.LogDbg("item_type_info is {}".format(item_type_info))
        return item_type_info

    def get_item_count(self, item_id):
        """
        获取某个item的数量
        @param item_id: 物品ID
        @return: 数量
        """
        all_item_count = 0
        item_type_info = self.get_item_by_type()
        if item_type_info:
            for item_info in item_type_info:
                if item_info.get("itemCfgId") == item_id:
                    item_count = item_info.get("num")
                    all_item_count += item_count
            self.client.LogDbg("all_item_count is {}".format(all_item_count))
        return all_item_count

    def get_equip_item(self):
        """
        获取各个部位不同英雄的装备
        """
        self.equip_hero_item = {}   # 获取各个部位不同英雄的装备
        item_type_41 = self.get_item_by_type((4, 1), get_new_item=True)
        item_type_42 = self.get_item_by_type((4, 2), get_new_item=True)
        item_type_43 = self.get_item_by_type((4, 3), get_new_item=True)
        item_type_44 = self.get_item_by_type((4, 4), get_new_item=True)
        item_type_82 = self.get_item_by_type((8, 2), get_new_item=True)
        self.equip_item_41 = {}  # 装备头盔
        self.equip_item_42 = {}  # 装备盔甲
        self.equip_item_43 = {}  # 装备武器
        self.equip_item_44 = {}  # 装备鞋子
        self.equip_item_slot_41 = {}  # 已装备头盔
        self.equip_item_slot_42 = {}  # 已装备盔甲
        self.equip_item_slot_43 = {}  # 已装备武器
        self.equip_item_slot_44 = {}  # 已装备鞋子

        self.client.LogDbg("***** self.equip_hero_item is {}".format(self.equip_hero_item))
        for item_info in item_type_41 or []:
            # self.client.LogDbg("item_info is {}".format(item_info))
            item_id = item_info.get("id")
            item_cfg_id = item_info.get("itemCfgId")
            item_equip_type = int(str(item_cfg_id)[-3])
            equip_lv = int(str(item_cfg_id)[-4])
            # self.client.LogDbg("item_id is {}, item_cfg_id is {}, item_equip_type is {}, equip_lv is {}".format(item_id, item_cfg_id, item_equip_type, equip_lv))
            if item_equip_type not in self.equip_item_41:
                self.equip_item_41[item_equip_type] = []
            if item_equip_type not in self.equip_item_slot_41:
                self.equip_item_slot_41[item_equip_type] = []
            slot = item_info.get("slot")
            # self.client.LogDbg("slot is {}".format(slot))
            # self.client.LogDbg("item_info is {}".format(item_info))
            if not slot:
                if item_info not in self.equip_item_41[item_equip_type] and equip_lv >= 4:                    
                    self.client.LogDbg("Add item_info to equip_item_41, item_info is {}".format(item_info))
                    self.equip_item_41[item_equip_type].append(item_info)
                if item_id not in self.cost_equip_list and equip_lv < 4:
                    self.cost_equip_list.append(item_id)
            else:
                hero_id = int(slot / 100)
                if hero_id not in self.equip_hero_item:
                    self.equip_hero_item[hero_id] = []
                if item_id not in self.equip_hero_item[hero_id]:
                    self.equip_hero_item[hero_id].append(item_id)
                item_slot = (item_id, slot)
                if item_slot not in self.equip_item_slot_41[item_equip_type]:
                    self.equip_item_slot_41[item_equip_type].append(item_slot)
        for item_info in item_type_42 or []:
            # self.client.LogDbg("item_type_42 item_info is {}".format(item_info))
            item_id = item_info.get("id")
            item_cfg_id = item_info.get("itemCfgId")
            item_equip_type = int(str(item_cfg_id)[-3])
            equip_lv = int(str(item_cfg_id)[-4])
            if item_equip_type not in self.equip_item_42:
                self.equip_item_42[item_equip_type] = []
            if item_equip_type not in self.equip_item_slot_42:
                self.equip_item_slot_42[item_equip_type] = []
            slot = item_info.get("slot")
            if not slot:
                if item_info not in self.equip_item_42[item_equip_type] and equip_lv >= 4:
                    self.equip_item_42[item_equip_type].append(item_info)
                if item_id not in self.cost_equip_list and equip_lv < 4:
                    self.cost_equip_list.append(item_id)
            else:
                hero_id = int(slot/100)
                if hero_id not in self.equip_hero_item:
                    self.equip_hero_item[hero_id] = []
                if item_id not in self.equip_hero_item[hero_id]:
                    self.equip_hero_item[hero_id].append(item_id)
                # self.client.LogDbg("hero_id is {}".format(hero_id))
                item_slot = (item_id, slot)
                if item_slot not in self.equip_item_slot_42[item_equip_type]:
                    self.equip_item_slot_42[item_equip_type].append((item_id, slot))
        for item_info in item_type_43 or []:
            # self.client.LogDbg("item_type_43 item_info is {}".format(item_info))
            item_id = item_info.get("id")
            item_cfg_id = item_info.get("itemCfgId")
            item_equip_type = int(str(item_cfg_id)[-3])
            equip_lv = int(str(item_cfg_id)[-4])
            if item_equip_type not in self.equip_item_43:
                self.equip_item_43[item_equip_type] = []
            if item_equip_type not in self.equip_item_slot_43:
                self.equip_item_slot_43[item_equip_type] = []
            slot = item_info.get("slot")
            if not slot:
                if item_info not in self.equip_item_43[item_equip_type] and equip_lv >= 4:
                    self.equip_item_43[item_equip_type].append(item_info)
                if item_id not in self.cost_equip_list and equip_lv < 4:
                    self.cost_equip_list.append(item_id)
            else:
                hero_id = int(slot / 100)
                if hero_id not in self.equip_hero_item:
                    self.equip_hero_item[hero_id] = []
                if item_id not in self.equip_hero_item[hero_id]:
                    self.equip_hero_item[hero_id].append(item_id)
                item_slot = (item_id, slot)
                if item_slot not in self.equip_item_slot_43[item_equip_type]:
                    self.equip_item_slot_43[item_equip_type].append((item_id, slot))
        for item_info in item_type_44 or []:
            # self.client.LogDbg("item_type_44 item_info is {}".format(item_info))
            item_id = item_info.get("id")
            item_cfg_id = item_info.get("itemCfgId")
            item_equip_type = int(str(item_cfg_id)[-3])
            equip_lv = int(str(item_cfg_id)[-4])
            if item_equip_type not in self.equip_item_44:
                self.equip_item_44[item_equip_type] = []
            if item_equip_type not in self.equip_item_slot_44:
                self.equip_item_slot_44[item_equip_type] = []
            slot = item_info.get("slot")
            if not slot:
                if item_info not in self.equip_item_44[item_equip_type] and equip_lv >= 4:
                    self.equip_item_44[item_equip_type].append(item_info)
                if item_id not in self.cost_equip_list and equip_lv < 4:
                    self.cost_equip_list.append(item_id)
            else:
                hero_id = int(slot / 100)
                if hero_id not in self.equip_hero_item:
                    self.equip_hero_item[hero_id] = []
                if item_id not in self.equip_hero_item[hero_id]:
                    self.equip_hero_item[hero_id].append(item_id)
                item_slot = (item_id, slot)
                if item_slot not in self.equip_item_slot_44[item_equip_type]:
                    self.equip_item_slot_44[item_equip_type].append((item_id, slot))

        for item_info in item_type_82 or []:
            # item_id = item_info.get("id")
            item_cfg_id = item_info.get("itemCfgId")
            # item_equip_type = int(str(item_cfg_id)[-3])
            if item_cfg_id not in self.cost_item_list:
                self.cost_item_list.append(item_cfg_id)

        self.client.LogDbg("equip_item_41 is {}".format(self.equip_item_41))
        self.client.LogDbg("equip_item_42 is {}".format(self.equip_item_42))
        self.client.LogDbg("equip_item_43 is {}".format(self.equip_item_43))
        self.client.LogDbg("equip_item_44 is {}".format(self.equip_item_44))
        # self.client.LogDbg("equip_item_45 is {}".format(self.equip_item_45))
        self.client.LogDbg("equip_item_slot_41 is {}".format(self.equip_item_slot_41))
        self.client.LogDbg("equip_item_slot_42 is {}".format(self.equip_item_slot_42))
        self.client.LogDbg("equip_item_slot_43 is {}".format(self.equip_item_slot_43))
        self.client.LogDbg("equip_item_slot_44 is {}".format(self.equip_item_slot_44))
        self.client.LogDbg("equip_hero_item is {}".format(self.equip_hero_item))
        self.client.LogDbg("equip_cost_item_list is {}".format(self.cost_equip_list))
        self.client.LogDbg("cost_item_list is {}".format(self.cost_item_list))

    def get_hero_piece_item(self):
        """
        获取英雄碎片
        """
        item_type_32 = self.get_item_by_type((3, 2), get_new_item=True)
        if item_type_32 is not None:
            for item_info in item_type_32:
                item_cfg_id = item_info.get("itemCfgId")
                item_num = item_info.get("num")
                if item_cfg_id not in self.hero_piece_32:
                    self.hero_piece_32[item_cfg_id] = item_num
        self.client.LogDbg("self.hero_piece_32 is {}".format(self.hero_piece_32))

    def useItem(self, item_cfg_id, num):
        sproto_name = "useItem"
        msg = {
            "itemCfgId": item_cfg_id,
            "num": num
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[3, 3901])
        self.client.LogDbg("useItems res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def useItemPackage(self, item_cfg_id, inxex=1):
        """
        礼包使用
        """
        sproto_name = "useItem"
        msg = {
            "itemCfgId": item_cfg_id,  # 配置ID
            "num": 1,             # 使用数量
            "params": {
                "optionalAssetsParams": {  # 自选资产参数
                    "index": inxex            # 选择的选项索引
                }
            }
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[3, 3901])
        self.client.LogDbg("useItems res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def get_build_item_count(self):
        self.client.LogDbg("Run in get_build_item_count")
        build_item_list = [591501, 591502, 591503, 591504, 591505, 591506, 591507, 591508, 591509, 591510, 591511, 591512, 591513, 591514]
        item_type_info = self.get_item_by_type((99, 1), get_new_item=True)
        radar_build_item_list = []
        if item_type_info:
            for item_info in item_type_info:
                if item_info.get("itemCfgId") in build_item_list:
                    item_count = item_info.get("num")
                    radar_build_item_list.append(item_info.get("itemCfgId") )
        self.client.LogDbg("radar_build_item_list is {}".format(radar_build_item_list))
        return radar_build_item_list










