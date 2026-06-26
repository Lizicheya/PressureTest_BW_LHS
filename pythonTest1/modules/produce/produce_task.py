#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   produce_task.py
'''
from localData.errDef import GameErrIds
import random
import time
import json
# from produce_def import *
from modules.produce.produce_def import *


class ProduceTask:
    def __init__(self, client):
        self.client = client
        self.set_global_spro = False    # 是否设置全局同步

    def set_produce_global_sync(self):
        if not self.set_global_spro:
            if "syncPlayerInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPlayerInfo")
                self.client.global_sync_key_list.append("produce")
            elif "produce" not in self.client.global_sync_key_list:
                self.client.global_sync_key_list.append("produce")
        self.set_global_spro = True

    def addProduceOrder(self, build_id=1611, order_cfg=2002, order_num=1, produce_num=1):
        """
        添加订单
        @param build_id: 建筑id
        @param order_cfg: 订单配置id
        @param order_num: 订单数量
        @param produce_num: 订单生产数量（用于士兵这种动态数值,其他填1）
        """
        sproto_name = "addProduceOrder"
        msg = {
            "buildId": build_id,
            "orderCfgId": order_cfg,
            "orderNum": order_num,
            "produceNum": produce_num,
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
        self.client.LogDbg("addProduceOrder res_pkt is {}".format(res_pkt))
        return res_pkt

    def cancelProduceOrder(self, build_id, order_id):
        """
        取消未开始的订单
        @param build_id: 建筑id
        @param order_id: 订单id
        """
        sproto_name = "cancelProduceOrder"
        msg = {
            "buildId": build_id,
            "orderId": order_id,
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
        self.client.LogDbg("cancelProduceOrder res_pkt is {}".format(res_pkt))
        return res_pkt

    def collectProduce(self, build_id, order_id):
        """
        收取订单
        @param build_id: 建筑id
        @param order_id: 订单id
        """
        sproto_name = "collectProduce"
        msg = {
            "buildId": build_id,
            "orderId": order_id,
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
        self.client.LogDbg("collectProduce res_pkt is {}".format(res_pkt))
        return res_pkt

    def unlockProduceSlot(self, build_id):
        """
        解锁槽位
        @param build_id: 建筑id
        """
        sproto_name = "unlockProduceSlot"
        msg = {
            "buildId": build_id,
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
        self.client.LogDbg("unlockProduceSlot res_pkt is {}".format(res_pkt))
        return res_pkt

    def produceUpgradeArmy(self, build_id, old_army_cfg_id, num):
        """
        升级部队
        @param build_id: 建筑id
        @param old_army_cfg_id: 升级前配置表id
        @param num: 数量
        """
        sproto_name = "produceUpgradeArmy"
        msg = {
            "buildId": build_id,
            "oldArmyCfgId": old_army_cfg_id,
            "num": num,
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
        self.client.LogDbg("produceUpgradeArmy res_pkt is {}".format(res_pkt))
        return res_pkt

    def cancelAllOrder(self, build_id):
        """
        取消所有订单
        @param build_id: 建筑id
        """
        sproto_name = "cancelAllOrder"
        msg = {
            "buildId": build_id,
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
        self.client.LogDbg("cancelAllOrder res_pkt is {}".format(res_pkt))
        return res_pkt

    def collectAllOrder(self, build_id):
        """
        收取所有订单
        @param build_id: 建筑id
        """
        sproto_name = "collectAllOrder"
        msg = {
            "buildId": build_id,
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
        self.client.LogDbg("collectAllOrder res_pkt is {}".format(res_pkt))
        return res_pkt
    
    def quickCollectAll(self):
        """
        收取所有订单
        """
        sproto_name = "quickCollectAll"
        msg = {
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
        self.client.LogDbg("quickCollectAll res_pkt is {}".format(res_pkt))
        return res_pkt
    

#  ==================== 封装功能
    def get_produce_info(self, build_id):
        """
        获取生产信息
        @param build_id: 建筑id
        @return: unlock_num, queue_cfg_id, order_num
        """
        produce_info_dic = self.client.sync_data.produce
        # self.client.LogDbg("produce_info_dic is {}".format(produce_info_dic))
        produce_info = produce_info_dic.get(build_id)
        self.client.LogDbg("produce_info is {}".format(produce_info))
        if produce_info:
            unlock_num = produce_info.get("unlockSlotNum")
            queue_cfg_id = produce_info.get("queueCfgId")
            orders = produce_info.get("orders")
            order_num = sum(1 for order in orders.values() if order['state'] != 3)  # len(produce_info.get("orders").values())
            self.client.LogDbg("unlock_num is {}, queue_cfg_id is {}, order_num is {}".format(unlock_num, queue_cfg_id, order_num))
            return unlock_num, queue_cfg_id, order_num
        else:
            return 0, 0, 0
        
    def get_collect_build_list(self):        
        """
        获取可收集建筑列表
        """
        builds_with_state_3 = []
        produce_info_dic = self.client.sync_data.produce
        self.client.LogDbg("produce_info_dic: {}".format(produce_info_dic))
        for build_id, build_info in produce_info_dic.items():
            if build_info:
                for order_id, order_info in build_info['orders'].items():
                    build_int = build_id // 10
                    if order_info['state'] == 3 and build_int in T1_build_list_res:
                        builds_with_state_3.append(build_id)
                        break  # 找到一个符合条件的订单后就不再检查其他订单
        self.client.LogDbg("builds_with_state_3 is {}".format(builds_with_state_3))
        return builds_with_state_3
    

    def get_update_build_list(self):
        """
        获取可升级建筑列表
        """
        builds_with_state_2 = []
        produce_info_dic = self.client.sync_data.produce
        for build_id, build_info in produce_info_dic.items():
            if build_info:
                for order_id, order_info in build_info['orders'].items():
                    build_int = build_id // 10
                    if order_info['state'] == 2 and build_int in T1_build_list_res:
                        builds_with_state_2.append(build_id)
                        break  # 找到一个符合条件的订单后就不再检查其他订单
        self.client.LogDbg("builds_with_state_2 is {}".format(builds_with_state_2))
        return builds_with_state_2
    
    def get_update_army_list(self):
        """
        获取可升级部队列表
        """
        builds_with_state_2 = []
        produce_info_dic = self.client.sync_data.produce
        for build_id, build_info in produce_info_dic.items():
            if build_info:
                for order_id, order_info in build_info['orders'].items():
                    build_int = build_id // 10
                    if order_info['state'] == 2 and build_int in T1_build_list_army:
                        builds_with_state_2.append(build_id)
                        break  # 找到一个符合条件的订单后就不再检查其他订单
        self.client.LogDbg("builds_with_state_2 is {}".format(builds_with_state_2))
        return builds_with_state_2
    
    def get_collect_army_list(self):
        """
        获取可收取部队列表
        """
        builds_with_state_3 = []
        produce_info_dic = self.client.sync_data.produce
        for build_id, build_info in produce_info_dic.items():
            if build_info:
                for order_id, order_info in build_info['orders'].items():
                    build_int = build_id // 10
                    if order_info['state'] == 3 and build_int in T1_build_list_army:
                        builds_with_state_3.append(build_id)
                        break  # 找到一个符合条件的订单后就不再检查其他订单
        self.client.LogDbg("builds_with_state_3 is {}".format(builds_with_state_3))
        return builds_with_state_3

    def get_build_lock_num(self, build_id, slot_num=7):
        """
        获取建筑解锁数量
        @param build_id: 建筑id
        @return: lock_num
        """
        lock_num = 0
        produce_info_dic = self.client.sync_data.produce
        # self.client.LogDbg("produce_info_dic is {}".format(produce_info_dic))
        produce_info = produce_info_dic.get(build_id)
        # self.client.LogDbg("produce_info is {}".format(produce_info))
        if produce_info:
            lock_num = slot_num - produce_info.get("unlockSlotNum")
            return lock_num
        else:
            return 0
        
    
    def add_all_res_build_produce(self):
        """
        生产所有资源
        """
        self.collect_all_res_build_produce()
        build_list = self.client.city_task.get_t1_build_list()
        self.client.LogDbg("add_all_res_build_produce build_list is {}".format(build_list))
        for build in build_list:
            build_int = build // 10
            order_cfg_id = ORDER_CFG_ID.get(build_int)            
            unlock_num, queue_cfg_id, order_num = self.get_produce_info(build)
            self.client.LogDbg("build_int is {}, order_cfg_id is {}, unlock_num is {}, queue_cfg_id is {}, order_num is {}".format(build_int, order_cfg_id, unlock_num, queue_cfg_id, order_num))
            for i in range(unlock_num - order_num + 1):
                self.addProduceOrder(build, order_cfg=order_cfg_id, order_num=1, produce_num=1)     

    def add_all_army_build_produce(self):
        """
        生产所有士兵
        """
        army_build_list = [1041, 1051]
        for build in army_build_list:
            build_int = build // 10
            order_cfg_id = ORDER_CFG_ID.get(build_int)            
            unlock_num, queue_cfg_id, order_num = self.get_produce_info(build)
            if build == 1041:
                produce_num = self.client.sync_data.army_train_max_battle
            else:
                if not self.client.sync_data.army_train_max_res:
                    produce_num = 1
                else:
                    produce_num = self.client.sync_data.army_train_max_res
            self.client.LogDbg("build is {}, order_cfg_id is {}, produce_num is {}, queue_cfg_id is {}, order_num is {}".format(build, order_cfg_id, produce_num, queue_cfg_id, order_num))
            for i in range(unlock_num - order_num + 1):
                self.addProduceOrder(build, order_cfg=order_cfg_id, order_num=1, produce_num=produce_num)          
                

    def collect_all_res_build_produce(self):
        """
        收集所有资源
        """
        self.client.LogDbg("collect_all_res_build_produce")
        builds_with_state_3 = self.get_collect_build_list()
        if builds_with_state_3:
            for build_id in builds_with_state_3:
                self.collectAllOrder(build_id)
                self.client.LogDbg("collectAllOrder build_id is {}".format(build_id))

    def collect_all_army_build_produce(self):
        """
        收集所有部队
        """
        builds_with_state_3 = self.get_collect_army_list()
        if builds_with_state_3:
            for build_id in builds_with_state_3:
                self.collectAllOrder(build_id)
                self.client.LogDbg("collectAllOrder build_id is {}".format(build_id))

    def unlock_all_res_build_produce(self):
        """
        解锁所有资源
        """
        build_list = self.client.city_task.get_t1_build_list()
        for build in build_list:                       
            lock_num = self.get_build_lock_num(build)
            for i in range(lock_num):
                self.unlockProduceSlot(build)

    
    def unlock_all_arm_build_produce(self):
        """
        解锁所有部队槽位
        """
        self.client.LogDbg("unlock_all_arm_build_produce")
        army_build_list = [1041, 1051]
        for build in army_build_list:
            lock_num = self.get_build_lock_num(build, 5)
            for i in range(lock_num):
                self.unlockProduceSlot(build)

    def speedup_res_queue(self):
        """
        加速资源队列
        """
        builds_with_state_2 = self.get_update_build_list()
        if builds_with_state_2:
            for build_id in builds_with_state_2:
                unlock_num, queue_cfg_id, order_num = self.get_produce_info(build_id)
                self.client.queue_task.speedupQueue(queue_cfg_id)

    def speedup_army_queue(self):
        """
        加速部队队列
        """
        builds_with_state_2 = self.get_update_army_list()
        if builds_with_state_2:
            for build_id in builds_with_state_2:
                unlock_num, queue_cfg_id, order_num = self.get_produce_info(build_id)
                self.client.queue_task.speedupQueue(queue_cfg_id)
        
    def produce_army(self):
        self.unlock_all_arm_build_produce()
        self.add_all_army_build_produce()
        self.speedup_army_queue()
        self.collect_all_army_build_produce()

