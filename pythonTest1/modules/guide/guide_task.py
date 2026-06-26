#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   guide_task.py
'''
from localData.errDef import GameErrIds
import random
import time
import json
from .condition_type import *
from modules.common.Types import Tables


class GuideTask():
    _shared_table_guide = None
    _shared_table_guide_step = None

    def __init__(self, client):
        self.client = client

        self.table_guide = self.get_shared_guide()  # 引导
        self.table_guide_step = self.get_shared_guide_step()    # 子引导
        self.city_info = {}     # 内城建筑信息
        self.build_list = []
        self.castle_lv = 0     # 城堡等級

        self.guide_step_dic = {}    # 引导字典
        self.guide_to_do = 0   # 去做的引导
        self.guide_step_id_list = []
        self.all_guide_id_list = []
        self.guide_finish = False   # 引导完成

        self.set_global_spro = False

    def set_guide_global_sync(self):
        if not self.set_global_spro:
            if "syncPlayerInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPlayerInfo")
                self.client.global_sync_key_list.append("guideData")
            else:
                if "guideData" not in self.client.global_sync_pro_list:
                    self.client.global_sync_key_list.append("guideData")
        self.set_global_spro = True

    @classmethod
    def get_shared_guide(cls):
        """
        初始化 guide
        @return:
        """
        if cls._shared_table_guide is None:
            cls._shared_table_guide = Tables.get_shared_table_guide()
        return cls._shared_table_guide

    @classmethod
    def get_shared_guide_step(cls):
        """
        初始化 guide_step
        @return:
        """
        if cls._shared_table_guide_step is None:
            cls._shared_table_guide_step = Tables.get_shared_table_guide_step()
        return cls._shared_table_guide_step

    def setGuideData(self, guide_id=10101, state=0, step_id=0):
        sproto_name = "setGuideData"
        msg = {
            "guideId": guide_id,  # 引导ID
            "state": state,
            "version": 10001,
            "stepId": step_id
        }
        if not step_id:
            del msg["stepId"]
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[GameErrIds.TASK_NOT_AWARD,
                                                                   GameErrIds.TASK_NOT_EXIT,
                                                                   GameErrIds.CFG_ID_ERROR,
                                                                   ])
        self.client.LogDbg("setGuideData res_pkt is {}".format(res_pkt))

    def get_guide_info(self, guide_id):
        """
        获取 引导信息
        @param guide_id: 引导ID
        @return: 引导信息
        """
        guide_info = self.table_guide.get(guide_id)
        self.client.LogDbg("guide_info is {}".format(guide_info))
        return guide_info

    def get_guide_step_info(self, guide_id):
        """
        获取 引导信息
        @param guide_id: 引导ID
        @return: 引导信息
        """
        guide_info = self.table_guide_step.get(guide_id)
        self.client.LogDbg("guide_info is {}".format(guide_info))
        return guide_info

    def get_guide_condition_check(self, guide_id):
        """
        获取引导开始条件
        @param guide_id: 引导ID
        @return: 包含conditionType和data值的列表
        """
        guide_data = self.table_guide.get(guide_id)

        if guide_data:
            star_conditions = guide_data.startCondition
            self.client.LogDbg("star_conditions is {}".format(star_conditions))
            complete_conditions = guide_data.completeCondition
            star_conditions = self.table_guide.get(guide_id).startCondition
            star_condition_list = []
            star_compare_data = []
            complete_condition_list = []
            complete_compare_data = []
            if star_conditions:
                for cond in star_conditions:
                    self.client.LogDbg("cond is {}".format(cond))
                    condition_type = cond.conditionTypeData.conditionType
                    condition_data = cond.conditionTypeData.data[0]
                    compare_type = cond.compareData.compareType
                    compare_data = cond.compareData.data[0]
                    star_condition_list.append(condition_type)
                    star_condition_list.append(condition_data)
                    star_compare_data.append(compare_type)
                    star_compare_data.append(compare_data)
            if complete_conditions:
                for cond in complete_conditions:
                    self.client.LogDbg("cond is {}".format(cond))
                    condition_type = cond.conditionTypeData.conditionType
                    condition_data = cond.conditionTypeData.data[0]
                    complete_condition_list.append(condition_type)
                    complete_condition_list.append(condition_data)
                    compare_type = cond.compareData.compareType
                    compare_data = cond.compareData.data[0]
                    complete_compare_data.append(compare_type)
                    complete_compare_data.append(compare_data)
            self.client.LogDbg("star_condition_list is {}".format(star_condition_list))
            self.client.LogDbg("star_compare_data is {}".format(star_compare_data))
            self.client.LogDbg("complete_condition_list is {}".format(complete_condition_list))
            self.client.LogDbg("complete_compare_data is {}".format(complete_compare_data))
            return (star_condition_list, star_compare_data), (complete_condition_list, complete_compare_data)
        else:
            # 处理找不到指定引导ID时的情况
            self.client.LogDbg("Guide with ID {} not found".format(guide_id))
            return None

    def check_guide_state(self):
        self.client.LogDbg("Run in check_guide_state")
        if not self.guide_finish:
            self.get_all_guide_id()
            self.client.LogDbg("all guideData is {}".format(self.client.sync_data.guideData))
            self.get_guide_to_do()
            self.client.LogDbg("self.guide_to_do is {}".format(self.guide_to_do))
            if self.guide_to_do:
                self.setGuideData(guide_id=self.guide_to_do, state=0)
                if self.guide_step_id_list:
                    for guide_step_id in self.guide_step_id_list:
                        self.setGuideData(guide_id=self.guide_to_do, step_id=guide_step_id)
                self.setGuideData(guide_id=self.guide_to_do, state=1)
                self.client.LogDbg("all guideData is {}".format(self.client.sync_data.guideData))
            else:
                self.guide_finish = True
        else:
            self.client.LogDbg("guide_finish @@@")
            
    def do_all_guide(self):
        while not self.guide_finish:
            self.get_all_guide_id()
            self.client.LogDbg("all guideData is {}".format(self.client.sync_data.guideData))
            self.get_guide_to_do()
            self.client.LogDbg("self.guide_to_do is {}".format(self.guide_to_do))
            if self.guide_to_do:
                self.setGuideData(guide_id=self.guide_to_do, state=0)
                if self.guide_step_id_list:
                    for guide_step_id in self.guide_step_id_list:
                        self.setGuideData(guide_id=self.guide_to_do, step_id=guide_step_id)
                self.setGuideData(guide_id=self.guide_to_do, state=1)
                self.client.LogDbg("all guideData is {}".format(self.client.sync_data.guideData))
            else:
                self.guide_finish = True
        self.client.LogDbg("guide_finish @@@")

        # if not self.client.sync_data.guideData:
        #     # 刚进入游戏，完成首个新手引导
        #     # 引导 10101
        #     self.setGuideData(guide_id=10100, state=0)
        # else:
        #     if self.guide_step_id_list:
        #         for guide_step_id in self.guide_step_id_list:
        #             self.setGuideData(guide_id=self.guide_to_do, step_id=guide_step_id)
        #         self.setGuideData(guide_id=self.guide_to_do, state=1)

    def check_start_condition(self, start_type, start_data):
        self.client.LogDbg("Run in check_start_condition")
        start_guide = False
        start_type_str = ConditionType.get(start_type)
        if start_type_str == "Guide":
            guide_state = self.check_guide_state(start_data)
            if guide_state:
                start_guide = True
        self.client.LogDbg("start_guide is {}".format(start_guide))
        return start_guide

    def check_guide_not_complete(self):
        """
        检测未完成的任务
        @return: 任务信息及任务ID
        """
        json_data = self.client.sync_data.guideData
        result = {}
        guide_id = 0
        for key, value in json_data.items():
            if 'state' in value and value['state'] == 0:
                result[key] = value
                guide_id = key
        self.client.LogDbg("result is {}, type is {}".format(result, type(result)))
        temp_result = json.dumps(result, indent=4)
        self.client.LogDbg("temp_result is {}, type is {}".format(temp_result, type(temp_result)))

        return result, guide_id

    def complete_guide(self):
        guide_info, guide_id = self.check_guide_not_complete()
        complete_status = False
        if guide_info:
            star_info, complete_info = self.get_guide_condition_check(guide_id)
            complete_condition_list, complete_compare_data = complete_info
            condition_type = complete_condition_list[0]
            condition_data = complete_condition_list[1]
            compare_type = complete_compare_data[0]
            compare_data = complete_compare_data[1]
            self.client.LogDbg("complete_compare_data is {}".format(complete_compare_data))
            self.client.LogDbg("complete_condition_list is {}".format(complete_condition_list))
            if ConditionType.get(condition_type) == "TaskComplete":
                task_status = self.client.task_task.get_task_state(condition_data)
                self.client.LogDbg("task_status is {}".format(task_status))
                if compare_type == 1:
                    if task_status < compare_data:
                        self.client.task_task.do_all_task(4)
                    else:
                        complete_status = True
                elif compare_type == 2:
                    if task_status < compare_data:
                        self.client.task_task.do_all_task(4)
                    elif task_status == compare_data:
                        complete_status = True

        if complete_status:
            self.setGuideData(guide_id, state=1)

    def complete_sub_guide(self):
        guide_info, guide_id = self.check_guide_not_complete()
        complete_status = False

    def find_guide_step_info(self, guide_id):
        sub_step = []
        guide_data_list = self.table_guide_step.getDataList()
        for item in guide_data_list:
            if item.id == guide_id:
                sub_step.append(item.stepid)
        self.client.LogDbg("sub_ids is {}, type is {}".format(sub_step, type(sub_step)))
        return sub_step

    def get_all_guide_id(self):
        """
        获取所有引导ID
        """
        self.client.LogDbg("Run here get_all_guide_id")
        next_guide_list = [10100]
        next_guide_id = self.table_guide.get(10100).nextID
        guide_step_data = self.table_guide_step.getDataList()
        guide_step_dic = {}
        for guide_step_info in guide_step_data:
            # self.client.LogDbg("guide_step_info is {}, type is {}".format(guide_step_info, type(guide_step_info)))
            guide_id = guide_step_info.id
            guide_step_id = guide_step_info.stepid
            if not guide_step_dic.get(guide_id):
                guide_step_dic[guide_id] = [guide_step_id]
            else:
                guide_step_dic[guide_id].append(guide_step_id)
            # if guide_id not in self.all_guide_id_list:
            #     self.all_guide_id_list.append(guide_id)

            # self.client.LogDbg("guide_id is {}， guide_step_id is {}".format(guide_id, guide_step_id))
        self.guide_step_dic = guide_step_dic
        self.client.LogDbg("guide_step_dic is {}".format(guide_step_dic))
        while next_guide_id:
            next_guide_list.append(next_guide_id)
            next_guide_id = self.table_guide.get(next_guide_id).nextID
            # self.client.LogDbg("next_guide_id is {}".format(next_guide_id))
        self.all_guide_id_list = next_guide_list
        self.client.LogDbg("next_guide_list is {}".format(next_guide_list))

    def get_guide_to_do(self):
        guide_to_do = []
        guide_finish_list = []
        guide_flag = False
        self.guide_to_do = 0
        self.guide_step_id_list = []
        if self.client.sync_data.guideData:
            for guide_id, guide_data in self.client.sync_data.guideData.items():
                if guide_data.get("state") == 0:
                    guide_to_do.append(guide_id)
                    guide_flag = True
                else:
                    guide_finish_list.append(guide_id)
            if guide_flag:
                guide_to_do_id = guide_to_do[0]
                self.guide_to_do = guide_to_do_id
            else:
                all_guide_list = self.all_guide_id_list
                self.client.LogDbg("all_guide_list is {}".format(all_guide_list))
                for guide_id in guide_finish_list:
                    # self.client.LogDbg("guide_id is {}".format(guide_id))
                    if guide_id in all_guide_list:
                        all_guide_list.remove(guide_id)
                self.client.LogDbg("guide left to do is {}".format(all_guide_list))
                if all_guide_list:
                    self.guide_to_do = all_guide_list[0]
            self.guide_step_id_list = self.guide_step_dic.get(self.guide_to_do)
        else:
            self.guide_to_do = 10100
            self.guide_step_id_list = self.guide_step_dic.get(self.guide_to_do)
            self.client.city_task.build_build(build_id=100)
        self.client.LogDbg("guide_to_do is {}".format(self.guide_to_do))
        self.client.LogDbg("guide_step_id_list is {}".format(self.guide_step_id_list))





