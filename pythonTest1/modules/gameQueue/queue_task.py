#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   city_task.py
'''
import time

from localData.errDef import GameErrIds
import random


class QueueTask():
    def __init__(self, client):
        self.client = client

        self.set_global_spro = False  # 设置全局推送接收
        self.build_free = False              # 是否存在空闲队列
        self.army_free_list = []               # 士兵建造队列是否空闲
        self.min_expired_time = 999999       # 下次空闲时间
        self.first_check_army = True       # 是否首次检查

        self.army_speed_list = []           # 可加速的士兵队列
        self.army_speed_dic = {}            # 可加速的士兵信息
        self.build_speed_list = []          # 可加速的建造队列
        self.busy_build_list = []           # 繁忙的建筑列表

        self.small_speed_time = 60          # 最小加速时间【单位秒】

    def set_queue_global_sync(self):
        if not self.set_global_spro:
            if "syncPlayerInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPlayerInfo")

                self.client.global_sync_key_list.append("queue")
            elif "queue" not in self.client.global_sync_key_list:
                self.client.global_sync_key_list.append("queue")
                # self.client.global_sync_key_list.append("pendingArmy")
                # self.client.global_sync_key_list.append("city")
                # # self.client.global_sync_key_list.append("item")
                # self.client.global_sync_key_list.append("unlockArmyCfgIds")
                # self.client.global_sync_key_list.append("task")

            self.set_global_spro = True

    def check_build_queue(self):
        """
        检测空闲繁忙队列

        """
        # 队列检测
        queue_info = self.client.sync_data.queue
        self.client.LogDbg("queue_info is {}".format(queue_info))
        


    # =========================================================================================

    def check_free_queue(self):
        """
        检测空闲队列
        """
        # 队列检测
        self.build_free = False
        self.army_free_list = []
        self.army_speed_list = []
        self.busy_build_list = []
        self.build_speed_list = []
        self.army_speed_dic = {}
        queue_info = self.client.sync_data.queue
        open_queue_cfg_dic = self.client.sync_data.openQueueCfgIds
        self.client.LogDbg("open_queue_cfg_dic is {}".format(open_queue_cfg_dic))
        queue_id_1 = {}
        queue_id_2 = {}
        queue_id_4 = {}
        queue_id_5 = {}
        queue_id_6 = {}
        queue_id_8 = {}
        queue_id_9 = {}
        self.client.LogDbg("queue_info is {}".format(queue_info))
        if self.client.sync_data.queue:
            queue_id_1 = queue_info.get(1, {})
            queue_id_2 = queue_info.get(2, {})
            queue_id_4 = queue_info.get(4, {})
            queue_id_5 = queue_info.get(5, {})
            queue_id_6 = queue_info.get(6, {})
            queue_id_8 = queue_info.get(8, {})
            queue_id_9 = queue_info.get(9, {})
        queue_cfg_2 = open_queue_cfg_dic.get(2, {})
        # 检查建筑队列
        if not queue_id_1:
            self.build_free = True
        else:
            cur_server_time = self.client.sync_data.get_server_time()
            build_id_index = queue_id_1.get("data").get("buildData").get("id")
            expired_time_1 = queue_id_1.get("expiredTs")
            if expired_time_1 > cur_server_time:
                self.build_free = False
                build_id = build_id_index // 10
                self.busy_build_list.append(build_id)
                if expired_time_1 > cur_server_time + self.small_speed_time:
                    self.build_speed_list.append(1)
        if queue_cfg_2:
            if not queue_id_2:
                self.build_free = True
            else:
                cur_server_time = self.client.sync_data.get_server_time()
                build_id_index = queue_id_2.get("data").get("buildData").get("id")
                expired_time_2 = queue_id_2.get("expiredTs")
                if expired_time_2 > cur_server_time:
                    build_id = build_id_index // 10
                    self.busy_build_list.append(build_id)
                    if expired_time_2 > cur_server_time + self.small_speed_time:
                        self.build_speed_list.append(2)
        cur_server_time = self.client.sync_data.get_server_time()
        self.client.LogDbg("cur_server_time is {}".format(cur_server_time))
        if not queue_id_4:
            if 104 not in self.busy_build_list:
                self.army_free_list.append(4)
            expired_time_4 = 0
        else:
            expired_time_4 = queue_id_4.get("expiredTs")
            total_time_4 = queue_id_4.get("totalTime")
            # self.client.LogDbg("queue_id_4 is {}".format(queue_id_4))
            # self.client.LogDbg("total_time_4 is {}".format(total_time_4))
            if expired_time_4 > cur_server_time:
                self.busy_build_list.append(104)
                if expired_time_4 > cur_server_time + self.small_speed_time:
                    self.army_speed_list.append(4)
                    self.army_speed_dic[4] = total_time_4
        if not queue_id_5:
            if 105 not in self.busy_build_list:
                self.army_free_list.append(5)
            expired_time_5 = 0
        else:
            expired_time_5 = queue_id_5.get("expiredTs")
            total_time_5 = queue_id_5.get("totalTime")
            # self.client.LogDbg("expired_time_5 is {}".format(expired_time_5))
            # self.client.LogDbg("total_time_5 is {}".format(total_time_5))
            if expired_time_5 > cur_server_time:
                self.busy_build_list.append(105)
                if expired_time_5 > cur_server_time + self.small_speed_time:
                    self.army_speed_list.append(5)
                    self.army_speed_dic[5] = total_time_5
        if not queue_id_6:
            if 106 not in self.busy_build_list:
                self.army_free_list.append(6)
            expired_time_6 = 0
        else:
            expired_time_6 = queue_id_6.get("expiredTs")
            total_time_6 = queue_id_6.get("totalTime")
            # self.client.LogDbg("expired_time_6 is {}".format(expired_time_6))
            # self.client.LogDbg("total_time_6 is {}".format(total_time_6))
            if expired_time_6 > cur_server_time:
                self.busy_build_list.append(106)
                if expired_time_6 > cur_server_time + self.small_speed_time:
                    self.army_speed_list.append(6)
                    self.army_speed_dic[6] = total_time_6
        # self.client.LogDbg("expired_time is {} {} {}".format(expired_time_4, expired_time_5, expired_time_6))
        self.min_expired_time = min(expired_time_4, expired_time_5, expired_time_6)
        # self.client.LogDbg("min_expired_time is {}".format(self.min_expired_time))
        self.client.LogDbg("army_speed_list is {}, army_free_list is {}".format(self.army_speed_list, self.army_free_list))
        self.client.LogDbg(
            "army_speed_dic is {}".format(self.army_speed_dic))
        self.client.LogDbg("build_free is {}, build_speed_list is {} ".format(self.build_free, self.build_speed_list))
        self.client.LogDbg("busy_build_list is {}".format(self.busy_build_list))

    def check_begin_build_army(self):
        """
        检测建造及训练士兵、收集士兵相关
        """
        # if self.first_check_army:
        self.check_free_queue()
        # self.initPendingArmy()
        # self.initPendingHealArmy()
        self.first_check_army = False
        # else:
        #     if self.min_expired_time:
        #         now_time = time.time()
        #         wait_time = self.min_expired_time > now_time
        #         if wait_time > 0:
        #             self.client.LogDbg("wait_time left {}".format(wait_time))
        #         else:
        #             self.min_expired_time = 0
        #             self.first_check_army = True
        self.client.LogDbg("build_free is {}, army_free_list is {}".format(self.build_free, self.army_free_list))
        self.client.LogDbg("army_speed_list is {}".format(self.army_speed_list))

    def addSecondQueue(self):
        self.client.exchange_task.resExchangeMultiple(1000098, 1)

    def speedupQueue(self, queue_cfg_id=4, item_id=130004, item_count=1):
        """
        加速队列
        :return:
        """
        sproto_name = "speedupQueue"
        msg = {
                "queueCfgId": queue_cfg_id,
                "items": {
                    str(item_id): {
                        "key": item_id,
                        "value": item_count
                    }
                }
            }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.BUILD_ID_QUEUE, GameErrIds.NUM_NOT_ENOUGH, GameErrIds.NOT_FOUND, GameErrIds.CHECK_COND_FAIL])
        self.client.LogDbg("speed_up_common_queue res_pkt is {}".format(res_pkt))
        return res_pkt

    
    def finishQueue(self, queue_cfg_id):
        """
        完成队列
        :return:
        """
        sproto_name = "finishQueue"
        msg = {
                "queueCfgId": queue_cfg_id,
                
            }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.BUILD_ID_QUEUE, GameErrIds.NUM_NOT_ENOUGH, GameErrIds.NOT_FOUND, GameErrIds.CHECK_COND_FAIL])
        self.client.LogDbg("finishQueue res_pkt is {}".format(res_pkt))
        return res_pkt
    
    def is_queue_finish(self, queue_cfg_id):
        # 解析当前时间
        remaining_time = 0
        current_time = self.client.sync_data.get_server_time()
        queue_info = self.client.sync_data.queue.get(queue_cfg_id)
        self.client.LogDbg("queue_info is {}".format(queue_info))

        if not queue_info:
            is_finish = -1
        else:
            start_ts = queue_info.get('startTs')
            expired_ts = queue_info.get('expiredTs')
            total_time = queue_info.get('totalTime', 0)
            
            if start_ts is None or expired_ts is None:
                return False  # 时间字段缺失
            
            # 判断条件1：当前时间是否超过过期时间
            condition1 = current_time >= expired_ts
            
            # 判断条件2：实际运行时间是否达到总时长
            actual_runtime = current_time - start_ts
            condition2 = actual_runtime >= total_time
            is_finish = condition1 or condition2
            self.client.LogDbg("is_finish:{}".format(is_finish))
            if not is_finish:
                remaining_time = int(expired_ts - current_time)

        return is_finish, remaining_time
    
    def finish_build_queue(self):
        """
        结束建筑队列
        """
        self.client.LogDbg("Run in finish_build_queue")
        is_finish, remaining_time = self.is_queue_finish(1191)
        if is_finish == -1:
            self.client.LogDbg("is_finish:{}".format(is_finish))
        elif is_finish:
            self.finishQueue(1191)
        else:
            self.client.LogDbg("is_finish:{}".format(is_finish))
            item_counts = self.set_update_item_count(remaining_time)
            self.speed_up_common_queue(1191, item_counts)   
        self.finishQueue(1191) 

    def finish_army_queue(self):
        """
        结束建筑队列
        """
        self.client.LogDbg("Run in finish_build_queue")
        army_queue_list = [20501, 20601]
        for queue_cfg_id in army_queue_list:
            is_finish, remaining_time = self.is_queue_finish(queue_cfg_id)
            if is_finish == -1:
                self.client.LogDbg("is_finish:{}".format(is_finish))
            else:
                self.client.LogDbg("is_finish:{}".format(is_finish))
                item_counts = self.set_update_item_count(remaining_time)
                self.speed_up_common_queue(queue_cfg_id, item_counts)   
        self.client.produce_task.quickCollectAll()
                       
    
    def set_update_item_count(self, total_seconds):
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

    # def speed_up_common_queue(self, queue_id, item_counts):
    #     self.client.LogDbg("speed_up_common_queue item_counts is {}".format(item_counts))
    #     sproto_name = "speedupQueue"
    #     msg = {
    #         "queueCfgId": queue_id,
    #         "items": {}
    #     }       
    #     for item_type, count in item_counts.items():
    #         msg["items"] = {
    #             item_type, count
    #         }
    #     # msg = {
    #     #     "queueCfgId": queue_cfg_id,
    #     #     "items": {
    #     #         str(item_id): {
    #     #             "key": item_id,
    #     #             "value": item_count
    #     #         }
    #     #     }
    #     # }
    #     self.client.LogDbg("speed_up_common_queue msg is {}".format(msg))
    #     res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
    #                                                    ignoreErrs=[GameErrIds.BUILD_ID_QUEUE, GameErrIds.NUM_NOT_ENOUGH,
    #                                                                GameErrIds.NOT_FOUND, GameErrIds.CHECK_COND_FAIL])
    #     self.client.LogDbg("speed_up_common_queue res_pkt is {}".format(res_pkt))
    #     return res_pkt

    def speed_up_common_queue(self, queue_id, item_counts, res_exchanges=None, is_buy_remain_time=False):
        """
        加速队列
        @param queue_id: 队列配置ID
        @param item_counts: 加速道具ID -> 数量的字典（如 {1001: 2, 1002: 1}）
        @param res_exchanges: 资源兑换配置ID -> 兑换数量的字典（如 {2001: 5, 2002: 3}）
        @param is_buy_remain_time: 是否购买剩余时间
        """
        self.client.LogDbg("speed_up_common_queue item_counts is {}".format(item_counts))
        sproto_name = "speedupQueue"
        
        # 构造 items
        items = []
        for item_type, count in item_counts.items():
            items.append({"key": item_type, "value": count})
        
        # 构造 resExchanges
        res_exchanges_list = []
        if res_exchanges:
            for res_id, res_count in res_exchanges.items():
                res_exchanges_list.append({"key": res_id, "value": res_count})
        
        # 构造消息体
        msg = {
            "queueCfgId": queue_id,
            "items": items,
            "resExchanges": res_exchanges_list,
            "isBuyRemainTime": is_buy_remain_time
        }
        
        # 发送请求
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg)
        self.client.LogDbg("speed_up_common_queue res_pkt is {}".format(res_pkt))
        return res_pkt















