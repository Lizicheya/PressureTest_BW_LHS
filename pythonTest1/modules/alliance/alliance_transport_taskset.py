#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   allianceTransport_task.py
@Description:   联盟押镖任务相关请求
'''

from localData.errDef import GameErrIds
import random
import time
import json


class AllianceTransportTask:
    def __init__(self, client):
        """
        初始化 AllianceTransportTask。

        :param client: 已封装的客户端对象，包含 SendAndRecv 方法
        """
        self.client = client
        self.set_global_spro = False    # 是否设置全局同步
        self.role1_uid_list = []    # 护卫队列表
        self.train_list = []        # 列车列表
        self.req_first = True      # 是否第一次请求

    def set_alliance_transport_global_sync(self):
        """
        设置联盟押镖的全局同步。
        """
        if not self.set_global_spro:
            if "syncPlayerInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPlayerInfo")
                self.client.global_sync_key_list.append("allianceTransport")
            elif "allianceTransport" not in self.client.global_sync_key_list:
                self.client.global_sync_key_list.append("allianceTransport")
        self.set_global_spro = True

    def reqTrainSimpleInfo(self, status=None):
        """
        请求押镖简略信息
        @param status: 列车状态（TransportStatusEnum），默认为 None
        """
        sproto_name = "reqTrainSimpleInfo"
        msg = {}
        if status is not None:
            msg["status"] = status
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("reqTrainSimpleInfo res_pkt is {}".format(res_pkt))
        return res_pkt

    def reqTrainDetail(self, train_id):
        """
        请求列车详细信息
        @param train_id: 列车id
        """
        sproto_name = "reqTrainDetail"
        msg = {
            "trainId": train_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("reqTrainDetail res_pkt is {}".format(res_pkt))
        return res_pkt

    def appointConductor(self, train_id, uid):
        """
        任命车长
        @param train_id: 列车id
        @param uid: 玩家id
        """
        sproto_name = "appointConductor"
        msg = {
            "trainId": train_id,
            "uid": uid,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("appointConductor res_pkt is {}".format(res_pkt))
        return res_pkt

    def appointGuard(self, train_id, uid):
        """
        任命护卫
        @param train_id: 列车id
        @param uid: 玩家id
        """
        sproto_name = "appointGuard"
        msg = {
            "trainId": train_id,
            "uid": uid,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("appointGuard res_pkt is {}".format(res_pkt))
        return res_pkt

    def bookTrip(self, train_id, index):
        """
        报名搭乘
        @param train_id: 列车id
        @param index: 车厢索引
        """
        sproto_name = "bookTrip"
        msg = {
            "trainId": train_id,
            "index": index,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("bookTrip res_pkt is {}".format(res_pkt))
        return res_pkt

    def reqBookingInfo(self, train_id):
        """
        请求报名列表
        @param train_id: 列车id
        """
        sproto_name = "reqBookingInfo"
        msg = {
            "trainId": train_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("reqBookingInfo res_pkt is {}".format(res_pkt))
        return res_pkt

    def departure(self, train_id):
        """
        立即发车
        @param train_id: 列车id
        """
        sproto_name = "departure"
        msg = {
            "trainId": train_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("departure res_pkt is {}".format(res_pkt))
        return res_pkt

    def refreshTrainQuality(self, train_id):
        """
        刷新列车品质
        @param train_id: 列车id
        """
        sproto_name = "refreshTrainQuality"
        msg = {
            "trainId": train_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("refreshTrainQuality res_pkt is {}".format(res_pkt))
        return res_pkt

    def reqAppointConductorList(self, train_id):
        """
        请求列车长任命列表
        @param train_id: 列车id
        """
        sproto_name = "reqAppointConductorList"
        msg = {
            "trainId": train_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("reqAppointConductorList res_pkt is {}".format(res_pkt))
        return res_pkt

    def reqAppointGuardList(self, train_id):
        """
        请求护卫任命列表
        @param train_id: 列车id
        """
        sproto_name = "reqAppointGuardList"
        msg = {
            "trainId": train_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("reqAppointGuardList res_pkt is {}".format(res_pkt))
        return res_pkt

    def reqWantedPillagePlayer(self, record_id, timestamp, uid):
        """
        通缉掠夺玩家
        @param record_id: 运输记录id
        @param timestamp: 掠夺记录中的时间戳
        @param uid: 掠夺记录中的玩家id
        """
        sproto_name = "reqWantedPillagePlayer"
        msg = {
            "recordId": record_id,
            "timestamp": timestamp,
            "uid": uid,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("reqWantedPillagePlayer res_pkt is {}".format(res_pkt))
        return res_pkt

    def reqTransportRecord(self):
        """
        请求运输记录
        """
        sproto_name = "reqTransportRecord"
        msg = {}
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("reqTransportRecord res_pkt is {}".format(res_pkt))
        return res_pkt

    def reqPillageTrainsInfo(self):
        """
        请求抢夺列表
        """
        sproto_name = "reqPillageTrainsInfo"
        msg = {}
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        train_list = []
        self.client.LogDbg("reqPillageTrainsInfo res_pkt is {}".format(res_pkt))
        if res_pkt.get("err") == GameErrIds.SUCCESS:
            train_list = [
                            (entry["aid"], entry["trainId"]) 
                            for entry in res_pkt.get("result").get("info").values()
                        ]
        return train_list

    def reqTrainPillageDetail(self, train_id, aid):
        """
        请求列车掠夺详细信息
        @param train_id: 列车id
        @param aid: 列车所属联盟id
        """
        sproto_name = "reqTrainPillageDetail"
        msg = {
            "trainId": train_id,
            "aid": aid,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("reqTrainPillageDetail res_pkt is {}".format(res_pkt))
        return res_pkt
        

    def reqTrainPillageFightInfo(self, train_id, aid):
        """
        请求掠夺对战信息
        @param train_id: 列车id
        @param aid: 列车所属联盟id
        """
        sproto_name = "reqTrainPillageFightInfo"
        msg = {
            "trainId": train_id,
            "aid": aid,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("reqTrainPillageFightInfo res_pkt is {}".format(res_pkt))
        return res_pkt

    def pillageTrain(self, train_id, aid):
        """
        发起掠夺
        @param train_id: 列车id
        @param aid: 列车所属联盟id
        """
        sproto_name = "pillageTrain"
        msg = {
            "trainId": train_id,
            "aid": aid,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("pillageTrain res_pkt is {}".format(res_pkt))
        return res_pkt

    def reqPlayerPillageRecord(self):
        """
        请求掠夺记录
        """
        sproto_name = "reqPlayerPillageRecord"
        msg = {}
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        self.client.LogDbg("reqPlayerPillageRecord res_pkt is {}".format(res_pkt))
        return res_pkt

    def reqRefreshPillageTrains(self):
        """
        刷新掠夺列车列表
        """
        if self.req_first:
            self.reqPillageTrainsInfo()
            self.req_first = False
        sproto_name = "reqRefreshPillageTrains"
        msg = {}
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2,
                GameErrIds.NUM_NOT_ENOUGH,
            ]
        )
        train_list = []
        self.client.LogDbg("reqRefreshPillageTrains res_pkt is {}".format(res_pkt))
        if res_pkt.get("err") == GameErrIds.SUCCESS:        
            train_list = [
                            (entry["aid"], entry["trainId"]) 
                            for entry in res_pkt.get("result").get("info").values()
                        ]
        return train_list

    # =================封装相关的功能======================
    def appoint_all_aonductor(self):
        train_info = self.reqTrainSimpleInfo()
        if train_info.get("result").get("info"):
            self.train_list = list(train_info.get("result").get("info").keys())
            self.client.LogDbg("train_list is {}".format(self.train_list))
            self.client.alliance_task.arrangeFormation()
            self.client.alliance_task.get_alliance_leader()
            if self.client.alliance_task.alliance_leader == self.client.uid:
                # 联盟盟主进行任命列车长
                self.client.LogDbg("alliance_leader appointConductor  ******")
                member_list = self.client.sync_data.alliance_member_list
                self.client.LogDbg("member_list is {}".format(member_list))            
                for train_id, member_id in zip(self.train_list, member_list):
                    res_pkt = self.appointConductor(train_id, member_id)
                    self.client.LogDbg("appointConductor res_pkt is {}".format(res_pkt))
                time.sleep(60)

            else:
                time.sleep(60)

            train_info_dic = self.reqTrainSimpleInfo()

            train_info =  train_info_dic.get("result").get("info")
            self.role1_uid_list = [
                                passenger["uid"]
                                for train_info in train_info.values()                 # 遍历所有火车
                                for passenger in train_info["passengers"].values()    # 遍历所有乘客
                                if passenger["role"] == 1                             # 条件过滤
                            ]
            self.client.LogDbg("role1_uid_list is {}".format(self.role1_uid_list))
        # self.client.alliance_task.getAllianceMembers()
            
    def appoint_all_guard(self):
        self.client.LogDbg("appoint_all_guard role1_uid_list is {}".format(self.role1_uid_list))
        if self.client.uid in self.role1_uid_list:
            self.client.LogDbg("appointGuard ******")  
            self.client.alliance_task.arrangeFormation(14, team_index=1)
            self.client.alliance_task.arrangeFormation(14, team_index=2)
            self.client.alliance_task.arrangeFormation(14, team_index=3)
            member_list = self.client.sync_data.alliance_member_list
            guard_appiont_list = [x for x in member_list if x not in self.role1_uid_list]
            self.client.LogDbg("guard_appiont_list is {}".format(guard_appiont_list))
            for train_id, member_id in zip(self.train_list, guard_appiont_list):
                res_pkt = self.appointGuard(train_id, member_id)
                self.client.LogDbg("appointGuard res_pkt is {}".format(res_pkt))
        
            time.sleep(30)
        else:
            time.sleep(30)
        self.book_all_trip()
            
                
    def book_all_trip(self):  
        self.client.LogDbg("book_all_trip")  
        # self.client.alliance_task.get_alliance_leader()
        # 联盟盟主进行任命列车长
        # member_list = self.client.sync_data.alliance_member_list
        # train_info = self.reqTrainSimpleInfo()
        # train_list = list(train_info.get("result").get("info").keys())
        # self.client.LogDbg("train_list is {}".format(train_list))
        index_list = [1, 2, 3, 4]
        random_index = random.choice(index_list)
        self.client.LogDbg("train_list is {}".format(self.train_list))
        if self.train_list:
            random_train_id = random.choice(self.train_list)
            self.client.LogDbg("random_index is {}, random_train_id is {}".format(random_index, random_train_id))   
            self.bookTrip(random_train_id, random_index)
        self.client.alliance_task.arrangeFormation(16, team_index=1)
        self.client.alliance_task.arrangeFormation(16, team_index=2)
        self.client.alliance_task.arrangeFormation(16, team_index=3)

    
    def random_pillage_train(self):
        pillage_time = random.randint(5, 15)
        for i in range(pillage_time):
            random_num = random.randint(1, 3)
            if random_num == 1:
                pillage_train_list = self.reqPillageTrainsInfo()    
                if pillage_train_list:
                    aid, train_id = random.choice(pillage_train_list)
                    self.pillageTrain(train_id, aid)

            else:            
                pillage_train_list = self.reqRefreshPillageTrains()
                if pillage_train_list:
                    aid, train_id = random.choice(pillage_train_list)
                    self.pillageTrain(train_id, aid)
                else:
                    self.reqPillageTrainsInfo()
            time.sleep(60)   