#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   technology_task.py
'''
from localData.errDef import GameErrIds
import random
import time
from modules.common.Types import Tables
from .technology_def import *


class TechnologyTask():
    _shared_table_technology = None

    def __init__(self, client):
        self.client = client

        self.set_global_spro = False    # 设置全局推送接收
        # self.technology_init = False    # 科技表表初始化
        self.table_technology = self.get_shared_technology()  # 科技表
        self.max_develop_id = 3046      # 最大发展科技ID
        self.max_army_id = 1088         # 军事科技最大科技ID
        self.max_farm_id = 2052         # 经济科技最大科技ID
        # self.max_develop_tech = None    # 发展科技最大科技ID
        self.max_army_tech = None        # 军事科技最大科技ID
        self.max_farm_tech = None       # 经济科技最大科技ID

        self.technology_info = {}   # 科技信息
        self.upgrade_item_1 = 130001
        self.upgrade_item_2 = 130002
        self.upgrade_item_max = 130008
        self.upgrade_item_count_1 = 2
        self.upgrade_item_count_2 = 1

    def set_tech_global_sync(self):
        if not self.set_global_spro:
            if "syncPlayerInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPlayerInfo")
                if "technology" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("technology")
                if "allianceTechnology" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("allianceTechnology")
            elif "technology" not in self.client.global_sync_key_list:
                self.client.global_sync_key_list.append("technology")
            elif "allianceTechnology" not in self.client.global_sync_key_list:
                self.client.global_sync_key_list.append("allianceTechnology")
        self.set_global_spro = True

    @classmethod
    def get_shared_technology(cls):
        """
        初始化build_lv
        @return:
        """
        if cls._shared_table_technology is None:
            cls._shared_table_technology = Tables.get_shared_table_technology_lv()
        return cls._shared_table_technology

    def get_tech_pre_condition(self, tech_id, lv):
        """
        获取科技升级的前置条件
        @param tech_id:
        @param lv:
        @return:
        """
        # target_table = Tables()
        # tb_tech_lv = target_table.TbTechnologyLv
        # print("tb_tech_lv is {}".format(tb_tech_lv))
        self.client.LogDbg("tech_id is {}, lv is {}".format(tech_id, lv))
        pre_conditions = self.table_technology.get(tech_id, lv).preConditions
        self.client.LogDbg("pre_conditions is {}".format(pre_conditions))
        # 前置条件有两种，一种是科技自己的前置条件，一种的建筑前置条件
        pre_condition_list = [(condition_data.conditionTypeData.data[0], condition_data.compareData.data[0]) for
                              condition_data in pre_conditions if condition_data.conditionTypeData.conditionType == 9]
        pre_condition_build = [(condition_data.conditionTypeData.data[0], condition_data.compareData.data[0]) for
                              condition_data in pre_conditions if condition_data.conditionTypeData.conditionType == 3]
        self.client.LogDbg("pre_condition_list is {}".format(pre_condition_list))
        return pre_condition_list, pre_condition_build

    def GetTechnologyLevel(self, tech_id):
        """
        获取对应科技id的等级
        :param tech_id:要研究的科技Id
        :return:对应的科技等级
        """
        # self.client.sync_data.get_tech_info(req_new=True)
        tech_lv = self.client.sync_data.get_tech_lv(tech_id)
        return tech_lv

    def IsResearchedTechnology(self, tech_id, tech_lv):
        """
        根据已研究的科技ID，判断本次要研究的科技是否已完成
        :param tech_id: 科技ID
        :param tech_lv: 科技等级
        :return: 如果已经研究好，直接返回
        """
        current_tech_level = self.GetTechnologyLevel(tech_id)
        self.client.LogDbg("current_tech_level is {}, tech_lv is {}".format(current_tech_level, tech_lv))
        if current_tech_level is not None:
            # 当技术等级不为 None 时，进行比较操作
            is_researched = current_tech_level >= tech_lv
            return is_researched
        else:
            # 处理技术等级为 None 的情况
            self.client.LogDbg("Technology level for tech_id {} is None.".format(tech_id))
            return False

    def upgradeTechnology(self, tech_id=3001, tech_lv=1, is_fast=True, req_new=False, sync_pro=None, sync_key=None, cur_lv=None):
        """
        升级科技
        :param tech_id:科技ID
        :param is_fast:是否加速
        """
        self.set_tech_global_sync()
        str_upgrade_item_1 = str(self.upgrade_item_1)
        str_upgrade_item_2 = str(self.upgrade_item_2)
        self.client.LogDbg("tech_id is {}, tech_lv is {}".format(tech_id, tech_lv))
        sproto_name = "upgradeTechnology"
        msg = {
                "id": tech_id,
                "immediately": is_fast,
                "resExchanges": {
                    str_upgrade_item_1: {
                        "key": self.upgrade_item_1,
                        "value": self.upgrade_item_count_1},
                    str_upgrade_item_2: {
                        "key": self.upgrade_item_2,
                        "value": self.upgrade_item_count_2}
                }
            }
        if not is_fast:
            del msg["immediately"]
            del msg["resExchanges"]
        # if not cur_lv:
        #     # nex_lv = cur_lv + 1
        #     cur_lv = 1
        # else:
        cur_lv = tech_lv
        item_counts = self.set_update_item_count(tech_id, cur_lv)
        self.client.LogDbg("In set_update_item_count, msg is {}".format(msg))
        for item_type, count in item_counts.items():
            msg["resExchanges"][str(item_type)] = {
                "key": item_type,
                "value": count
            }
        self.client.LogDbg("In set_update_item_count, msg is {}".format(msg))
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, sync_pro=sync_pro, sync_key=sync_key, ignoreErrs=[3, 1601, 19, 8, 24])
            # 3, 1102, 1103, 1108, 19, 8, 24])
        self.client.LogDbg("upgrade_city res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        if res_pkt.get("err") == GameErrIds.SUCCESS:
            self.client.LogDbg("upgrade_city success")
        elif res_pkt.get("err") == GameErrIds.STATUS_ERROR:
            self.client.LogDbg("Upgrade STATUS_ERROR")
        elif res_pkt.get("err") == GameErrIds.NUM_NOT_ENOUGH:
            if self.upgrade_item_2 < self.upgrade_item_max:
                self.upgrade_item_1 += 1
                self.upgrade_item_2 += 1
            else:
                self.upgrade_item_count_1 += 1
                self.upgrade_item_count_2 += 1
            return self.upgradeTechnology(tech_id=tech_id, is_fast=is_fast, req_new=req_new, sync_pro=sync_pro, sync_key=sync_key)
        elif res_pkt.get("err") == GameErrIds.TECHNOLOGY_PRECOND:
            self.client.LogDbg("TECHNOLOGY_PRECOND *****")
            if not cur_lv:
                cur_lv = 1
            return self.ResearchTech(tech_id, cur_lv)

        return self._LoopResearchTechnology(techId=tech_id, techLevel=tech_lv)

    def set_update_item_count(self, tech_id, tech_lv):
        """
        设置升级使用的物品数量
        @param tech_id: 科技ID
        @param tech_lv: 技能等级
        @return: 物品数量
        """
        total_seconds = self.table_technology.get(tech_id, tech_lv).upgradeTime
        self.client.LogDbg("total_seconds is {}".format(total_seconds))
        item_duration = {
            130008: 86400,
            130007: 28800,
            130006: 10800,
            130005: 3600,
            130004: 1800,
            130003: 900,
            130002: 300,
            130001: 60,
        }
        item_counts = {}
        for item_type, duration in item_duration.items():
            count = total_seconds // duration
            total_seconds -= count * duration
            if count > 0:
                item_counts[item_type] = count
                # print("total_seconds is {}, item_counts is {}".format(total_seconds, item_counts))
        if total_seconds > 0:
            count = count + 1
            item_counts[item_type] = count
        # print("item_counts is {}".format(item_counts))
        return item_counts

    def _LoopResearchTechnology(self, techId, techLevel):
        """
        循环研究科技
        :param techId:传入科技ID
        :param techLevel: 科技等级
        :return: 返回是否研究结果
        """
        ret = {'isSuccessed': False}

        # region 如果已经研究好，直接返回
        # self.LogDbg("*** research techId {}, techLevel{}".format(techId, techLevel))
        if self.IsResearchedTechnology(techId, techLevel):
            ret['isSuccessed'] = True
            ret['techId'] = techId
            ret['techLevel'] = self.GetTechnologyLevel(techId)
            self.client.LogDbg("*** research techId {}, techLevel {} isSuccessed".format(techId, techLevel))
            return ret
        # endregion
        # region前置科技依赖
        self.client.LogDbg("Run here 111")
        techPreConds, build_pre = self.get_tech_pre_condition(techId, techLevel)
        self.client.LogDbg("build_pre is {}".format(build_pre))
        if build_pre:
            build_id = build_pre[0][0]
            build_lv = build_pre[0][1]
            cur_lv = self.client.sync_data.get_building_info(build_id)
            if build_lv > cur_lv:
                self.client.city_task.BuildBuilding(build_id, build_lv, is_fast=True)
        # techPreConds = self.table_technology.get(techId, techLevel).preConditions
        self.client.LogDbg("~~~~~~~~~~~~~~~~~~~~techpreconds{}".format(techPreConds))
        for preCond in techPreConds:
            self.client.LogDbg("This is techprecond ~~~~~~~~~~~~{}".format(preCond))
            preTechId, preTechLevel = preCond[0], preCond[1]
            self.client.LogDbg("preTechId:{}, preTechLevel:{}".format(preTechId, preTechLevel))
            preTechResearchRet = self._LoopResearchTechnology(preCond[0], preCond[1])
            self.client.LogDbg("preTechResearchRet is {}".format(preTechResearchRet))
            # if not preTechResearchRet['isSuccessed']:
            #     self.client.LogDbg("preTechResearchRet is {}".format(preTechResearchRet))
        return self.upgradeTechnology(tech_id=techId, tech_lv=techLevel)

    # region外部调用的可直接将指定科技升到指定等级的方法
    def ResearchTech(self, techId, techLv=1):
        # return
        if not self.set_global_spro:
            if "syncPlayerInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPlayerInfo")
                self.client.global_sync_key_list.append("technology")

        self.client.LogDbg("Try to reseach Technology:{} to {}".format(techId, techLv))
        if not techId:
            # self.get_max_tech_id()
            # tech_list = []
            # if self.max_army_tech + 1 < self.max_army_id:
            #     tech_list.append(self.max_army_tech + 1)
            # if self.max_develop_tech + 1 < self.max_develop_id:
            #     tech_list.append(self.max_develop_tech + 1)
            # if self.max_farm_tech + 1 < self.max_farm_id:
            #     tech_list.append(self.max_farm_tech + 1)
            techId = self.get_next_tech_id()
        if techId:
            tech_max_lv = self.table_technology.get(techId, 1).lvMax
            # tech_max_lv = 1
            is_research = self.IsResearchedTechnology(techId, tech_max_lv)
            self.client.LogDbg("is research is {}".format(is_research))
            return self._LoopResearchTechnology(techId=techId, techLevel=tech_max_lv)
        else:
            self.client.LogDbg("techId is None ")

    def randomResearchTech(self):
        """
        随机研究
        @return:
        """
        # return
        random_type = random.randint(1, 2)
        tech_min, tech_max = TechTypeIdDic.get(random_type)
        random_tech_id = random.randint(tech_min, tech_max)
        self.client.LogDbg("random tech id is {}".format(random_tech_id))
        tech_lv = 1
        max_lv = self.table_technology.get(random_tech_id, tech_lv).lvMax
        self.ResearchTech(random_tech_id, max_lv)

    def get_max_tech_id(self):
        if self.client.sync_data.technology:
            for tech_id in self.client.sync_data.technology:
                # if str(tech_id).startswith("30"):
                #     if self.max_develop_tech is None or tech_id > self.max_develop_tech:
                #         self.max_develop_tech = tech_id
                if str(tech_id).startswith("10"):
                    if self.max_army_tech is None or tech_id > self.max_army_tech:
                        self.max_army_tech = tech_id
                elif str(tech_id).startswith("20"):
                    if self.max_farm_tech is None or tech_id > self.max_farm_tech:
                        self.max_farm_tech = tech_id
                else:
                    self.client.LogDbg("The tech id is {}".format(tech_id))

    def get_next_tech_id(self):
        self.get_max_tech_id()
        tech_id = 0
        tech_list = []
        if self.max_army_tech + 1 < self.max_army_id:
            tech_list.append(self.max_army_tech + 1)
        # if self.max_develop_tech + 1 < self.max_develop_id:
        #     tech_list.append(self.max_develop_tech + 1)
        if self.max_farm_tech + 1 < self.max_farm_id:
            tech_list.append(self.max_farm_tech + 1)
        if tech_list:
            tech_id = random.choice(tech_list)
        return tech_id

    def tech_troop_queue(self):
        """
        研究行军队列
        """
        tech_id = random.choice(TroopQueueTechId)
        self.ResearchTech(tech_id)




