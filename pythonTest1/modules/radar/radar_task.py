# -*- coding: utf-8 -*-
"""
@file   radar_task.py
@brief:
"""
import random
import time

from localData.errDef import GameErrIds
from modules.radar.radar_def import RadarType, ChallengeRefreshEventList, RadarTypeDict, SPELL_TASK_KILL_MONSTER
from modules.common.Types import get_radar_info
from modules.common.Types import Tables


class RadarTask():
    """雷达任务"""
    _shared_table_radar = None

    def __init__(self, client):
        self.client = client

        self.table_radar = self.get_shared_radar()
        self.cur_radar_type = "CONNECT_TASK"   # 当前事件
        self.cur_radar_type_id = 1          # 当前事件类型ID
        self.do_random_event = True         # 是否做随机任务
        self.cur_even_id = 0        # 当前挑战的事件ID
        self.is_init_radar_events = False  # 初始化雷达事件
        self.radarEvents = {}       # 初始radarEvents
        self.radar_event_dic = {}   # 所有的radarEvents，根据类型进行分类

        self.set_global_spro = False    # 设置全局推送接收
        self.complete_event_list = []     # 已完成的任务列表

        self.to_do_event_list = []
        self.to_commit_event_list = []
        self.to_remove_even_list = []
        self.is_add_new_radar_event = False  # 是否新增雷达事件

        self.enter_scene = False

    def set_radar_global_sync(self):
        if not self.set_global_spro:
            if "syncPlayerInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPlayerInfo")
                self.client.global_sync_key_list.append("radarEvents")
                if "item" not in self.client.global_sync_pro_list:
                    self.client.global_sync_key_list.append("item")
                self.client.global_sync_key_list.append("lordKillNormalMonsterStat")
            else:
                if "radarEvents" not in self.client.global_sync_pro_list:
                    self.client.global_sync_key_list.append("radarEvents")
                if "item" not in self.client.global_sync_pro_list:
                    self.client.global_sync_key_list.append("item")

        self.set_global_spro = True

    @classmethod
    def get_shared_radar(cls):
        if cls._shared_table_radar is None:
            cls._shared_table_radar = Tables.get_shared_table_radar_config()
        return cls._shared_table_radar

    def init_radar_events(self):
        """
        初始化雷达事件
        """
        self.radarEvents = self.client.sync_data.radarEvents
        self.set_radar_global_sync()

    def add_radar_event(self, event_info):
        """
        增加雷达事件
        @param event_info:
        """
        event_id = list(event_info.keys())[0]
        if event_id not in self.radarEvents:
            self.radarEvents[event_id] = event_info[event_id]
        self.client.LogDbg("After add_radar_event radarEvents is {}".format(self.radarEvents))

    def changes_radar_event(self, event_info):
        """
        修改雷达事件
        @param event_info:
        """
        self.client.LogDbg("In changes_radar_event event_info is {}".format(event_info))
        event_id = list(event_info.keys())[0]
        if event_id in self.radarEvents:
            # self.client.LogDbg("event_id {} in self.radarEvents".format(self.radarEvents))
            # self.client.LogDbg("Before changes_radar_event radarEvents is {}".format(self.radarEvents))
            self.radarEvents[event_id] = event_info[event_id]
            # self.client.LogDbg("After changes_radar_event radarEvents is {}".format(self.radarEvents))
        # else:
        #     self.client.LogDbg("event_id {} not in self.radarEvents".format(self.radarEvents))

    def del_radar_event(self, event_info):
        """
        删除雷达事件
        @param event_info:
        """
        event_id = event_info.get("radarEvents").get("removes")[0]
        if event_id in self.radarEvents:
            del self.radarEvents[event_id]

    def getRadarReward(self, event_id, id_index):
        sproto_name = "getRadarReward"
        msg = {
              "eventId": event_id,
              "id": id_index
            }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, sync_pro="syncPlayerInfo", sync_key="radarEvents",
                                                       ignoreErrs=[GameErrIds.PLACE_OBJ_FAIL,
                                                                   GameErrIds.PLACE_CASTLE_FAIL,
                                                                   GameErrIds.IN_RALLY,
                                                                   GameErrIds.CAN_NOT_FIND_OBJ,
                                                                   ])
        self.client.LogDbg(
            "getRadarReward res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt, sproto_info

    def upStrengthLevel(self):
        """
        提升实力等级
        @return:
        """
        sproto_name = "upStrengthLevel"
        msg = {
            }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, sync_pro="syncPlayerInfo", sync_key="radarBase",
                                                       ignoreErrs=[GameErrIds.PLACE_OBJ_FAIL,
                                                                   GameErrIds.PLACE_CASTLE_FAIL,
                                                                   GameErrIds.IN_RALLY,
                                                                   GameErrIds.CAN_NOT_FIND_OBJ,
                                                                   ])
        self.client.LogAuto(
            "upStrengthLevel res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt

    def get_radar_event(self):
        """
        添加、获取雷达信息
        """
        if not self.is_init_radar_events:
            self.init_radar_events()
            self.is_init_radar_events = True

        if self.do_random_event:
            self.cur_radar_type = random.choice(list(RadarType.keys()))
            self.cur_radar_type_id = RadarType.get(self.cur_radar_type)
            self.client.LogDbg("cur_radar_type is {}".format(self.cur_radar_type))

        self.add_new_radar_events(self.cur_radar_type)
        # 开始之前，先请求下所有推送
        # self.client.RecvSyncInfo(sync_pro="syncPlayerInfo", is_recv_all=True)
        self.to_do_event_list, self.to_commit_event_list, self.radar_event_dic, radar_special_event = self.client.sync_data.get_radar_events(req_new=True,
                                                                                                  target_event_type=RadarType.get(
                                                                                                      self.cur_radar_type))
        self.client.LogDbg("to_do_event_list is {}, to_commit_event_list is {}".format(self.to_do_event_list, self.to_commit_event_list))
        self.client.LogDbg("radar_event_dic is {}".format(self.radar_event_dic))

    def commit_radar_events(self):
        if self.to_commit_event_list:
            event_info = random.choice(self.to_commit_event_list)
            event_id = event_info.get("eventId")
            id_index = event_info.get("id")
            res_pkt, sproto_info = self.getRadarReward(event_id, id_index)
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                self.complete_event_list.append(id_index)
                self.client.LogAuto("complete num is {} complete_event_list is {}".format(len(self.complete_event_list),
                                                                                          self.complete_event_list))

    def challenge_even(self):
        """
        挑战事件
        """
        if not self.is_init_radar_events:
            self.init_radar_events()
            self.is_init_radar_events = True

        if self.do_random_event:
            self.cur_radar_type = random.choice(list(RadarType.keys()))
            self.cur_radar_type_id = RadarType.get(self.cur_radar_type)
            self.client.LogDbg("cur_radar_type is {}".format(self.cur_radar_type))
        # 开始之前，先请求下所有推送
        radar_event_list, radar_commit_list, self.radar_event_dic, radar_special_event = self.client.sync_data.get_radar_events(req_new=True, target_event_type=RadarType.get(self.cur_radar_type))
        self.add_new_radar_events(self.cur_radar_type)
        if radar_commit_list:
            self.client.LogAuto("Now radar_commit_list is {}".format(radar_commit_list))
        if radar_event_list:
            self.client.LogDbg("Now radar_event_list is {}".format(radar_event_list))
            event_info = random.choice(radar_event_list)
            self.client.LogDbg("event_info is {}".format(event_info))
            obj_id = event_info.get("sceneObjId")
            event_id = event_info.get("eventId")

            event_id_str = str(event_id)
            is_radar = False
            if event_id_str.isdigit():
                event_type = int(event_id_str[0])
                if event_type in [3, 5]:
                    self.client.LogDbg("*********** obj_id is {}".format(obj_id))
                    is_radar = True

            res_pkt = self.client.scene_task.addMonsterTroop(target_id=obj_id, is_radar=is_radar)
            self.client.LogDbg("addMonsterTroop res_pkt is {}".format(res_pkt))
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                self.client.LogDbg("addMonsterTroop Success eventId {}:{}".format(event_id, obj_id))
            elif res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
                self.client.LogDbg("TROOP_MAX_QUEUE")
                self.client.scene_task.speed_up_all_troop(10)
            elif res_pkt.get("err") == 511:
                self.client.LogDbg("addMonsterTroop err code {}".format(511))
        else:
            self.client.heart_task.change_server_time(3600*8)
        # 作弊增加雷达事件
        # even_count = len(radar_event_list)
        # self.client.LogDbg("even_count is {}".format(even_count))
        # if even_count < 1:
        #     random_type = random.choice(list(RadarTypeDict.keys()))
        #     even_list = RadarTypeDict.get(random_type)
        #     self.client.LogDbg("random_type is {}".format(random_type))
        #     self.cur_even_id = random.choice(even_list)
        #     self.client.cheat_task.addNewRadarEvent(self.cur_even_id)
        #     # self.client.cheat_task.radarRefresh()
        #     # self.client.RecvSyncInfo(sync_pro="syncPlayerInfo", sync_key="radarEvents", is_recv_all=True)
        if radar_commit_list:
            # event_info = random.choice(radar_commit_list)
            event_info = random.choice(radar_commit_list)
            # for event_info in event_info_dic.values():
            # self.client.LogDbg("getRadarReward event_info is {}".format(event_info))
            event_id = event_info.get("eventId")
            id_index = event_info.get("id")
            res_pkt, sproto_info = self.getRadarReward(event_id, id_index)
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                self.complete_event_list.append(id_index)
                self.client.LogAuto("complete num is {} complete_event_list is {}".format(len(self.complete_event_list), self.complete_event_list))
                # self.client.RecvSyncInfo(sync_pro="syncPlayerInfo", is_recv_all=True)

    def add_new_radar_events(self, event_type):
        """
        @param event_type:
        @return:
        """
        event_type_id = RadarType.get(event_type)
        event_dic = self.radar_event_dic.get(event_type_id)
        self.client.LogDbg("event_type_id is {} event_dic is {}".format(event_type_id, event_dic))
        if not self.radar_event_dic.get(event_type_id):
            self.client.LogDbg("Run in add_new_radar_events 111")
            even_list = RadarTypeDict.get(event_type)
            if event_type == 4:
                event_id = random.choice(even_list)
                self.client.cheat_task.addNewRadarEvent(event_id)
            else:
                for event_id in even_list:
                    self.client.cheat_task.addNewRadarEvent(event_id)
            self.is_add_new_radar_event = False

        elif self.is_add_new_radar_event:
            self.client.LogDbg("Run in add_new_radar_events 222 {}".format(self.radarEvents))
            event_len = len(self.radarEvents)
            self.client.LogDbg("event_len is {}".format(event_len))
            if event_len > 20:
                if not self.do_random_event:
                    self.is_add_new_radar_event = False
                # time.sleep(600)
                return
            even_list = RadarTypeDict.get(event_type)
            for event_id in even_list:
                self.client.cheat_task.addNewRadarEvent(event_id)
            if not self.do_random_event:
                self.is_add_new_radar_event = False

    def finishRadarGame(self, obj_id):
        """
        完成雷达任务
        @return:
        """
        sproto_name = "finishRadarGame"
        msg = {
            "sceneObjId": obj_id
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, sync_pro="syncPlayerInfo",
                                                       sync_key="radarEvents",
                                                       ignoreErrs=[GameErrIds.PLACE_OBJ_FAIL,
                                                                   GameErrIds.PLACE_CASTLE_FAIL,
                                                                   GameErrIds.IN_RALLY,
                                                                   GameErrIds.CAN_NOT_FIND_OBJ,
                                                                   ])
        self.client.LogDbg(
            "finishRadarGame res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt, sproto_info

    def challenge_even_by_step(self, day_task=False):
        """
        不使用作弊命令，完成雷达事件
        """
        self.client.LogDbg("Run in challenge_even_by_step")
        if not self.is_init_radar_events:
            self.init_radar_events()
            self.is_init_radar_events = True
        # if not self.set_global_spro:
        #     if "syncPlayerInfo" not in self.client.global_sync_pro_list:
        #         self.client.global_sync_pro_list.append("syncPlayerInfo")
        #         self.client.global_sync_key_list.append("radarEvents")
        #     self.set_global_spro = True
        radar_event_list, radar_commit_list, self.radar_event_dic, radar_special_event = self.client.sync_data.get_radar_events(req_new=True)
        self.client.LogDbg("radar_event_dic is {}".format(self.radar_event_dic))
        self.client.LogDbg("radar_commit_list is {}".format(radar_commit_list))
        if radar_commit_list:
            event_info = random.choice(radar_commit_list)
            # for event_info in event_info_dic.values():
            # self.client.LogDbg("getRadarReward event_info is {}".format(event_info))
            event_id = event_info.get("eventId")
            id_index = event_info.get("id")
            res_pkt, sproto_info = self.getRadarReward(event_id, id_index)
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                self.complete_event_list.append(id_index)
                self.client.LogAuto("complete num is {} complete_event_list is {}".format(len(self.complete_event_list),
                                                                                          self.complete_event_list))
        # 获取非空的雷达任务
        if self.radar_event_dic:
            non_empty_radar = [key for key, value in self.radar_event_dic.items() if value]
            # 从非空键中随机选择一个
            radar_type = random.choice(non_empty_radar)
            # 获取随机到的雷达任务
            radar_info_list = self.radar_event_dic[radar_type]
            to_do_radar_info = random.choice(radar_info_list)
            self.client.LogDbg("to_do_radar_info is {}".format(to_do_radar_info))
            scene_obj_id = to_do_radar_info.get("sceneObjId")
            self.client.LogDbg(
                "return ..... all_self_troop_target is {}".format(self.client.sync_data.all_self_troop_target))
            self.client.LogDbg("return ..... self.radar_event_dic is {}".format(self.radar_event_dic))
            self.client.LogDbg("scene_obj_id is {}".format(scene_obj_id))
            self.client.LogDbg("all_self_troop_target.values is {}".format(self.client.sync_data.all_self_troop_target.values()))
            if scene_obj_id not in self.client.sync_data.all_self_troop_target.values():
                self.client.LogDbg("Run in  ***** 1")
                self.do_radar_event(to_do_radar_info)
            else:
                self.client.LogDbg("Run in  ***** 2")
                self.client.cheat_task.radarRefresh()
            # else:
            #     wait_time = 0
            #     while scene_obj_id in self.client.sync_data.all_self_troop_target.values() and wait_time <= 5:
            #         self.client.heart_task.WaitConfirmNetMsg()
            #         wait_time += 1
            #         self.client.LogDbg("Wait other radar task end")
            # self.client.LogDbg("Run after while")
        else:
            # 调时间刷雷达事件
            # self.client.Stop_user()
            if not day_task:
                self.client.heart_task.change_server_time(3600 * 8)
            # self.client.cheat_task.radarRefresh()
            # self.client.RecvSyncInfo(sync_pro="syncAllianceInfo", sync_key="radarEvents")

    def do_radar_event(self, event_info):
        self.client.LogDbg("all_self_troop is {}".format(self.client.sync_data.all_self_troop))
        self.client.LogDbg("event_info is {}".format(event_info))
        obj_id = event_info.get("sceneObjId")
        event_id = event_info.get("eventId")

        # event_id_str = str(event_id)
        event_type = 1
        is_radar = False
        is_connect = False
        event_sub_type = self.table_radar.get(event_id).subType
        self.client.LogDbg("event_sub_type is {}".format(event_sub_type))
        if event_sub_type in [3, 4]:
            self.client.LogDbg("*********** obj_id is {}".format(obj_id))
            is_radar = True
            if event_sub_type == 4:
                is_connect = True
        if is_radar:
            time.sleep(1)
            self.client.LogDbg("WaitConfirmNetMsg radar_troop is {}".format(self.client.sync_data.radar_troop))
            wait_time = 0
            while self.client.sync_data.radar_troop and wait_time <= 5:
                self.client.heart_task.heartBeat()
                wait_time += 1
                self.client.LogDbg("Wait other radar task end")
        res_pkt = self.client.scene_task.addMonsterTroop(target_id=obj_id, is_radar=is_radar)
        self.client.LogDbg("addMonsterTroop res_pkt is {}".format(res_pkt))
        if res_pkt.get("err") == GameErrIds.SUCCESS:
            self.client.LogDbg("addMonsterTroop Success eventId {}:{}".format(event_id, obj_id))
            if is_connect:
                time.sleep(4)
                self.finishRadarGame(obj_id)
            if not is_radar:
                if self.client.sync_data.troop_can_speed_up:
                    troop_id = random.choice(self.client.sync_data.troop_can_speed_up)
                    self.client.LogDbg("troop_id is {}".format(troop_id))
                    self.client.scene_task.troopSpeedUp(troop_id, loop_times=10)
            # if event_type == 5:
            #     self.finishRadarGame(obj_id)
            # self.client.LogAuto("finishRadarGame {}".format(event_id))
        elif res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
            self.client.LogDbg("TROOP_MAX_QUEUE")
            self.client.LogDbg("all_self_troop is {}".format(self.client.sync_data.all_self_troop))
            # self.client.scene_task.speed_up_all_troop(10)
        elif res_pkt.get("err") == GameErrIds.NO_OBJ:
            self.client.LogDbg("addMonsterTroop err code {}".format(511))

    def do_radar_default_task(self, day_task=False):
        """
        完成雷达初始任务
        """
        cur_lv = self.client.sync_data.get_building_info(100)
        if cur_lv < 5:
            return
        if not self.enter_scene:
            self.client.scene_task.enterScene()
            self.enter_scene = True
        radar_event_list, radar_commit_list, radar_event_dic, radar_special_event = self.client.sync_data.get_radar_events(
            req_new=True)
        if radar_special_event:
            for radar_info in radar_special_event:
                self.do_radar_event(radar_info)
                time.sleep(1)
                self.client.scene_task.speed_up_all_troop()
                # if self.client.sync_data.troop_can_speed_up:
                #     troop_id = random.choice(self.client.sync_data.troop_can_speed_up)
                #     self.client.LogDbg("troop_id is {}".format(troop_id))
                #     self.client.scene_task.troopSpeedUp(troop_id, loop_times=2)
                # time.sleep(5)
        # 获取非空的雷达任务
        non_empty_radar = [key for key, value in radar_event_dic.items() if value]
        if not non_empty_radar:
            self.client.LogAuto("Do not have any radar, radar_event_dic is {}".format(radar_event_dic))
        self.client.radar_task.challenge_even_by_step(day_task)

    def do_build_item_radar(self):
        """
        完成道具雷达任务
        """
        self.init_radar_events()
        self.client.LogDbg("Run in do_build_item_radar")
        if not self.enter_scene:
            self.client.scene_task.enterScene()
            self.enter_scene = True
        radar_event_list, radar_commit_list, radar_event_dic, radar_special_event = self.client.sync_data.get_radar_events(
            req_new=True)
        if radar_special_event:
            self.client.LogDbg("Run in radar_special_event, radar_special_event is {}".format(radar_special_event))
            radar_count = len(radar_special_event)
            for radar_info in radar_special_event:
                self.client.LogDbg("radar_info is {}".format(radar_info))
                self.do_radar_event(radar_info)
                time.sleep(1)
                self.client.scene_task.speed_up_all_troop(10)
                # if self.client.sync_data.troop_can_speed_up:
                #     troop_id = random.choice(self.client.sync_data.troop_can_speed_up)
                #     self.client.LogDbg("troop_id is {}".format(troop_id))
                #     self.client.scene_task.troopSpeedUp(troop_id, loop_times=5)

            radar_event_list, radar_commit_list, radar_event_dic, radar_special_event = self.client.sync_data.get_radar_events(
                req_new=True)
            if radar_commit_list and radar_count <= len(radar_commit_list):
                for event_info in radar_commit_list:
                # event_info = random.choice(radar_commit_list)
                # for event_info in event_info_dic.values():
                # self.client.LogDbg("getRadarReward event_info is {}".format(event_info))
                    event_id = event_info.get("eventId")
                    id_index = event_info.get("id")
                    res_pkt, sproto_info = self.getRadarReward(event_id, id_index)
                    if res_pkt.get("err") == GameErrIds.SUCCESS:
                        self.complete_event_list.append(id_index)
                        self.client.LogAuto(
                            "complete num is {} complete_event_list is {}".format(len(self.complete_event_list),
                                                                                  self.complete_event_list))
                        
                        # get_build_item_count = self.client.backpack_task.get_build_item_count()
                        # if get_build_item_count:
                        #     for item_id in get_build_item_count:
                        #         self.client.city_task.produceDefenderPart(item_id=item_id)
                        #         for i in range(1, 5):
                        #             self.client.queue_task.speedupQueue(queue_cfg_id=16, item_id=130001, item_count=1)
            else:
                return self.do_build_item_radar()

        if radar_commit_list:
            for event_info in radar_commit_list:
                event_id = event_info.get("eventId")
                id_index = event_info.get("id")
                res_pkt, sproto_info = self.getRadarReward(event_id, id_index)
                if res_pkt.get("err") == GameErrIds.SUCCESS:
                    self.complete_event_list.append(id_index)
                    self.client.LogAuto(
                        "complete num is {} complete_event_list is {}".format(len(self.complete_event_list),
                                                                              self.complete_event_list))
        get_build_item_count = self.client.backpack_task.get_build_item_count()
        if get_build_item_count:
            for item_id in get_build_item_count:
                self.client.city_task.produceDefenderPart(item_id=item_id)
                for i in range(1, 5):
                    self.client.queue_task.speedupQueue(queue_cfg_id=16, item_id=130001, item_count=1)

    def do_radar_times(self, radar_times=1):
        lv_109 = self.client.sync_data.get_building_info(109)
        if not lv_109:
            self.client.city_task.BuildBuilding(109, 1, is_fast=True)
            self.client.alliance_task.createAndJoinAlliance(alliance_task=True)
        while radar_times > 0:
            self.do_radar_default_task()
            radar_times -= 1











