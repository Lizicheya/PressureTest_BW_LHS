# -*- coding: utf-8 -*-
"""
@file   task_task.py
@brief:

"""
import random

from localData.errDef import GameErrIds
import json
import time
from time import sleep
from modules.common.Types import get_detail_task_info
from modules.common.Types import Tables
from .task_def import *


class TaskTask():
    """任务模块"""
    _shared_table_task = None

    def __init__(self, client):
        self.client = client

        self.table_task = self.get_shared_task()
        self.task_init = False      # 任务表初始化
        # self.table_task = None      # 任务表
        self.is_fast = True         # 做任务是否加速
        self.set_global_spro = False    # 全局推送
        self.all_task_info = {}     # 所有任务

        self.set_day_task_time = False  # 设置日常任务时间
        self.day_task_doing_list = []   # 正在做的日常任务

        self.task_to_do_main = []        # 主线可做任务 awardTask  1
        self.task_to_do_branch = []        # 支线可做任务 awardTask 2
        self.task_to_do_day = []      # 每日可做任务 awardTask 3
        self.task_to_do_chapter = []       # 章节可做任务 awardTask 4
        self.task_to_do_alliance_novice = []       # 联盟新手任务 awardTask 5
        self.task_to_do_radar_level = []        # 雷达可做任务    getRadarReward6
        self.task_to_do_achievement = []      # 成就可做任务 awardTask 7
        self.task_to_do_player_mile_stone = []      # 里程碑可做任务 awardMileStone 8
        self.task_to_do_alliance_player = []       # 联盟个人任务 awardTask 9
        self.task_to_do_activity_comp = []         # 活动任务类型  21
        self.task_to_do_alliance_day = []        # 联盟每日任务 501 awardAllianceCycleTask
        self.task_to_do_alliance_week = []        # 联盟每周任务 502 awardAllianceCycleTask
        self.task_to_do_alliance_mileStone = []        # 联盟里程碑任务 503 awardMileStone
        self.task_to_do_alliance_course = []        # 联盟历程任务 504 awardAllianceCycleTask
        self.task_to_do_mile_stone = []         # 里程碑任务 1000 awardMileStone

        self.common_task_to_award = []     # 通用可领奖任务    awardTask
        self.mile_stone_task_to_award = []  # 个人里程碑任务  awardMileStone
        self.radar_task_to_award = []   # 雷达领奖任务        getRadarReward
        self.alliance_cycle_task_to_award = []  # 联盟循环任务    awardAllianceCycleTask
        self.castle_uid = 100011        # 目标ID

        self.chapter_done_list = []         # 章节已完成列表
        self.do_chapter_one = False     # 是否完成第一章节

    def set_task_global_sync(self):
        self.client.LogDbg("set_task_global_sync")
        if not self.set_global_spro:
            if "syncPlayerInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPlayerInfo")
                if "city" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("city")
                if "task" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("task")
                if "item" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("item")
                if "attribute" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("attribute")
                if "cityPveData" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("cityPveData")
                if "hero" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("hero")
            else:
                if "city" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("city")
                if "task" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("task")
                if "item" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("item")
                if "attribute" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("attribute")
                if "cityPveData" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("cityPveData")
                if "hero" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("hero")

        self.set_global_spro = True

    def init_task_table_data(self):
        """
        初始化任务表
        """
        if not self.task_init:
            self.table_task = Tables().TbTask
            self.task_init = True

    @classmethod
    def get_shared_task(cls):
        """
        初始化build_lv
        @return:
        """
        if cls._shared_table_task is None:
            cls._shared_table_task = Tables.get_shared_table_task()
        return cls._shared_table_task

    def get_task_info(self, task_id):
        """
        获取任务信息
        @param task_id: 任务ID
        @return: 任务信息
        """
        # self.init_task_table_data()
        task_info = self.table_task.get(task_id)
        return task_info

    def get_task_type_by_id(self, task_id):
        # self.init_task_table_data()
        task_type = self.table_task.get(task_id)
        return task_type

    def get_task_state(self, task_id):
        task_status = 0
        self.client.LogDbg("task_id is {}".format(task_id))
        task_type = self.client.task_task.get_task_info(task_id).type
        self.client.LogDbg("task_type is {}".format(task_type))
        task_type_info = self.client.sync_data.task.get(task_type)    .get("tasks").get(task_id)
        if task_type_info:
            task_info = task_type_info.get("tasks").get(task_id)
            if task_info:
                task_status = task_info.get("status")
            self.client.LogDbg("task_info is {}".format(task_info))
        self.client.LogDbg("all task is {}".format(self.client.sync_data.task))
        return task_status

    def setClientStructIntInt(self):
        sproto_name = "setClientStructIntInt"
        msg = {
            "dataType": 1,  #
            "key": 12010
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[GameErrIds.TASK_NOT_AWARD,
                                                                   GameErrIds.TASK_NOT_EXIT,
                                                                   GameErrIds.CFG_ID_ERROR,
                                                                   ])
        self.client.LogDbg("setClientStructIntInt res_pkt is {}".format(res_pkt))

    def awardTask(self, task_id):
        """
        领取奖励
        @param task_id:
        @return:
        """
        sproto_name = "awardTask"
        msg = {
            "id": task_id,  # 任务 ID
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[GameErrIds.TASK_NOT_AWARD,
                                                                   GameErrIds.TASK_NOT_EXIT,
                                                                   GameErrIds.CFG_ID_ERROR,
                                                      ])
        self.client.LogDbg("awardTask res_pkt is {}".format(res_pkt))
        return res_pkt
    
    def getOnlineReward(self):
        """
        领取在线奖励
        @return:
        """
        sproto_name = "getOnlineReward"
        msg = {
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[GameErrIds.TASK_NOT_AWARD,
                                                                   GameErrIds.TASK_NOT_EXIT,
                                                                   GameErrIds.CFG_ID_ERROR,
                                                      ])
        self.client.LogDbg("getOnlineReward res_pkt is {}".format(res_pkt))

    def getRadarReward(self, task_id):
        """
        领取奖励
        @param task_id: task_id
        @param task_id: eventId
        @return:
        """
        sproto_name = "getRadarReward"
        msg = {
            "id": task_id,  # 任务 ID
            "eventId": task_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[GameErrIds.TASK_NOT_AWARD,
                                                                   GameErrIds.TASK_NOT_EXIT,
                                                                   GameErrIds.CFG_ID_ERROR,
                                                      ])
        self.client.LogDbg("getRadarReward res_pkt is {}".format(res_pkt))
        return res_pkt

    def awardMileStone(self, task_id):
        """
        领取里程碑奖励
        @param task_id:
        @return:
        """
        if task_id == 8001:
            cur_lv = self.client.sync_data.get_building_info(154)
            if not cur_lv:
                result = {"err": 31}
                return result
            # self.client.Stop_user()
        stone_id = task_id % 8000
        sproto_name = "awardMileStone"
        msg = {
            "id": stone_id,  # 任务 ID
            "type": 1,      # 里程碑类型
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[GameErrIds.TASK_NOT_AWARD,
                                                                   GameErrIds.TASK_NOT_EXIT,
                                                                   GameErrIds.CFG_ID_ERROR,
                                                      ])
        self.client.LogDbg("awardMileStone res_pkt is {}".format(res_pkt))
        return res_pkt

    def awardAllianceCycleTask(self, task_id, cycleType=1):
        """
        领取联盟循环任务奖励
        @param task_id:
        @param cycleType:任务类型，1每日 2每周
        @return:
        """
        sproto_name = "awardAllianceCycleTask"
        msg = {
            "taskId": task_id,  # 任务 ID
            "cycleType": cycleType
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[GameErrIds.TASK_NOT_AWARD,
                                                                   GameErrIds.TASK_NOT_EXIT,
                                                                   GameErrIds.CFG_ID_ERROR,
                                                      ])
        self.client.LogDbg("awardAllianceCycleTask res_pkt is {}".format(res_pkt))
        return res_pkt

    def awardSystem(self, award_id=600001, sync_pro=None, sync_key=None):
        sproto_name = "awardSystem"
        msg = {
            "systemType": award_id
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, sync_pro=sync_pro, sync_key=sync_key,
                                                       ignoreErrs=[GameErrIds.TASK_NOT_AWARD,
                                                                   GameErrIds.TASK_NOT_EXIT,
                                                                   GameErrIds.CFG_ID_ERROR,
                                                                   GameErrIds.CONDITION_NOT_MET,
                                                                   ])
        self.client.LogDbg("awardSystem res_pkt is {}".format(res_pkt))

    def getKingWarKingInfo(self):
        sproto_name = "getKingWarKingInfo"
        msg = {
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[GameErrIds.TASK_NOT_AWARD,
                                                                   GameErrIds.TASK_NOT_EXIT,
                                                                   GameErrIds.CFG_ID_ERROR,
                                                                   GameErrIds.CONDITION_NOT_MET,
                                                                   ])
        self.client.LogDbg("getKingWarKingInfo res_pkt is {}".format(res_pkt))

    def endWaterFail(self):
        sproto_name = "endWaterFail"
        msg = {
            "id": 1
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[GameErrIds.TASK_NOT_AWARD,
                                                                   GameErrIds.TASK_NOT_EXIT,
                                                                   GameErrIds.CFG_ID_ERROR,
                                                                   GameErrIds.CONDITION_NOT_MET,
                                                                   ])
        self.client.LogDbg("endWaterFail res_pkt is {}".format(res_pkt))

    def activeWater(self):
        sproto_name = "activeWater"
        msg = {
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[GameErrIds.TASK_NOT_AWARD,
                                                                   GameErrIds.TASK_NOT_EXIT,
                                                                   GameErrIds.CFG_ID_ERROR,
                                                                   GameErrIds.CONDITION_NOT_MET,
                                                                   ])
        self.client.LogDbg("activeWater res_pkt is {}".format(res_pkt))

    def getMileStoneList(self):
        sproto_name = "getMileStoneList"
        msg = {
            "type": 1
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[GameErrIds.TASK_NOT_AWARD,
                                                                   GameErrIds.TASK_NOT_EXIT,
                                                                   GameErrIds.CFG_ID_ERROR,
                                                                   GameErrIds.CONDITION_NOT_MET,
                                                                   ])
        # self.client.LogDbg("getMileStoneList res_pkt is {}".format(res_pkt))
        stone_list = res_pkt.get("result").get("list")
        return stone_list

    def getTaskChapterReward(self, chapter_id):
        """
        领取章节奖励
        @param chapter_id:
        """
        sproto_name = "getTaskChapterReward"
        msg = {
            "id": chapter_id,  # 任务 ID
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[GameErrIds.TASK_CHAPTER_REWARD_ALREADY_GET,
                                                                   GameErrIds.TASK_CHAPTER_TASK_NOT_FINISH,
                                                                   GameErrIds.TASK_DAY_CHAPTER_GET_REWARD_ID_ERROR
                                                                  ]
                                                       )
        self.client.LogDbg("getTaskChapterReward res_pkt is {}".format(res_pkt))

    def cheat_challenge_barrier(self):
        # if "syncPlayerInfo" not in self.client.global_sync_pro_list:
        #     self.client.global_sync_pro_list.append("syncPlayerInfo")
        #     self.client.global_sync_key_list.append("city")
        # 完成副本一
        # self.client.barrier_task.challenge_barrier(barrier_id=10001)
        # self.client.barrier_task.settle_barrier(barrier_id=10001)
        # 完成副本二
        self.client.barrier_task.challenge_barrier(barrier_id=10002)
        self.client.barrier_task.settle_barrier(barrier_id=10002)
        # 完成副本三
        self.client.barrier_task.challenge_barrier(barrier_id=10003)
        self.client.barrier_task.settle_barrier(barrier_id=10003)

        # self.client.barrier_task.challenge_barrier(barrier_id=1000301)
        # self.client.barrier_task.settle_barrier(barrier_id=1000301)
        # self.client.barrier_task.challenge_barrier(barrier_id=1000302)
        # self.client.barrier_task.settle_barrier(barrier_id=1000302)
        # self.client.barrier_task.challenge_barrier(barrier_id=1000303)
        # self.client.barrier_task.settle_barrier(barrier_id=1000303)
        # 完成副本四
        self.client.barrier_task.challenge_barrier(barrier_id=10004)
        self.client.barrier_task.settle_barrier(barrier_id=10004)

        # self.client.barrier_task.challenge_barrier(barrier_id=1000401)
        # self.client.barrier_task.settle_barrier(barrier_id=1000402)
        # 进入场景
        # self.client.scene_task.enterScene()
        #
        self.awardSystem()
        # setAoiPos
        self.client.scene_task.setAoiPos()

    def wait_for_complete(self, wait_time=1, unlock_city=False):
        if not self.is_fast:
            self.client.LogDbg("wait_for_complete, time is {}".format(wait_time))
            sleep(wait_time)
        else:
            if unlock_city:
                self.client.LogDbg("wait_for_complete, unlock_city time is {}".format(wait_time))
                sleep(wait_time)

    # =================================== 新版本任务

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

    def chapter_task_unlock_city(self):

        # # 区域 12 解锁
        self.client.city_task.batchUnlockCityArea(12)
        self.wait_for_complete(33, unlock_city=True)

    def build_other_res_build(self):
        # 建造木材2
        # self.client.city_task.build_build(build_id=115, build_index=2, sync_pro="syncPlayerInfo", sync_key="city",
        #                                   speed_up=False)
        # # 建造石头1
        # self.client.city_task.build_build(build_id=116, build_index=1, sync_pro="syncPlayerInfo", sync_key="city",
        #                                   speed_up=False)
        # 建造石头2
        self.client.city_task.build_build(build_id=116, build_index=2, sync_pro="syncPlayerInfo", sync_key="city",
                                          speed_up=False)
        # # 建造金矿1
        # self.client.city_task.build_build(build_id=117, build_index=1, sync_pro="syncPlayerInfo", sync_key="city",
        #                                   speed_up=False)
        # 建造 金矿2
        self.client.city_task.build_build(build_id=117, build_index=2, sync_pro="syncPlayerInfo", sync_key="city",
                                          speed_up=False)

    def build_other_build(self):
        # 主城升级到6级
        self.client.LogDbg("build_other_build 109")
        self.client.city_task.build_build(build_id=109, sync_pro="syncPlayerInfo", sync_key="city",
                                          speed_up=True)

    # ========================================

    def check_all_task(self):
        self.client.LogAuto("***** check_all_task *****")
        self.set_task_global_sync()
        self.all_task_info = self.client.sync_data.task
        self.task_to_do_main = []  # 主线可做任务 awardTask  1
        self.task_to_do_branch = []  # 支线可做任务 awardTask 2
        self.task_to_do_day = []  # 每日可做任务 awardTask 3
        self.task_to_do_chapter = []  # 章节可做任务 awardTask 4
        self.task_to_do_alliance_novice = []  # 联盟新手任务 awardTask 5
        self.task_to_do_radar_level = []  # 雷达可做任务    getRadarReward6
        self.task_to_do_achievement = []  # 成就可做任务 awardTask 7
        self.task_to_do_player_mile_stone = []  # 里程碑可做任务 awardMileStone 8
        self.task_to_do_alliance_player = []  # 联盟个人任务 awardTask 9
        self.task_to_do_activity_comp = []  # 活动任务类型  21
        self.task_to_do_alliance_day = []  # 联盟每日任务 501 awardAllianceCycleTask
        self.task_to_do_alliance_week = []  # 联盟每周任务 502 awardAllianceCycleTask
        self.task_to_do_alliance_mileStone = []  # 联盟里程碑任务 503 awardMileStone
        self.task_to_do_alliance_course = []  # 联盟历程任务 504 awardAllianceCycleTask
        self.task_to_do_mile_stone = []  # 里程碑任务 1000 awardMileStone

        self.all_task_to_award = []  # 所有可领奖任务

        self.common_task_to_award = []      # 通用领奖任务
        self.mile_stone_task_to_award = []  # 个人里程碑任务
        self.radar_task_to_award = []  # 雷达领奖任务        getRadarReward
        self.alliance_cycle_task_to_award = []  # 联盟循环任务    awardAllianceCycleTask

        self.chapter_done_list = []         # 章节已完成列表

        # self.task_to_award_one = []  # 主线可领奖任务
        # self.task_to_award_two = []  # 支线可领奖任务
        # self.task_to_award_three = []  # 每日可领奖任务
        # self.task_to_award_four = []  # 章节可领奖任务
        # self.task_to_award_five = []    # 联盟
        # self.task_to_award_six = []  # 雷达可领奖任务
        # self.task_to_award_seven = []  # 成就可领奖任务
        # self.task_to_award_eight = []  # 里程碑可领奖任务
        # self.client.LogDbg("all_task_info is {}".format(self.all_task_info))
        def get_task_info(task_id, all_task_info):
            task_dic = all_task_info.get(task_id)
            return task_dic.get("tasks") if task_dic else None

        task_ids = [1, 2, 3, 4, 5, 6, 7, 8, 9, 21, 501, 502, 503, 504, 1000]
        task_dics = {task_id: get_task_info(task_id, self.all_task_info) for task_id in task_ids}

        # self.client.LogDbg("task_dics is {}".format(task_dics))
        task_one_dic = task_dics.get(1)
        task_two_dic = task_dics.get(2)
        task_three_dic = task_dics.get(3)
        task_four_dic = task_dics.get(4)
        task_five_dic = task_dics.get(5)
        task_six_dic = task_dics.get(6)
        task_seven_dic = task_dics.get(7)
        task_eight_dic = task_dics.get(8)
        task_nine_dic = task_dics.get(9)
        task_21_dic = task_dics.get(21)
        task_501_dic = task_dics.get(501)
        task_502_dic = task_dics.get(502)
        task_503_dic = task_dics.get(503)
        task_504_dic = task_dics.get(504)
        task_1000_dic = task_dics.get(1000)

        if task_one_dic:
            for task_info in task_one_dic.values():
                task_id = task_info.get("id")
                task_status = task_info.get("status")
                if task_status == 1:
                    if task_id not in self.task_to_do_main:
                        self.task_to_do_main.append(task_id)
                elif task_status == 2:
                    if task_id not in self.common_task_to_award:
                        # self.common_task_to_award = []  # 通用领奖任务
                        self.common_task_to_award.append(task_id)
                    # if task_id not in self.all_task_to_award:
                    #     self.all_task_to_award.append(task_id)
            self.client.LogDbg("task_to_do_main is {}".format(self.task_to_do_main))
            self.client.LogDbg("common_task_to_award is {}".format(self.common_task_to_award))
            # self.client.LogDbg("all_task_to_award is {}".format(self.all_task_to_award))
        if task_two_dic:
            for task_info in task_two_dic.values():
                task_id = task_info.get("id")
                task_status = task_info.get("status")
                if task_status == 1:
                    if task_id not in self.task_to_do_branch:
                        self.task_to_do_branch.append(task_id)
                elif task_status == 2:
                    if task_id not in self.common_task_to_award:
                        self.common_task_to_award.append(task_id)
                    # if task_id not in self.all_task_to_award:
                    #     self.all_task_to_award.append(task_id)
            self.client.LogDbg("task_to_do_two is {}".format(self.task_to_do_branch))
            self.client.LogDbg("common_task_to_award is {}".format(self.common_task_to_award))
            # self.client.LogDbg("all_task_to_award is {}".format(self.all_task_to_award))
        if task_three_dic:
            for task_info in task_three_dic.values():
                task_id = task_info.get("id")
                task_status = task_info.get("status")
                if task_status == 1:
                    if task_id not in self.task_to_do_day:
                        self.task_to_do_day.append(task_id)
                elif task_status == 2:
                    if task_id not in self.common_task_to_award:
                        self.common_task_to_award.append(task_id)
                    # if task_id not in self.all_task_to_award:
                    #     self.all_task_to_award.append(task_id)
            self.client.LogDbg("task_to_do_three is {}".format(self.task_to_do_day))
            self.client.LogDbg("common_task_to_award is {}".format(self.common_task_to_award))
            # self.client.LogDbg("all_task_to_award is {}".format(self.all_task_to_award))
        if task_four_dic:
            for task_info in task_four_dic.values():
                task_id = task_info.get("id")
                task_status = task_info.get("status")
                if task_status == 1:
                    if task_id not in self.task_to_do_chapter:
                        self.task_to_do_chapter.append(task_id)
                elif task_status == 2:
                    if task_id not in self.common_task_to_award:
                        self.common_task_to_award.append(task_id)
                    if task_id not in self.chapter_done_list:
                        self.chapter_done_list.append(task_id)
                # elif task_status == 3:
                #     if task_id not in self.chapter_done_list:
                #         self.chapter_done_list.append(task_id)
                    # if task_id not in self.all_task_to_award:
                    #     self.all_task_to_award.append(task_id)
            self.client.LogDbg("task_to_do_four is {}".format(self.task_to_do_chapter))
            self.client.LogDbg("common_task_to_award is {}".format(self.common_task_to_award))
            self.client.LogDbg("chapter_done_list is {}".format(self.chapter_done_list))
            # self.client.LogDbg("all_task_to_award is {}".format(self.all_task_to_award))
        if task_five_dic:
            for task_info in task_five_dic.values():
                task_id = task_info.get("id")
                task_status = task_info.get("status")
                if task_status == 1:
                    if task_id not in self.task_to_do_alliance_novice:
                        self.task_to_do_alliance_novice.append(task_id)
                elif task_status == 2:
                    if task_id not in self.common_task_to_award:
                        self.common_task_to_award.append(task_id)
            self.client.LogDbg("task_to_do_alliance_novice is {}".format(self.task_to_do_alliance_novice))
            self.client.LogDbg("common_task_to_award is {}".format(self.common_task_to_award))
        if task_six_dic:
            for task_info in task_six_dic.values():
                task_id = task_info.get("id")
                task_status = task_info.get("status")
                if task_status == 1:
                    if task_id not in self.task_to_do_radar_level:
                        self.task_to_do_radar_level.append(task_id)
                elif task_status == 2:
                    if task_id not in self.radar_task_to_award:
                        self.radar_task_to_award.append(task_id)
                    # if task_id not in self.all_task_to_award:
                    #     self.all_task_to_award.append(task_id)
            self.client.LogDbg("task_to_do_radar_level is {}".format(self.task_to_do_radar_level))
            self.client.LogDbg("radar_task_to_award is {}".format(self.radar_task_to_award))
            # self.client.LogDbg("all_task_to_award is {}".format(self.all_task_to_award))
        if task_seven_dic:
            for task_info in task_seven_dic.values():
                task_id = task_info.get("id")
                task_status = task_info.get("status")
                if task_status == 1:
                    if task_id not in self.task_to_do_achievement:
                        self.task_to_do_achievement.append(task_id)
                elif task_status == 2:
                    if task_id not in self.common_task_to_award:
                        self.common_task_to_award.append(task_id)
            self.client.LogDbg("task_to_do_achievement is {}".format(self.task_to_do_achievement))
            self.client.LogDbg("common_task_to_award is {}".format(self.common_task_to_award))
            # self.client.LogDbg("all_task_to_award is {}".format(self.all_task_to_award))
        if task_eight_dic:
            # 里程碑先无视
            # mile_stone_info_dic = self.getMileStoneList()
            # stone_award_list = []
            # for stone_info in mile_stone_info_dic.values():
            #     stone_id = stone_info.get("id")
            #     stone_is_award = stone_info.get("isAward")
            #     if stone_is_award:
            #         stone_task_id = stone_id + 8000
            #         stone_award_list.append(stone_task_id)
            # for task_info in task_eight_dic.values():
            #     task_id = task_info.get("id")
            #     task_status = task_info.get("status")
            #     if task_status == 1:
            #         if task_id not in self.task_to_do_player_mile_stone:
            #             self.task_to_do_player_mile_stone.append(task_id)
            #     elif task_status == 2:
            #         if task_id not in self.mile_stone_task_to_award:
            #             if task_id not in stone_award_list:
            #                 self.mile_stone_task_to_award.append(task_id)

            self.client.LogDbg("task_to_do_player_mile_stone is {}".format(self.task_to_do_player_mile_stone))
            self.client.LogDbg("mile_stone_task_to_award is {}".format(self.mile_stone_task_to_award))
        if task_nine_dic:
            for task_info in task_nine_dic.values():
                task_id = task_info.get("id")
                task_status = task_info.get("status")
                if task_status == 1:
                    if task_id not in self.task_to_do_player_mile_stone:
                        self.task_to_do_player_mile_stone.append(task_id)
                elif task_status == 2:
                    if task_id not in self.mile_stone_task_to_award:
                        self.mile_stone_task_to_award.append(task_id)

            self.client.LogDbg("task_to_do_player_mile_stone is {}".format(self.task_to_do_player_mile_stone))
            self.client.LogDbg("mile_stone_task_to_award is {}".format(self.mile_stone_task_to_award))
        if task_21_dic:
            for task_info in task_21_dic.values():
                task_id = task_info.get("id")
                task_status = task_info.get("status")
                if task_status == 1:
                    if task_id not in self.task_to_do_activity_comp:
                        self.task_to_do_activity_comp.append(task_id)
                elif task_status == 2:
                    if task_id not in self.common_task_to_award:
                        self.common_task_to_award.append(task_id)
            self.client.LogDbg("task_to_do_21 is {}".format(self.task_to_do_activity_comp))
            self.client.LogDbg("all_task_to_award is {}".format(self.all_task_to_award))
        if task_501_dic:
            for task_info in task_501_dic.values():
                task_id = task_info.get("id")
                task_status = task_info.get("status")
                if task_status == 1:
                    if task_id not in self.task_to_do_alliance_day:
                        self.task_to_do_alliance_day.append(task_id)
                elif task_status == 2:
                    if task_id not in self.alliance_cycle_task_to_award:
                        self.alliance_cycle_task_to_award.append((task_id, 1))
            self.client.LogDbg("task_to_do_501 is {}".format(self.task_to_do_alliance_day))
            self.client.LogDbg("alliance_cycle_task_to_award is {}".format(self.alliance_cycle_task_to_award))
        if task_502_dic:
            for task_info in task_502_dic.values():
                task_id = task_info.get("id")
                task_status = task_info.get("status")
                if task_status == 1:
                    if task_id not in self.task_to_do_alliance_week:
                        self.task_to_do_alliance_week.append(task_id)
                elif task_status == 2:
                    if task_id not in self.alliance_cycle_task_to_award:
                        self.alliance_cycle_task_to_award.append((task_id, 2))
            self.client.LogDbg("task_to_do_502 is {}".format(self.task_to_do_alliance_week))
            self.client.LogDbg("alliance_cycle_task_to_award is {}".format(self.alliance_cycle_task_to_award))
        if task_503_dic:
            for task_info in task_503_dic.values():
                task_id = task_info.get("id")
                task_status = task_info.get("status")
                if task_status == 1:
                    if task_id not in self.task_to_do_alliance_mileStone:
                        self.task_to_do_alliance_mileStone.append(task_id)
                elif task_status == 2:
                    if task_id not in self.mile_stone_task_to_award:
                        self.mile_stone_task_to_award.append(task_id)
            self.client.LogDbg("task_to_do_503 is {}".format(self.task_to_do_alliance_mileStone))
            self.client.LogDbg("mile_stone_task_to_award is {}".format(self.mile_stone_task_to_award))
        if task_504_dic:
            for task_info in task_504_dic.values():
                task_id = task_info.get("id")
                task_status = task_info.get("status")
                if task_status == 1:
                    if task_id not in self.task_to_do_alliance_course:
                        self.task_to_do_alliance_course.append(task_id)
                elif task_status == 2:
                    if task_id not in self.alliance_cycle_task_to_award:
                        self.alliance_cycle_task_to_award.append((task_id, 1))
            self.client.LogDbg("task_to_do_504 is {}".format(self.task_to_do_alliance_course))
            self.client.LogDbg("alliance_cycle_task_to_award is {}".format(self.alliance_cycle_task_to_award))
        if task_1000_dic:
            for task_info in task_1000_dic.values():
                task_id = task_info.get("id")
                task_status = task_info.get("status")
                if task_status == 1:
                    if task_id not in self.task_to_do_mile_stone:
                        self.task_to_do_mile_stone.append(task_id)
                elif task_status == 2:
                    if task_id not in self.mile_stone_task_to_award:
                        self.mile_stone_task_to_award.append(task_id)
            self.client.LogDbg("task_to_do_1000 is {}".format(self.task_to_do_mile_stone))
            self.client.LogDbg("mile_stone_task_to_award is {}".format(self.mile_stone_task_to_award))
        self.client.LogDbg("task_to_do_three is {}".format(self.task_to_do_day))

    def award_all_task(self):
        self.check_all_task()
        range_num = random.randint(1, 10)
        if range_num == 5:
            # 一键领取邮件奖励
            self.client.mail_task.getAllMailReward()
        if self.common_task_to_award:
            for task_id in self.common_task_to_award:
                res_pkt = self.awardTask(task_id)
                if res_pkt.get("err") == GameErrIds.SUCCESS:
                    self.client.LogAuto("*** Commit awardTask task_id {}".format(task_id))
                    # 第7区块事件 完成区域7事件，进行建筑调整
                    if task_id == 4331:
                        self.client.city_task.remove_default_build()
                        # 移动建筑
                        self.client.city_task.batchChangeBuildPos(152)
                        self.client.city_task.batchChangeBuildPos(104)
                    elif task_id == 4037:
                        self.client.city_task.remove_default_build()
                        # 移动建筑
                        self.client.city_task.batchChangeBuildPos(152)
                        self.client.city_task.batchChangeBuildPos(104)
                    elif task_id == 4071:
                        self.client.city_task.remove_default_build()

                elif res_pkt.get("err") == GameErrIds.TASK_NOT_AWARD:
                    self.client.sync_data.remove_task_module(task_id)

        if self.radar_task_to_award:
            for task_id in self.radar_task_to_award:
                self.client.LogDbg("*** Commit radar_task_to_award task_id {}".format(task_id))
                # res_pkt = self.client.radar_task.upStrengthLevel()
                # if res_pkt.get("err") == GameErrIds.SUCCESS:
                #     self.client.LogAuto("*** Commit upStrengthLevel getRadarReward task_id {}".format(task_id))
                # elif res_pkt.get("err") == GameErrIds.RADAR_TYPE_NOT_UNLOCK:
                #     """没解锁的时候，先做雷达任务"""
                #     self.client.radar_task.do_radar_times(2)

        if self.mile_stone_task_to_award:
            for task_id in self.mile_stone_task_to_award:
                res_pkt = self.awardMileStone(task_id)
                if res_pkt.get("err") == GameErrIds.SUCCESS:
                    self.client.LogAuto("*** Commit awardMileStone task_id {}".format(task_id))

        if self.alliance_cycle_task_to_award:
            for task_id_info in self.alliance_cycle_task_to_award:
                task_id, cycle_type = task_id_info
                res_pkt = self.awardAllianceCycleTask(task_id, cycle_type)
                if res_pkt.get("err") == GameErrIds.SUCCESS:
                    self.client.LogAuto(" *** Commit awardAllianceCycleTask task_id {}".format(task_id))

        # self.client.Stop_user()

    def do_all_task(self, task_type_id=100):
        self.client.LogDbg("Run in do_all_task, task_type_id is {}".format(task_type_id))
        self.check_all_task()
        # self.client.Stop_user()
        self.client.LogDbg("task_to_do_main is {}".format(self.task_to_do_main))
        self.client.LogDbg("task_to_do_day is {}".format(self.task_to_do_day))
        self.client.LogDbg("task_to_do_chapter is {}".format(self.task_to_do_chapter))        
        if self.task_to_do_main:
            if task_type_id in [100, 1]:
                if 1000 in self.task_to_do_main:
                    self.client.lord_task.re_name(self.client.user_lt_id)
                task_one_id = random.choice(self.task_to_do_main)
                task_stat_type = self.table_task.get(task_one_id).statType
                task_stat_param = self.table_task.get(task_one_id).statParam
                task_count = self.table_task.get(task_one_id).count
                # task_stat_type, task_stat_param, task_count = get_detail_task_info(task_one_id)
                if task_stat_param:
                    task_one_stat_param_1 = task_stat_param[0]
                    if len(task_stat_param) >= 2:
                        task_one_stat_param_2 = task_stat_param[1]
                    else:
                        task_one_stat_param_2 = 0
                else:
                    task_one_stat_param_1 = 0
                    task_one_stat_param_2 = 0

                self.client.LogAuto("task_to_do_main task_id is {} task_stat_type is {}, stat_param is {}, task_count is {}".format(task_one_id, task_stat_type, task_stat_param, task_count))
                task_type = taskStatType.get(task_stat_type)

                self.client.LogAuto("task_one_id is {} task_type is {}".format(task_one_id, task_type))
                if task_one_id in [1122, 1140, 1158, 1176, 1194, 1212, 1230, 1248, 1266, 1284, 1302, 1320, 1338, 1356, 1374, 1392, 1410, 1428, 1446, 1464]:
                    self.client.LogDbg("Run in here ******************** heartBeat 1")
                    self.client.cheat_task.setTaskAwardStatus(task_one_id)
                    self.client.LogDbg("Run in here ******************** heartBeat 2")
                    self.client.heart_task.heartBeat(send=True)
                    return

                if task_type == "BUILD_LEVEL":
                    # 升级建筑
                    self.client.LogAuto("***** city_task BuildBuilding")
                    self.client.city_task.BuildBuilding(task_one_stat_param_1, task_count, is_fast=True)                   
                
                else:
                    self.client.LogAuto("*************** to add {}******".format(task_one_id))

        if self.task_to_do_branch:
            if task_type_id in [100, 2]:  # 100, 2
                task_two_id = random.choice(self.task_to_do_branch)
                task_stat_type = self.table_task.get(task_two_id).statType
                task_stat_param = self.table_task.get(task_two_id).statParam
                task_count = self.table_task.get(task_two_id).count
                # task_stat_type, task_stat_param, task_count = get_detail_task_info(task_two_id)
                if task_stat_param:
                    task_two_stat_param_1 = task_stat_param[0]
                    if len(task_stat_param) >= 2:
                        task_two_stat_param_2 = task_stat_param[1]
                    else:
                        task_two_stat_param_2 = 0
                else:
                    task_two_stat_param_1 = 0
                    task_two_stat_param_2 = 0
                self.client.LogAuto(
                    "task_to_do_two task_id is {} task_stat_type is {}, stat_param is {}, task_count is {}".format(task_two_id, task_stat_type, task_stat_param,
                                                                                      task_count))
                task_type = taskStatType.get(task_stat_type)
                self.client.LogAuto("task_two_id is {} task_type is {}".format(task_two_id, task_type))
                if task_type == "START_TRAIN_ARMY_TYPE":
                    self.client.LogAuto("***** army_task train_army_by_type")
                    if task_two_stat_param_2:
                        self.client.army_task.train_army_by_type(task_two_stat_param_1, army_lv=task_two_stat_param_2, army_num=task_count, is_fast=True)
                    else:
                        self.client.army_task.train_army_by_type(task_two_stat_param_1, army_num=task_count, is_fast=True)
                elif task_type == "SCENE_TOTAL_COLLECT_RESOURCE":
                    self.client.LogDbg("***** scene_task addResTroopTimes")
                    self.client.scene_task.addResTroopTimes(res_type=task_two_stat_param_1)
                elif task_type == "MONSTER_KILL_TYPE_AND_GREATER_LEVEL":
                    self.client.LogDbg("***** scene_task addMonsterTroopTimes")
                    self.client.scene_task.addMonsterTroopTimes(task_count, task_two_stat_param_2)
                elif task_type == "CITY_PVE_PASS_LEVEL":
                    self.client.LogAuto("***** pve_battle_task do_city_pve_battle")
                    self.client.pve_battle_task.do_city_pve_battle(task_two_stat_param_1)
                elif task_type == "PVE_WIN":
                    self.client.LogDbg("***** scene_task addCastleTroop")
                    self.client.scene_task.addCastleTroop(target_uid=self.castle_uid)
                elif task_type == "HERO_LV_HERO_COUNT":
                    hero_num = task_count
                    hero_lv = task_two_stat_param_1
                    self.client.LogAuto("***** hero_task update_many_hero_lv")
                    self.client.hero_task.update_many_hero_lv(hero_num, hero_lv)
                elif task_type == "EQUIP_OWN_QUALITY_AND_LV":
                    self.client.LogAuto("***** hero_task up_hero_equip_lv")
                    self.client.hero_task.up_hero_equip_lv()
                elif task_type == "PY_LORD_LV":
                    self.client.LogAuto("***** lord_task up_lord_lv")
                    self.client.lord_task.up_lord_lv()
                elif task_type == "TECHNOLOGY_UP":
                    self.client.LogAuto("***** tech_task ReseachTech")
                    self.client.tech_task.ResearchTech(task_two_stat_param_1, task_count)
                elif task_type == "TECHNOLOGY_UP_FINISH":
                    self.client.LogAuto("***** tech_task randomResearchTech")
                    self.client.tech_task.randomResearchTech()
                elif task_type == "ARMY_OWN":                    
                    self.client.LogAuto("***** army_task train_army_by_type")
                    if task_two_stat_param_2:
                        self.client.army_task.train_army_by_type(task_two_stat_param_1, army_lv=task_two_stat_param_2, army_num=task_count, is_fast=True)
                    else:
                        self.client.army_task.train_army_by_type(task_two_stat_param_1, army_num=task_count, is_fast=True)
                elif task_type == "EQUIP_UP_COUNT":
                    self.client.LogAuto("***** hero_task EQUIP_UP_COUNT")
                    self.client.hero_task.up_hero_equip_lv()
                    self.client.LogAuto("***** tech_task ReseachTech")
                    self.client.tech_task.ResearchTech(task_two_stat_param_1, task_count)
                elif task_type == "TECHNOLOGY_UP_BEGIN":
                    if not task_two_stat_param_1:
                        self.client.LogAuto("***** tech_task randomResearchTech")
                        self.client.tech_task.randomResearchTech()
                    else:
                        self.client.LogAuto("***** tech_task ResearchTech")
                        self.client.tech_task.ResearchTech(task_two_stat_param_1, task_count)
                elif task_type == "BUILD_LEVEL":
                    # 升级建筑
                    self.client.LogAuto("***** city_task BuildBuilding")
                    self.client.city_task.BuildBuilding(task_two_stat_param_1, task_count, is_fast=True)
                    # if task_count in [6, 12]:
                    #     if task_two_stat_param_1 in [100, 110, 104, 105, 106, 108, 109, 152]:
                    #         self.client.radar_task.do_build_item_radar()
                    #         self.client.LogAuto("***** radar_task do_radar_default_task")
                    #         self.client.city_task.BuildBuilding(task_two_stat_param_1, task_count, is_fast=True)
                    #     else:
                    #         self.client.city_task.BuildBuilding(task_two_stat_param_1, task_count, is_fast=True)
                    # else:
                    #     self.client.city_task.BuildBuilding(task_two_stat_param_1, task_count, is_fast=True)
                else:
                    self.client.LogAuto("*************** to add {}******".format(task_two_id))

        if self.task_to_do_day:
            if task_type_id in [100, 3]:
                # 日常任务，调整时间
                # if not self.set_day_task_time:
                #     self.client.sync_data.get_server_time()
                #     change_time = 86400 - self.client.sync_data.cur_minute
                #     self.client.heart_task.change_server_time(change_time)
                #     self.client.LogDbg("***** start in new day")
                #     self.set_day_task_time = True
                #     time.sleep(60)

                # task_three_id = random.choice(self.task_to_do_day)
                task_three_id = min(self.task_to_do_day)
                task_stat_type = self.table_task.get(task_three_id).statType
                task_stat_param = self.table_task.get(task_three_id).statParam
                task_count = self.table_task.get(task_three_id).count
                
                # if task_three_id not in self.day_task_doing_list:
                #     self.day_task_doing_list.append(task_three_id)
                #     self.client.LogAuto("day_task_doing_list is {}".format(self.day_task_doing_list))
                #     self.task_to_do_day.remove(task_three_id)
                #     self.client.LogAuto("task_to_do_day is {}".format(self.task_to_do_day))
                # else:
                #     return
                
                if task_stat_param:
                    task_three_stat_param_1 = task_stat_param[0]
                    if len(task_stat_param) >= 2:
                        task_three_stat_param_2 = task_stat_param[1]
                    else:
                        task_three_stat_param_2 = 0
                else:
                    task_three_stat_param_1 = 0
                    task_three_stat_param_2 = 0
                self.client.LogAuto(
                    "task_to_do_three  task_id is {}  task_stat_type is {}, task_stat_param is {}, task_count is {}".format(task_three_id, task_stat_type, task_stat_param,
                                                                                      task_count))
                task_type = taskStatType.get(task_stat_type)
                self.client.LogAuto("task_three_id is {} task_type is {}".format(task_three_id, task_type))
                if task_type == "MONSTER_KILL_TYPE":
                    self.client.LogAuto("***** scene_task addMonsterMassTroopTimes")
                    self.client.scene_task.setAutoRallyInfo()
                    self.client.scene_task.addMonsterMassTroopTimes(task_count)
                elif task_type == "SCENE_ADDTROOP_COLLECT_RES":
                    self.client.LogDbg("***** scene_task addResTroopTimes")
                    self.client.scene_task.addResTroopTimes(res_type=task_three_stat_param_1, day_task=True)
                elif task_type == "START_TRAIN_ARMY_TYPE":
                    self.client.LogAuto("***** army_task train_army_by_type")
                    if task_three_stat_param_2:
                        self.client.army_task.train_army_by_type(task_three_stat_param_1, army_lv=task_three_stat_param_2,
                                                                 army_num=task_count, is_fast=True)
                    else:
                        self.client.army_task.train_army_by_type(task_three_stat_param_1, army_num=task_count, is_fast=True)
                elif task_type == "SCENE_COLLECT_RESOURCE":
                    self.client.LogDbg("***** scene_task addResTroopTimes")
                    self.client.scene_task.addResTroopTimes(res_type=task_three_stat_param_1, day_task=True)
                elif task_type == "USE_ITEM_ID":
                    # self.client.LogAuto("***** city_task useItem")
                    # if 120001 in task_stat_param:
                    # item_id = random.choice(task_stat_param)
                    # item_count = task_count
                    self.client.hero_task.random_up_hero_lv()
                elif task_type == "PY_ALLIANCE_DONATE_COUNT":
                    self.client.LogAuto("***** alliance_task donateAllianceTechnology")
                    self.client.alliance_task.donateAllianceTimes(task_count)
                elif task_type == "CITY_PRODCUE_RESOURCE":
                    self.client.LogAuto("***** alliance_task donateAllianceTechnology")
                    self.client.alliance_task.donateAllianceTimes(task_count)
                elif task_type == "RECRUIT_COUNT":
                    self.client.LogAuto("***** hero_task recruit_times")
                    self.client.hero_task.recruit_times(task_count)
                elif task_type == "RADAR_EVENT_FINISH":
                    self.client.LogAuto("***** radar_task do_radar_default_task")
                    self.client.radar_task.do_radar_default_task(day_task=True)
                elif task_type == "TECHNOLOGY_UP_BEGIN":                                     
                    if not task_three_stat_param_1:
                        self.client.LogAuto("***** tech_task randomResearchTech")
                        self.client.tech_task.randomResearchTech()
                    else:
                        self.client.LogAuto("***** tech_task ResearchTech")
                        self.client.tech_task.ResearchTech(task_three_stat_param_1, task_count)
                elif task_type == "ARMY_HEAL":
                    self.client.LogAuto("***** army_task cure_wounded_army")
                    self.client.army_task.cure_wounded_army(task_count)
                elif task_type == "CITY_PVE_PASS_COUNT":
                    self.client.LogAuto("***** pve_battle_task do_city_pve_battle")
                    self.client.pve_battle_task.do_city_pve_battle()
                elif task_type == "USE_ITEM_TYPE":
                    self.client.LogAuto("***** army_task train_army_by_type")
                    self.client.army_task.train_army_by_type(0, army_num=15, is_fast=True)
                elif task_type == "USE_ITEM_TYPE_ITEM_COUNT":
                    self.client.LogAuto("***** hero_task random_up_hero_lv")
                    self.client.hero_task.random_up_hero_lv()
                elif task_type == "BUILD_LEVEL_COUNT":
                    self.client.city_task.build_or_upgrade_build(True)
                    self.client.LogAuto("***** city_task build_or_upgrade_build")
                elif task_type == "EQUIP_UP_COUNT":
                    self.client.LogAuto("***** hero_task EQUIP_UP_COUNT")
                    self.client.hero_task.up_hero_equip_lv()
                elif task_type == "CITY_PVE_COUNT":
                    self.client.LogAuto("***** pve_battle_task do_city_pve_battle")
                    self.client.pve_battle_task.do_city_pve_battle()
                elif task_type == "ARENA_FIGHT_COUNT":
                    self.client.LogAuto("***** arena_task reqArenaChanllenge")
                    self.client.arena_task.reqArenaChanllenge(2)
                elif task_type == "PY_ALLIANCE_ASSIST_COUNT":
                    self.client.scene_task.addCastleTroop(target_uid=100011)
                    self.client.scene_task.speed_up_troop()
                    self.client.army_task.cure_wounded_army(100)
                    self.client.alliance_task.reqHelpAllAllianceMember()
                    self.client.LogAuto("***** alliance_task reqHelpAllAllianceMember")
                elif task_type == "CITY_PRODCUE_RESOURCE":
                    # 收获T1【木艺积木】资源 3个
                    self.client.city_task.unlock_area_speed_up()
                    self.client.produce_task.add_all_res_build_produce()
                    self.client.produce_task.speedup_res_queue()
                    self.client.produce_task.quickCollectAll()
                elif task_type == "SHOP_BUY_TIMES":
                    self.client.LogAuto("***** city_task up_all_lv_0_build")                    
                    self.client.city_task.up_all_lv_0_build()
                    self.client.shop_task.buyShopItem(1, 1, 104)
                elif task_type == "ONLINE_REWARD_COUNT":
                    self.client.LogAuto("*****  getOnlineReward")
                    self.getOnlineReward()

                elif task_type == "COLLECT_CITY_AFK":
                    self.client.LogAuto("***** city_task requireAllCollection")
                    self.client.city_task.requireAllCollection()

                elif task_type == "CITY_PVE_ONHOOK_SPEED_COUNT":
                    self.client.LogAuto("***** pve_battle_task getCityPveOnhookAddSpeedReward")
                    self.client.pve_battle_task.getCityPveOnhookAddSpeedReward()

                elif task_type == "PHYSICAL_COST":
                    self.client.LogAuto("***** scene_task addMonsterTroopTimes")
                    self.client.scene_task.addMonsterTroopTimes(troop_times=task_count)
                elif task_type == "COLLECT_PRODUCE_RESOURCE":
                    self.client.LogDbg("***** city_task add_all_res_build_produce")
                    # 生产T1资源 n个
                    self.client.city_task.unlock_area_speed_up()
                    self.client.produce_task.unlock_all_res_build_produce()
                    self.client.produce_task.add_all_res_build_produce()
                    self.client.produce_task.speedup_res_queue()
                    self.client.produce_task.quickCollectAll()                     
                else:
                    self.client.LogAuto("*************** to add {}******".format(task_three_id))

        if self.task_to_do_chapter:
            if task_type_id in [100, 4]:
                self.client.LogDbg("Run in task_to_do_chapter ...")
                task_four_id = random.choice(self.task_to_do_chapter)
                if not self.do_chapter_one:
                # if task_four_id in [40101, 40102, 40103]:
                    self.task_chapter_one()
                    self.do_chapter_one = True
                # elif task_four_id == 4025 and 4026 not in self.task_to_do_chapter:
                #     self.client.Stop_user()
                task_stat_type = self.table_task.get(task_four_id).statType
                task_stat_param = self.table_task.get(task_four_id).statParam
                task_count = self.table_task.get(task_four_id).count
                # task_stat_type, task_stat_param, task_count = get_detail_task_info(task_four_id)

                if task_stat_param:
                    task_four_stat_param_1 = task_stat_param[0]
                    if len(task_stat_param) >= 2:
                        task_four_stat_param_2 = task_stat_param[1]
                    else:
                        task_four_stat_param_2 = 0
                else:
                    task_four_stat_param_1 = 0
                    task_four_stat_param_2 = 0
                self.client.LogAuto(
                    "task_to_do_four task_id is {} task_stat_type is {}, task_stat_param is {}, task_count is {}".format(task_four_id, task_stat_type, task_stat_param,
                                                                                      task_count))
                task_type = taskStatType.get(task_stat_type)
                # if task_four_id == 4034:
                #     self.client.Stop_user()
                self.client.LogAuto("task_four_id is {} task_type is {}".format(task_four_id, task_type))
                # 暂时无法完成的任务
                """
                4320 收集资源
                4034 士兵训练
                task_list = [4320, 4034]
                """
                # task_list = [4320, 4034, 4051, 4052, 4047, 4342]
                # if task_four_id in task_list:
                #     self.client.cheat_task.setTaskAwardStatus(task_four_id)

                if task_type == "CITY_PVE_PASS_LEVEL":
                    # self.client.LogAuto("pve_battle_task do_city_pve_battle")
                    # self.client.cheat_task.setTaskAwardStatus(task_four_id)
                    # self.client.LogAuto("pve_battle_task need ********")
                    self.client.pve_battle_task.do_city_pve_battle(task_four_stat_param_1)
                elif task_type == "BUILD_LEVEL":
                    self.client.LogAuto("***** {} city_task BuildBuilding".format(task_four_id))
                    self.client.city_task.BuildBuilding(task_four_stat_param_1, task_count)
                elif task_type == "START_TRAIN_ARMY_TYPE":
                    self.client.LogAuto("***** army_task addProduceOrder")
                    self.client.army_task.unlockProduceSlot()
                    # self.client.army_task.addProduceOrder()
                    if task_four_stat_param_2:
                        self.client.army_task.train_army_by_type(task_four_stat_param_1, army_lv=task_four_stat_param_2,
                                                                 army_num=task_count, is_fast=True)
                    else:
                        self.client.army_task.train_army_by_type(task_four_stat_param_1, army_num=task_count, is_fast=True)
                elif task_type == "JOIN_ALLIANCE":
                    self.client.LogAuto("***** alliance_task OnCreateAlliance")
                    castle_lv = self.client.sync_data.get_building_info(100)
                    self.client.LogDbg("castle_lv is {}".format(castle_lv))
                    if castle_lv < 5:
                        self.client.LogDbg("castle_lv is {}".format(castle_lv))
                        self.client.city_task.BuildBuilding(100, 5, is_fast=True)
                    alliance_lv = self.client.sync_data.get_building_info(109)
                    if alliance_lv == 0:
                        self.client.city_task.BuildBuilding(109, 1, is_fast=True)
                    self.client.alliance_task.createAndJoinAlliance(alliance_task=True)
                    # self.client.alliance_task.OnCreateAlliance()
                elif task_type == "HERO_STAR_ACHIEVE_LEVEL":
                    self.client.LogAuto("***** hero_task update_hero_star_lv")
                    # 英雄升星
                    self.client.hero_task.update_hero_star_lv(task_four_stat_param_2, task_four_stat_param_1)
                elif task_type == "MONSTER_KILL_TYPE_AND_GREATER_LEVEL":
                    self.client.LogAuto("***** scene_task addMonsterTroopTimes")
                    self.client.scene_task.addMonsterTroopTimes(task_count, task_four_stat_param_2)
                elif task_type == "SCENE_COLLECT_RESOURCE":
                    self.client.LogDbg("***** scene_task addResTroopTimes")
                    self.client.scene_task.addResTroopTimes(res_type=task_four_stat_param_1, res_count=task_count)
                elif task_type == "HERO_MAX_LEVEL":
                    self.client.LogAuto("***** hero_task update_hero_lv")
                    # 英雄升级
                    self.client.hero_task.update_hero_lv(target_hero_lv=task_count)
                    # self.client.hero_task.update_hero_star_lv(task_count, task_four_stat_param_1)
                elif task_type == "CITY_COLLECT_RESOURCE_COUNT":                    
                    self.client.city_task.build_default_city()
                    self.client.LogAuto("***** city_task build_default_city")
                    # 收获T1【木艺积木】资源 3个
                    self.client.city_task.unlock_area_speed_up()
                    self.client.produce_task.add_all_res_build_produce()
                    self.client.produce_task.speedup_res_queue()
                    self.client.produce_task.quickCollectAll()
                elif task_type == "COLLECT_PRODUCE_RESOURCE_BY_CFG_ID":                    
                    self.client.city_task.build_default_city()
                    self.client.LogAuto("***** city_task build_default_city")
                    # 收获T1【木艺积木】资源 3个
                    self.client.city_task.unlock_area_speed_up()
                    self.client.produce_task.add_all_res_build_produce()
                    self.client.produce_task.speedup_res_queue()
                    self.client.produce_task.quickCollectAll()
                elif task_type == "BUILD_UNLOCK":
                    self.client.LogAuto("***** city_task BuildBuilding")
                    if task_four_stat_param_1 == 108:
                        self.client.city_task.up_all_lv_0_build()
                        self.client.alliance_task.createAndJoinAlliance(alliance_task=True)
                        self.client.LogAuto("Join alliance success")
                        self.client.city_task.up_all_lv_0_build()
                    self.client.city_task.BuildBuilding(task_four_stat_param_1, task_count, is_fast=True)
                    if task_count == 2:
                        self.client.city_task.build_build(build_id=task_four_stat_param_1, build_index=task_count,
                                                        sync_pro="syncPlayerInfo", sync_key="city",
                                                        speed_up=False)
                    self.client.queue_task.finish_build_queue()
                elif task_type == "RADAR_EVENT_FINISH":
                    self.client.LogAuto("***** radar_task do_radar_times")
                    self.client.radar_task.do_radar_times(task_count)
                elif task_type == "CITY_AREA_UNLOCK":
                    self.client.LogAuto("***** city_task city_area_unlock_all")
                    self.client.city_task.city_area_unlock_all(task_four_stat_param_1)
                elif task_type == "TECHNOLOGY_UP":
                    self.client.LogAuto("***** tech_task ReseachTech")
                    self.client.tech_task.ResearchTech(task_four_stat_param_1, task_count)
                elif task_type == "SCENE_ADDTROOP_COLLECT_RES":
                    self.client.LogAuto("***** produce_task quickCollectAll")
                    # 收获T1【木艺积木】资源 3个
                    self.client.city_task.unlock_area_speed_up()
                    self.client.produce_task.add_all_res_build_produce()
                    self.client.produce_task.speedup_res_queue()
                    self.client.produce_task.quickCollectAll()
                elif task_type == "FINISH_BARRIER":
                    self.client.LogDbg("***** barrier_task settle_barrier")
                    self.client.barrier_task.challenge_barrier(barrier_id=task_four_stat_param_1)
                    self.client.barrier_task.settle_barrier(barrier_id=task_four_stat_param_1)
                elif task_type == "HERO_OWN_HERO":
                    self.client.LogDbg("***** hero_task recruitOne")
                    # 招募一次
                    self.client.hero_task.recruitOne()
                elif task_type == "CITY_COLLECT_RESOURCE":
                    self.client.LogDbg("***** city_task collectResource")
                    # 收集资源
                    self.client.city_task.collectResource(1141)
                elif task_type == "USE_ITEM_TYPE_ITEM_COUNT":
                    self.client.LogAuto("***** hero_task random_up_hero_lv")
                    self.client.hero_task.random_up_hero_lv()
                elif task_type == "HERO_STAR_HERO_COUNT":
                    self.client.LogAuto("***** hero_task update_hero_star_lv")
                    # self.client.hero_task.update_hero_star_lv()
                    self.client.hero_task.update_hero_star_lv(task_four_stat_param_1, up_count=task_count)
                elif task_type == "CITY_COLLECT_COUNT":
                    self.client.LogDbg("***** city_task collectResource")
                    # 收集资源
                    self.client.city_task.collectResource(1151)
                elif task_type == "CITY_AREA_OPEN":
                    self.client.LogDbg("***** city_task city_area_unlock_all")
                    # 103  内城地块x铺设完成
                    self.client.city_task.city_area_unlock_all(task_four_stat_param_1)
                elif task_type == "HERO_HERO_LEVEL":
                    self.client.LogDbg("***** hero_task update_hero_lv")
                    # 英雄升级
                    self.client.hero_task.update_hero_lv(task_four_stat_param_1, task_count)
                elif task_type == "COLLECT_PRODUCE_RESOURCE":
                    self.client.LogDbg("***** city_task add_all_res_build_produce")
                    # 生产T1资源 n个
                    self.client.city_task.unlock_area_speed_up()
                    self.client.produce_task.unlock_all_res_build_produce()
                    self.client.produce_task.add_all_res_build_produce()
                    self.client.produce_task.speedup_res_queue()
                    self.client.produce_task.quickCollectAll()
                elif task_type == "CITY_COLLECT_RESOURCE_TOTAL_COUNT":
                    self.client.LogDbg("***** city_task add_all_res_build_produce")
                    # 收获T1【木艺积木】资源 3个
                    self.client.city_task.unlock_area_speed_up()                    
                    self.client.produce_task.unlock_all_res_build_produce()
                    self.client.produce_task.add_all_res_build_produce()
                    self.client.produce_task.speedup_res_queue()
                    self.client.produce_task.quickCollectAll()
                elif task_type == "HERO_WEAR_QUALITY_PROFESSION_COUNT":
                    self.client.LogDbg("***** hero_task up_hero_equip_lv")
                    # 英雄穿戴 x品质及以上
                    self.client.hero_task.up_hero_equip_lv()
                elif task_type == "CITY_PVE_CLEAR_BARRIER":
                    self.client.LogDbg("***** pve_battle_task reqPveCleanBarrier")
                    # 英雄穿戴 x品质及以上
                    self.client.pve_battle_task.reqPveCleanBarrier(task_four_stat_param_1)
                elif task_type == "BUILD_COMPLETE_PUT_UP":
                    self.client.LogAuto("city_task build_dress_build")
                    # 放置指定类型x建筑
                    self.client.city_task.build_dress_build()
                elif task_type == "BUILD_GARRISON_SET":
                    self.client.LogAuto("*************** to add {} ******".format(task_four_id))
                    # 在指定类型x建筑(0 任意类型建筑)，完成英雄驻守次数
                elif task_type == "RECRUIT_COUNT":
                    self.client.LogAuto("***** hero_task recruit_times")
                    self.client.hero_task.recruit_times(task_count, task_four_stat_param_1)
                elif task_type == "TECHNOLOGY_UP_BEGIN":
                    if not task_four_stat_param_1:
                        self.client.LogAuto("***** tech_task randomResearchTech")
                        self.client.tech_task.randomResearchTech()
                    else:
                        self.client.LogAuto("***** tech_task ResearchTech")
                        self.client.tech_task.ResearchTech(task_four_stat_param_1, task_count)
                elif task_type == "EQUIP_OWN_QUALITY_AND_LV":
                    self.client.LogAuto("***** hero_task up_hero_equip_lv")
                    self.client.hero_task.up_hero_equip_lv()
                elif task_type == "EQUIP_UP_COUNT":
                    self.client.LogAuto("***** hero_task EQUIP_UP_COUNT")
                    self.client.hero_task.up_hero_equip_lv()
                    self.client.LogAuto("***** tech_task ReseachTech")
                    self.client.tech_task.ResearchTech(task_four_stat_param_1, task_count)
                elif task_type == "SHOP_BUY_TIMES":
                    self.client.LogAuto("***** city_task up_all_lv_0_build")                    
                    self.client.city_task.up_all_lv_0_build()
                    self.client.shop_task.buyShopItem(1, 1, 104)
                elif task_type == "PVE_BOSS_TOWER_LEVEL_PASS":
                    self.client.LogAuto("***** pve_battle_task do_boss_tower_pve_battle")                    
                    self.client.pve_battle_task.do_boss_tower_pve_battle(task_four_stat_param_1)
                    
                elif task_type == "ARENA_FIGHT_COUNT":
                    self.client.LogAuto("***** arena_task reqArenaChanllenge")
                    castle_lv = self.client.sync_data.get_building_info(100)
                    self.client.LogDbg("castle_lv is {}".format(castle_lv))
                    #
                    if castle_lv < 5:
                        self.client.LogDbg("castle_lv is {}".format(castle_lv))                        
                        self.client.city_task.BuildBuilding(100, 5, is_fast=True)                  
                    self.client.arena_task.reqArenaChanllenge()
                elif task_type == "START_TRAIN_ARMY":
                    self.client.LogAuto("***** army_task addProduceOrder")
                    self.client.army_task.unlockProduceSlot()
                    # self.client.army_task.addProduceOrder()
                    if task_four_stat_param_2:
                        self.client.army_task.train_army_by_type(task_four_stat_param_1, army_lv=task_four_stat_param_2,
                                                                 army_num=task_count, is_fast=True)
                    else:
                        self.client.army_task.train_army_by_type(task_four_stat_param_1, army_num=task_count, is_fast=True)
                else:
                    self.client.LogAuto("*************** to add {} ******".format(task_four_id))

        if self.task_to_do_alliance_novice:
            if task_type_id in [1005, 55]:
                task_five_id = random.choice(self.task_to_do_alliance_novice)
                task_stat_type = self.table_task.get(task_five_id).statType
                task_stat_param = self.table_task.get(task_five_id).statParam
                task_count = self.table_task.get(task_five_id).count
                if task_stat_param:
                    task_five_stat_param_1 = task_stat_param[0]
                    if len(task_stat_param) >= 2:
                        task_five_stat_param_2 = task_stat_param[1]
                    else:
                        task_five_stat_param_2 = 0
                else:
                    task_five_stat_param_1 = 0
                    task_five_stat_param_2 = 0
                self.client.LogAuto(
                    "task_to_do_alliance_novice task_id is {} task_stat_type is {}, task_stat_param is {}, task_count is {}".format(
                        task_five_id, task_stat_type, task_stat_param,
                        task_count))
                task_type = taskStatType.get(task_stat_type)
                self.client.LogAuto("task_five_id is {} task_type is {}".format(task_five_id, task_type))
                if task_type == "PY_ALLIANCE_DONATE_COUNT":
                    self.client.LogAuto("***** alliance_task donateAllianceTechnology")
                    self.client.alliance_task.donateAllianceTimes(task_count)
                elif task_type == "SCENE_COLLECT_RESOURCE":
                    self.client.LogDbg("***** scene_task addResTroopTimes")
                    self.client.scene_task.addResTroopTimes(res_type=task_five_stat_param_1)
                elif task_type == "RADAR_EVENT_FINISH":
                    self.client.LogAuto("***** radar_task do_radar_default_task")
                    self.client.radar_task.do_radar_times()
                elif task_type == "PY_ALLIANCE_ASSIST_COUNT":
                    self.client.scene_task.addCastleTroop(target_uid=100011)
                    self.client.scene_task.speed_up_troop()
                    self.client.army_task.cure_wounded_army(100)
                    self.client.alliance_task.reqHelpAllAllianceMember()
                    self.client.LogAuto("***** alliance_task reqHelpAllAllianceMember")
                elif task_type == "MONSTER_KILL_TYPE":
                    self.client.LogAuto("***** scene_task addMonsterMassTroopTimes")
                    self.client.scene_task.addMonsterMassTroopTimes(task_count)
                elif task_type == "START_TRAIN_ARMY_TYPE":
                    self.client.LogAuto("***** army_task train_army_by_type")
                    if task_five_stat_param_2:
                        self.client.army_task.train_army_by_type(task_five_stat_param_1, army_lv=task_five_stat_param_2,
                                                                 army_num=task_count, is_fast=True)
                    else:
                        self.client.army_task.train_army_by_type(task_five_stat_param_1, army_num=task_count, is_fast=True)
                else:
                    self.client.LogAuto("*************** to add {} ******".format(task_five_id))

        if self.task_to_do_radar_level:
            if task_type_id in [1000, 6]:
                task_six_id = random.choice(self.task_to_do_radar_level)
                task_stat_type = self.table_task.get(task_six_id).statType
                task_stat_param = self.table_task.get(task_six_id).statParam
                task_count = self.table_task.get(task_six_id).count
                # task_stat_type, task_stat_param, task_count = get_detail_task_info(task_six_id)
                if task_stat_param:
                    task_six_stat_param_1 = task_stat_param[0]
                    if len(task_stat_param) >= 2:
                        task_six_stat_param_2 = task_stat_param[1]
                    else:
                        task_six_stat_param_2 = 0
                else:
                    task_six_stat_param_1 = 0
                    task_six_stat_param_2 = 0
                self.client.LogAuto(
                    "task_to_do_six task_id is {} task_stat_type is {}, task_stat_param is {}, task_count is {}".format(task_six_id, task_stat_type, task_stat_param,
                                                                                      task_count))
                task_type = taskStatType.get(task_stat_type)
                self.client.LogAuto("task_six_id is {} task_type is {}".format(task_six_id, task_type))
                if task_type == "MONSTER_KILL_TYPE_AND_GREATER_LEVEL":
                    self.client.LogAuto("***** scene_task addMonsterTroopTimes")
                    self.client.scene_task.addMonsterTroopTimes(task_count, task_six_stat_param_2)
                else:
                    self.client.LogAuto("*************** to add {} ******".format(task_six_id))

        if self.task_to_do_achievement:
            if task_type_id in [1000, 7]:  #
                task_seven_id = random.choice(self.task_to_do_achievement)
                task_stat_type = self.table_task.get(task_seven_id).statType
                task_stat_param = self.table_task.get(task_seven_id).statParam
                task_count = self.table_task.get(task_seven_id).count
                # task_stat_type, task_stat_param, task_count = get_detail_task_info(task_seven_id)
                if task_stat_param:
                    task_seven_stat_param_1 = task_stat_param[0]
                    if len(task_stat_param) >= 2:
                        task_seven_stat_param_2 = task_stat_param[1]
                    else:
                        task_seven_stat_param_2 = 0
                else:
                    task_seven_stat_param_1 = 0
                    task_seven_stat_param_2 = 0
                self.client.LogAuto(
                    "task_to_do_seven task_id is {} task_stat_type is {}, task_stat_param is {}, task_count is {}".format(task_seven_id, task_stat_type, task_stat_param,
                                                                                      task_count))
                task_type = taskStatType.get(task_stat_type)
                self.client.LogAuto("task_seven_id is {} task_type is {}".format(task_seven_id, task_type))
                if task_type == "RADAR_EVENT_FINISH_BY_ID":
                    self.client.LogAuto("***** radar_task do_radar_default_task")
                    self.client.radar_task.do_radar_default_task()
                elif task_type == "KILL_ARMY_POWER":
                    self.client.LogDbg("***** scene_task addCastleTroop")
                    self.client.scene_task.addCastleTroop(target_uid=self.castle_uid)
                elif task_type == "CITY_PVE_ONHOOK_SPEED_COUNT":
                    self.client.LogAuto("***** pve_battle_task getCityPveOnhookAddSpeedReward")
                    self.client.pve_battle_task.getCityPveOnhookAddSpeedReward()
                elif task_type == "CITY_PVE_PASS_COUNT":
                    self.client.LogAuto("***** pve_battle_task do_city_pve_battle")
                    self.client.pve_battle_task.do_city_pve_battle()
                elif task_type == "ADD_POWER":
                    self.client.LogAuto("***** city_task build_or_upgrade_build")
                    self.client.city_task.build_or_upgrade_build(True)
                elif task_type == "SCENE_TOTAL_COLLECT_RESOURCE":
                    self.client.LogDbg("***** scene_task addResTroopTimes")
                    self.client.scene_task.addResTroopTimes(res_type=task_seven_stat_param_1)
                elif task_type == "EQUIP_OWN_QUALITY_AND_RANK_LV":
                    self.client.LogAuto("***** hero_task up_hero_equip_lv")
                    self.client.hero_task.up_hero_equip_lv()
                elif task_type == "EQUIP_WEAR_QUALITY":
                    self.client.LogAuto("***** hero_task up_hero_equip_lv")
                    self.client.hero_task.up_hero_equip_lv()
                elif task_type == "EQUIP_OWN_EXCLUSIVE_AND_LV":
                    self.client.LogAuto("***** hero_task up_hero_equip_lv")
                    self.client.hero_task.up_hero_equip_lv()
                elif task_type == "RADAR_EVENT_FINISH":
                    self.client.LogAuto("***** radar_task do_radar_default_task")
                    self.client.radar_task.do_radar_times()
                elif task_type == "START_TRAIN_ARMY_TYPE":
                    self.client.LogAuto("***** army_task train_army_by_type")
                    if task_seven_stat_param_2:
                        self.client.army_task.train_army_by_type(task_seven_stat_param_1, army_lv=task_seven_stat_param_2, army_num=task_count, is_fast=True)
                    else:
                        self.client.army_task.train_army_by_type(task_seven_stat_param_1, army_num=task_count, is_fast=True)
                elif task_type == "TECHNOLOGY_POWER":
                    self.client.LogAuto("***** tech_task randomResearchTech")
                    self.client.tech_task.randomResearchTech()
                elif task_type == "CITY_PVE_ONHOOK_ACCUMULATE_TIME":
                    self.client.LogAuto("***** pve_battle_task getCityPveOnhookAddSpeedReward")
                    self.client.pve_battle_task.getCityPveOnhookAddSpeedReward()
                elif task_type == "EQUIP_OWN_QUALITY_AND_LV":
                    self.client.LogAuto("***** hero_task up_hero_equip_lv")
                    self.client.hero_task.up_hero_equip_lv()
                elif task_type == "HERO_STAR_HERO_COUNT":
                    self.client.LogAuto("***** hero_task update_hero_star_lv")
                    self.client.hero_task.update_hero_star_lv(task_seven_stat_param_1)
                elif task_type == "MONSTER_KILL_TYPE_AND_GREATER_LEVEL":
                    self.client.LogAuto("***** scene_task addMonsterTroopTimes")
                    self.client.scene_task.addMonsterTroopTimes(task_count, task_seven_stat_param_2)
                elif task_type == "RECRUIT_TOTLE_COUNT":
                    self.client.LogAuto("***** scene_task addMonsterTroopTimes")
                    self.client.scene_task.addMonsterTroopTimes(task_count, task_seven_stat_param_2)
                elif task_type == "HERO_MAX_LEVEL":
                    self.client.LogAuto("***** hero_task update_hero_lv")
                    # 英雄升级
                    self.client.hero_task.update_hero_lv(task_seven_stat_param_1, task_count)
                elif task_type == "HERO_QUALITY_COUNT":
                    # 去抽奖
                    self.client.LogAuto("***** hero_task recruit_times")
                    self.client.hero_task.recruit_times(task_count)
                    # 英雄升级
                    self.client.hero_task.update_hero_lv(task_seven_stat_param_1, task_count)
                elif task_type == "PVE_WIN":
                    self.client.LogDbg("***** scene_task addCastleTroop")
                    self.client.scene_task.addCastleTroop(target_uid=self.castle_uid)
                else:
                    self.client.LogAuto("*************** to add {} ******".format(task_seven_id))

        if self.task_to_do_player_mile_stone:
            if task_type_id in [100, 8]:
                task_eight_id = random.choice(self.task_to_do_player_mile_stone)
                task_stat_type = self.table_task.get(task_eight_id).statType
                task_stat_param = self.table_task.get(task_eight_id).statParam
                task_count = self.table_task.get(task_eight_id).count
                if task_stat_param:
                    task_eight_stat_param_1 = task_stat_param[0]
                    if len(task_stat_param) >= 2:
                        task_eight_stat_param_2 = task_stat_param[1]
                    else:
                        task_eight_stat_param_2 = 0
                else:
                    task_eight_stat_param_1 = 0
                    task_eight_stat_param_2 = 0
                self.client.LogAuto(
                    "task_to_do_eight task_id is {} task_stat_type is {}, task_stat_param is {}, task_count is {}".format(task_eight_id, task_stat_type, task_stat_param,
                                                                                      task_count))
                task_type = taskStatType.get(task_stat_type)
                self.client.LogAuto("task_eight_id is {} task_type is {}".format(task_eight_id, task_type))
                self.client.LogAuto("*************** to add {} ******".format(task_eight_id))

        if self.task_to_do_alliance_player:
            if task_type_id in [100, 9]:
                task_nine_id = random.choice(self.task_to_do_alliance_player)
                task_stat_type = self.table_task.get(task_nine_id).statType
                task_stat_param = self.table_task.get(task_nine_id).statParam
                task_count = self.table_task.get(task_nine_id).count
                if task_stat_param:
                    task_nine_stat_param_1 = task_stat_param[0]
                    if len(task_stat_param) >= 2:
                        task_eight_stat_param_2 = task_stat_param[1]
                    else:
                        task_eight_stat_param_2 = 0
                else:
                    task_nine_stat_param_1 = 0
                    task_nine_stat_param_2 = 0
                self.client.LogAuto(
                    "task_to_do_nine task_id is {} task_stat_type is {}, task_stat_param is {}, task_count is {}".format(task_nine_id, task_stat_type, task_stat_param,
                                                                                      task_count))
                task_type = taskStatType.get(task_stat_type)
                self.client.LogAuto("task_nine_id is {} task_type is {}".format(task_nine_id, task_type))
                self.client.LogAuto("*************** to add {} ******".format(task_nine_id))

        if self.task_to_do_alliance_day:
            if task_type_id in [100, 501]:
                task_501_id = random.choice(self.task_to_do_alliance_day)
                task_stat_type = self.table_task.get(task_501_id).statType
                task_stat_param = self.table_task.get(task_501_id).statParam
                task_count = self.table_task.get(task_501_id).count
                if task_stat_param:
                    task_501_stat_param_1 = task_stat_param[0]
                    if len(task_stat_param) >= 2:
                        task_501_stat_param_2 = task_stat_param[1]
                    else:
                        task_501_stat_param_2 = 0
                else:
                    task_501_stat_param_1 = 0
                    task_501_stat_param_2 = 0
                self.client.LogAuto(
                    "task_to_do_501 task_id is {} task_stat_type is {}, task_stat_param is {}, task_count is {}".format(task_501_id, task_stat_type, task_stat_param,
                                                                                      task_count))
                task_type = taskStatType.get(task_stat_type)
                self.client.LogAuto("task_501_id is {} task_type is {}".format(task_501_id, task_type))
                self.client.LogAuto("*************** to add {} ******".format(task_501_id))

        if self.task_to_do_alliance_week:
            if task_type_id in [100, 502]:
                task_502_id = random.choice(self.task_to_do_alliance_week)
                task_stat_type = self.table_task.get(task_502_id).statType
                task_stat_param = self.table_task.get(task_502_id).statParam
                task_count = self.table_task.get(task_502_id).count
                if task_stat_param:
                    task_502_stat_param_1 = task_stat_param[0]
                    if len(task_stat_param) >= 2:
                        task_502_stat_param_2 = task_stat_param[1]
                    else:
                        task_502_stat_param_2 = 0
                else:
                    task_502_stat_param_1 = 0
                    task_502_stat_param_2 = 0
                self.client.LogAuto(
                    "task_to_do_502 task_id is {} task_stat_type is {}, task_stat_param is {}, task_count is {}".format(task_502_id, task_stat_type, task_stat_param,
                                                                                      task_count))
                task_type = taskStatType.get(task_stat_type)
                self.client.LogAuto("task_502_id is {} task_type is {}".format(task_502_id, task_type))
                self.client.LogAuto("*************** to add {} ******".format(task_502_id))

        if self.task_to_do_alliance_mileStone:
            if task_type_id in [100, 503]:
                task_503_id = random.choice(self.task_to_do_alliance_mileStone)
                task_stat_type = self.table_task.get(task_503_id).statType
                task_stat_param = self.table_task.get(task_503_id).statParam
                task_count = self.table_task.get(task_503_id).count
                if task_stat_param:
                    task_503_stat_param_1 = task_stat_param[0]
                    if len(task_stat_param) >= 2:
                        task_503_stat_param_2 = task_stat_param[1]
                    else:
                        task_503_stat_param_2 = 0
                else:
                    task_503_stat_param_1 = 0
                    task_503_stat_param_2 = 0
                self.client.LogAuto(
                    "task_to_do_503 task_id is {} task_stat_type is {}, task_stat_param is {}, task_count is {}".format(task_503_id, task_stat_type, task_stat_param,
                                                                                      task_count))
                task_type = taskStatType.get(task_stat_type)
                self.client.LogAuto("task_503_id is {} task_type is {}".format(task_503_id, task_type))
                self.client.LogAuto("*************** to add {} ******".format(task_503_id))

        if self.task_to_do_alliance_course:
            if task_type_id in [100, 504]:
                task_504_id = random.choice(self.task_to_do_alliance_course)
                task_stat_type = self.table_task.get(task_504_id).statType
                task_stat_param = self.table_task.get(task_504_id).statParam
                task_count = self.table_task.get(task_504_id).count
                if task_stat_param:
                    task_504_stat_param_1 = task_stat_param[0]
                    if len(task_stat_param) >= 2:
                        task_504_stat_param_2 = task_stat_param[1]
                    else:
                        task_504_stat_param_2 = 0
                else:
                    task_504_stat_param_1 = 0
                    task_504_stat_param_2 = 0
                self.client.LogAuto(
                    "task_to_do_504 task_id is {} task_stat_type is {}, task_stat_param is {}, task_count is {}".format(task_504_id, task_stat_type, task_stat_param,
                                                                                      task_count))
                task_type = taskStatType.get(task_stat_type)
                self.client.LogAuto("task_504_id is {} task_type is {}".format(task_504_id, task_type))
                self.client.LogAuto("*************** to add {} ******".format(task_504_id))

        if self.task_to_do_mile_stone:
            if task_type_id in [100, 1000]:
                task_1000_id = random.choice(self.task_to_do_mile_stone)
                task_stat_type = self.table_task.get(task_1000_id).statType
                task_stat_param = self.table_task.get(task_1000_id).statParam
                task_count = self.table_task.get(task_1000_id).count
                if task_stat_param:
                    task_1000_stat_param_1 = task_stat_param[0]
                    if len(task_stat_param) >= 2:
                        task_1000_stat_param_2 = task_stat_param[1]
                    else:
                        task_1000_stat_param_2 = 0
                else:
                    task_1000_stat_param_1 = 0
                    task_1000_stat_param_2 = 0
                self.client.LogAuto(
                    "task_to_do_1000 task_id is {} task_stat_type is {}, task_stat_param is {}, task_count is {}".format(task_1000_id, task_stat_type, task_stat_param,
                                                                                      task_count))
                task_type = taskStatType.get(task_stat_type)
                self.client.LogAuto("task_1000_id is {} task_type is {}".format(task_1000_id, task_type))
                self.client.LogAuto("*************** to add {} ******".format(task_1000_id))


    def task_chapter_one(self):
        self.client.LogDbg("task_chapter_one")
        self.client.city_task.build_build(119, 1)
        # self.client.city_task.build_build(119, 2)
        # self.client.city_task.build_build(119, 3)
        # self.client.city_task.build_build(159, 1)        


    def do_chapter_task(self, task_id, processed_tasks=None):
        """
        执行指定任务及其所有未完成的前置任务（递归处理依赖）
        
        参数:
            task_id (str/int): 要执行的任务ID
            processed_tasks (set): 已处理的任务ID集合（用于检测循环依赖）
            
        异常:
            ValueError: 任务ID无效
            RuntimeError: 检测到循环依赖
            Exception: 任务执行失败
        """
        # 初始化已处理任务集合
        if processed_tasks is None:
            processed_tasks = set()
            
        # 1. 循环依赖检测
        if task_id in processed_tasks:
            raise RuntimeError(f"检测到循环依赖，任务 {task_id} 的前置任务链形成环路")
        processed_tasks.add(task_id)
        
        try:
            # 3. 检查当前任务状态（避免重复执行）
            current_status = self.get_task_status(task_id)
            if current_status == 'completed':
                print(f"任务 {task_id} 已完成，无需执行")
                return            
            # 获取前置任务列表
            prerequisites = self.table_task.get(task_id).taskneed
            if not prerequisites:
                print(f"任务 {task_id} 无前置任务")
            else:
                print(f"任务 {task_id} 的前置任务: {prerequisites}")
            
            # 5. 递归处理前置任务
            for pre_task_id in prerequisites:
                pre_status = self.get_task_status(pre_task_id)
                if pre_status != 'completed':
                    print(f"开始处理前置任务 {pre_task_id} -> 主任务 {task_id}")
                    self.do_chapter_task(pre_task_id, processed_tasks.copy())  # 传递副本避免污染当前集合
                else:
                    print(f"前置任务 {pre_task_id} 已完成")
                    
            # 6. 执行当前任务并验证结果
            print(f"开始执行任务 {task_id}")
            try:
                # if task_id == 40117:
                #     self.client.LogDbg("***************40117******")
                #     self.client.cheat_task.forceChangeBuildLv(100, 2)
                #     self.client.city_task.up_all_lv_0_build()
                #     self.client.city_task.unlock_area_speed_up()
                  
                self.execute_task(task_id)
                # if task_id == 40105:
                #     self.client.city_task.BuildBuilding(100, 1, is_fast=True)
                #     self.client.city_task.unlock_area_speed_up() 
                # elif task_id == 40108:                    
                #     self.client.city_task.unlock_area_speed_up()               

            except Exception as e:
                raise RuntimeError(f"任务 {task_id} 执行过程发生异常: {str(e)}")
            
            # 7. 严格验证任务状态（新增核心校验）
            post_status = self.get_task_status(task_id)
            if post_status != 'completed':
                error_msg = f"任务 {task_id} 执行失败！预期状态: completed, 实际状态: {post_status}"
                print(error_msg)
                raise RuntimeError(error_msg)
                
            print(f"任务 {task_id} 执行成功，状态已验证")
            
        except Exception as e:
            print(f"处理任务 {task_id} 时发生错误: {str(e)}")
            raise  # 重新抛出异常供上层处理
            
        finally:
            # 7. 清理已处理集合（允许其他依赖链处理）
            processed_tasks.discard(task_id)

    def get_task_status(self, task_id):
        """
        获取前置任务状态
        """
        self.check_all_task()
        if task_id in self.chapter_done_list:
            return 'completed'
        else:
            return 'not_completed'





































































