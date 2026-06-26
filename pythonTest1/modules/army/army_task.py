# -*- coding: utf-8 -*-
"""
@file   army_taskset.py
@brief:

"""
import random
import json
import time

from localData.errDef import GameErrIds
from modules.army.army_def import *


class ArmyTask():
    """士兵模块"""

    def __init__(self, client):
        self.client = client
        self.train_army_id = 0          # 训练的士兵ID
        self.army_type = None           # 当前训练的士兵类型
        self.unlockArmyCfgIds = {}      # 已解锁士兵列表
        self.AllUnlockArmyId = {}       # 已解锁士兵
        self.castle_army = {}           # 城堡现有部队

        self.set_global_spro = False    # 设置士兵模块全局变量

    def set_army_global_sync(self):
        if not self.set_global_spro:
            if "syncPlayerInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPlayerInfo")
                self.client.global_sync_key_list.append("pendingArmy")
                self.client.global_sync_key_list.append("army")
                self.client.global_sync_key_list.append("queue")
                self.client.global_sync_key_list.append("attribute")

            else:
                if "pendingArmy" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("pendingArmy")
                if "army" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("army")
                if "queue" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("queue")
                if "attribute" not in self.client.global_sync_key_list:
                    self.client.global_sync_key_list.append("attribute")
            self.set_global_spro = True

    def OnTrainArmy(self):
        """
        训练士兵
        :return:
        """
        army_id_list = [230011, 230021, 230031]
        army_id = random.choice(army_id_list)
        # army_id = 230041
        sproto_name = "trainArmy"
        msg = {
            "armyCfgId": army_id,
            "immediately": False,
            "num": 30
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                                     GameErrIds.STATUS_CHANGE1,
                                                                                     GameErrIds.STATUS_CHANGE2,
                                                                                     GameErrIds.NUM_NOT_ENOUGH,
                                                                                     ])
        self.client.LogDbg("OnTrainArmy res_pkt is {}".format(res_pkt))

    def addProduceOrder(self, build_id=1041, order_cfg=6001, order_num=1, produce_num=15):
        """
        #添加订单
        @param build_id:
        @param order_cfg:
        @param order_num:
        @param produce_num:
        """

        sproto_name = "addProduceOrder"
        msg = {
            "buildId": build_id,
            "orderCfgId": order_cfg,
            "orderNum": order_num,
            "produceNum": produce_num,

        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                                     GameErrIds.STATUS_CHANGE1,
                                                                                     GameErrIds.STATUS_CHANGE2,
                                                                                     GameErrIds.NUM_NOT_ENOUGH,
                                                                                     ])
        queue_type = ArmyQueue.get(build_id)
        self.client.queue_task.speedupQueue(queue_type)
        self.client.LogDbg("addProduceOrder res_pkt is {}".format(res_pkt))
        self.collectAllOrder()


    def unlockProduceSlot(self, build_id=1041):
        """
        解锁槽位
        @param build_id:建筑ID
        """
        sproto_name = "unlockProduceSlot"
        msg = {
            "buildId": build_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                                     GameErrIds.STATUS_CHANGE1,
                                                                                     GameErrIds.STATUS_CHANGE2,
                                                                                     GameErrIds.NUM_NOT_ENOUGH,
                                                                                     ])
        self.client.LogDbg("unlockProduceSlot res_pkt is {}".format(res_pkt))

    def cancelProduceOrder(self, order_id, build_id=1041):
        """
        取消未开始订单
        @param build_id:建筑ID
        @param order_id:订单ID
        """
        sproto_name = "cancelProduceOrder"
        msg = {
            "buildId": build_id,
            "orderId": order_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                                     GameErrIds.STATUS_CHANGE1,
                                                                                     GameErrIds.STATUS_CHANGE2,
                                                                                     GameErrIds.NUM_NOT_ENOUGH,
                                                                                     ])
        self.client.LogDbg("cancelProduceOrder res_pkt is {}".format(res_pkt))

    def collectProduce(self, order_id, build_id=1041):
        """
        收取
        @param build_id:建筑ID
        @param order_id:订单ID
        """
        sproto_name = "collectProduce"
        msg = {
            "buildId": build_id,
            "orderId": order_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                                     GameErrIds.STATUS_CHANGE1,
                                                                                     GameErrIds.STATUS_CHANGE2,
                                                                                     GameErrIds.NUM_NOT_ENOUGH,
                                                                                     ])
        self.client.LogDbg("collectProduce res_pkt is {}".format(res_pkt))

    def collectAllOrder(self, build_id=1041):
        """
        收取
        @param build_id:建筑ID
        """
        sproto_name = "collectAllOrder"
        msg = {
            "buildId": build_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                                     GameErrIds.STATUS_CHANGE1,
                                                                                     GameErrIds.STATUS_CHANGE2,
                                                                                     GameErrIds.NUM_NOT_ENOUGH,
                                                                                     ])
        self.client.LogDbg("collectAllOrder res_pkt is {}".format(res_pkt))

    def healWoundedArmy(self, army_id, army_count):
        """
        治疗士兵
        :return:
        """
        self.collectHealArmy()
        sproto_name = "healWoundedArmy"
        msg = {
            "id2num": {
                str(army_id): {"key": army_id,
                               "value": army_count}
            }

        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                                     GameErrIds.STATUS_CHANGE1,
                                                                                     GameErrIds.STATUS_CHANGE2,
                                                                                     GameErrIds.NUM_NOT_ENOUGH,
                                                                                     ])
        self.client.LogDbg("healWoundedArmy res_pkt is {}".format(res_pkt))
        return res_pkt

    def SpeedUpTrainQueue(self):
        """
        加速
        :return:
        """
        lord_task = self.client.lord_task
        queue_id_list = lord_task.get_army_queue_info()
        if queue_id_list:
            army_queue_id = random.choice(queue_id_list)
            lord_task.speed_up_queue(army_queue_id)

    def collect_all_army(self):
        """
        收集士兵
        :return:
        """
        all_army_type = [1, 2, 3]
        for army_type in all_army_type:
            self.collectArmy(army_type)

    def train_army_fast(self, train_army_id, army_num=15, is_fast=False):
        """
        训练士兵
        :return:
        """
        self.set_army_global_sync()
        self.client.sync_data.get_troop_base_info()
        self.client.LogDbg("train_army_id is {}, army_num is {}, is_fast is {}".format(train_army_id, army_num, is_fast))
        self.client.LogDbg("army_train_max_num is {}".format(self.client.sync_data.army_train_max_num))
        if army_num and army_num <= self.client.sync_data.army_train_max_num:
            army_num = army_num
        elif self.client.sync_data.army_train_max_num and self.client.sync_data.army_train_max_num > 15:
            army_num = self.client.sync_data.army_train_max_num
            # army_num = random.randint(self.client.sync_data.army_train_max_num/2, self.client.sync_data.army_train_max_num)
        else:
            army_num = 15
        sproto_name = "trainArmy"
        msg = {
            "armyCfgId": train_army_id,
            "immediately": False,
            "num": army_num
            }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                                     GameErrIds.STATUS_CHANGE1,
                                                                                     GameErrIds.STATUS_CHANGE2,
                                                                                     GameErrIds.NUM_NOT_ENOUGH,
                                                                                     ])
        self.client.LogDbg("train_army_fast res_pkt is {}".format(res_pkt))
        err_code = res_pkt.get("err")
        if err_code == GameErrIds.SUCCESS:
            if is_fast:
                self.client.queue_task.check_free_queue()
                army_speed_dic = self.client.queue_task.army_speed_dic
                while not army_speed_dic:
                    self.client.heart_task.heartBeat()
                    self.client.queue_task.check_free_queue()
                    army_speed_dic = self.client.queue_task.army_speed_dic
                for army_type, train_time in army_speed_dic.items():
                    self.client.LogDbg("army_type is {}, train_time is {}".format(army_type, train_time))
                    if train_time:
                        item_counts = self.client.queue_task.set_update_item_count(int(train_time))
                        res_pkt = self.client.queue_task.speed_up_common_queue(army_type, item_counts)
                        if res_pkt.get("err") == GameErrIds.SUCCESS:
                            self.collectArmy(army_type-3)
                            # 训练前收取士兵
                            # self.pending_all_army()
        return res_pkt

    def upgrade_army(self, upgrade_army_id, upgrade_num, old_army_id, is_fast=True):
        sproto_name = "upgradeArmy"
        msg = {
            "armyCfgId": upgrade_army_id,
            "immediately": False,
            "num": upgrade_num,
            "oldArmyCfgId": old_army_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                                     GameErrIds.STATUS_CHANGE1,
                                                                                     GameErrIds.STATUS_CHANGE2,
                                                                                     GameErrIds.NUM_NOT_ENOUGH,
                                                                                     ])
        self.client.LogDbg("train_army_fast res_pkt is {}".format(res_pkt))
        if res_pkt.get("err") == GameErrIds.SUCCESS:
            if is_fast:
                self.client.queue_task.check_free_queue()
                army_speed_dic = self.client.queue_task.army_speed_dic
                while not army_speed_dic:
                    self.client.heart_task.heartBeat()
                    self.client.queue_task.check_free_queue()
                    army_speed_dic = self.client.queue_task.army_speed_dic
                for army_type, train_time in army_speed_dic.items():
                    self.client.LogDbg("army_type is {}, train_time is {}".format(army_type, train_time))
                    if train_time:
                        item_counts = self.client.queue_task.set_update_item_count(int(train_time))
                        res_pkt = self.client.queue_task.speed_up_common_queue(army_type, item_counts)
                        if res_pkt.get("err") == GameErrIds.SUCCESS:
                            self.collectArmy(army_type-3)

    def speed_army_queue(self):
        """
        加速训练士兵
        :return:
        """
        lord_task = self.client.lord_task
        # 通过查询数据库获取队列
        # queue_id_list = lord_task.get_army_queue_info(req_new=True)
        queue_id_list = [4, 5, 6]
        self.client.LogDbg("queue_id_list is {}".format(queue_id_list))
        if queue_id_list:
            army_queue_id = random.choice(queue_id_list)
            lord_task.speed_up_queue(army_queue_id)

    def collectArmy(self, army_type):
        """
        收集士兵
        :return:
        """
        self.set_army_global_sync()
        sproto_name = "collectArmy"
        msg = {
            "armyType": army_type,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                                     GameErrIds.STATUS_CHANGE1,
                                                                                     GameErrIds.STATUS_CHANGE2,
                                                                                     ])
        self.client.LogDbg("collect_army res_pkt is {}".format(res_pkt))
        return res_pkt

    def collectHealArmy(self):
        """
        收集士兵
        :return:
        """
        self.set_army_global_sync()
        sproto_name = "collectHealArmy"
        msg = {

        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                                     GameErrIds.STATUS_CHANGE1,
                                                                                     GameErrIds.STATUS_CHANGE2,
                                                                                     ])
        self.client.LogDbg("collectHealArmy res_pkt is {}".format(res_pkt))
        return res_pkt

    def set_troop_army_info(self, army_id=230011, army_count=1000, is_rally=False):
        """
        设置出征部队信息
        @return:
        """
        self.pending_all_army()
        if self.client.sync_data.troop_capacity:
            if is_rally:
                army_count = int(self.client.sync_data.troop_capacity/5)
            else:
                army_count = int(self.client.sync_data.troop_capacity/self.client.sync_data.army_train_max_num)
        self.client.LogDbg("army_count is {}".format(army_count))
        self.client.LogDbg("army_info is {}".format(self.client.sync_data.army))
        army_info = {
                    str(army_id): {
                        "id": army_id,
                        "num": min(army_count, self.client.sync_data.army.get(army_id, {}).get("num", 0))
                    }
                }
        self.client.LogDbg("army_info is {}".format(army_info))
        return army_info

    def set_troop_army_random_info(self, troop_type=1, max_army=True, train_army=False):
        """
        根据已有的army随机设置士兵
        @return: random_army_info
        """
        if train_army:
            self.client.produce_task.produce_army()
            self.client.LogDbg("troop_type is {}".format(troop_type))
            self.pending_all_army()
        available_armies = {}
        # 修改返回格式
        random_army_info = []
        # army_type_list = [1, 2, 3]

        # for army_type in army_type_list:
        max_army_id, max_army_info = self.find_max_army_dict(troop_type)
        if max_army_id:
            available_armies[max_army_id] = max_army_info
        else:
            self.client.produce_task.produce_army()
            max_army_id, max_army_info = self.find_max_army_dict(troop_type)
            if max_army_id:
                available_armies[max_army_id] = max_army_info
 
        self.client.LogDbg("available_armies is {}".format(available_armies))               
        if troop_type == 1:
            total_capacity = self.client.sync_data.troop_capacity_battle + 5
        else:
            total_capacity = self.client.sync_data.troop_capacity_res
        max_capacity = total_capacity
        self.client.LogDbg("total_capacity is {}".format(total_capacity))
        for random_army_id in list(available_armies.keys()):
            self.client.LogDbg("random_army_id is {}".format(random_army_id))

            if max_army:
                max_allowed_count = min(total_capacity // 3, available_armies[random_army_id].get('num', 0))
            else:
                max_allowed_count = min(total_capacity // 3, available_armies[random_army_id].get('num',
                                                                                                0) // self.client.sync_data.troop_max_num)

            if max_allowed_count:
                army_count = min(total_capacity, max_allowed_count)
                army_count = max(army_count - 5, 1)  # 至少保留1个

                
                # 使用字典格式代替原来的格式
                if troop_type == 1:
                    random_army_info.append({
                        "key": random_army_id,
                        "value": army_count
                    })
                elif troop_type == 2:
                    random_army_info.append({
                    "id": random_army_id,
                    "num": army_count
                    })
                

                total_capacity -= army_count
            else:
                self.client.LogDbg("max_allowed_count is {}".format(max_allowed_count))

            self.client.LogDbg("random_army_info is {}".format(random_army_info))

        # 将返回值格式化为符合要求的结构
        return random_army_info

    def set_pvp_army_random_info(self, max_army=True):
        available_armies = {
                            231020: {
                                'id': 231020,
                                'num': 26666664
                            },
                            231030: {
                                'id': 231030,
                                'num': 26666664
                            },
                            231040: {
                                'id': 231040,
                                'num': 26666664
                            }
                        }
        hero_capacity = 0 * 3
        total_capacity = self.client.sync_data.troop_capacity + hero_capacity
        max_capacity = total_capacity
        self.client.LogDbg("total_capacity is {}".format(total_capacity))
        random_army_info = {}

        # while total_capacity > 0:
        #     random_army_id = random.choice(list(available_armies.keys())
        for random_army_id in list(available_armies.keys()):
            # for random_army_id in [230020, 230030, 230040]:
            self.client.LogDbg("random_army_id is {}".format(random_army_id))
            # army_count = min(random.randint(1, total_capacity), available_armies[random_army_id].get('num', 0))
            if max_army:
                max_allowed_count = min(total_capacity // 3, available_armies[random_army_id].get('num', 0))
            else:
                max_allowed_count = min(total_capacity // 3, available_armies[random_army_id].get('num',
                                                                                                  0) // self.client.sync_data.troop_max_num)
                # max_allowed_count = min(total_capacity // 3, available_armies[random_army_id].get('num',
                #                                                                                   0) // (self.client.sync_data.troop_num + 1))
            # army_count = min(random.randint(1, total_capacity), max_allowed_count)
            if max_allowed_count:
                army_count = min(total_capacity, max_allowed_count)
                army_count = max(army_count - 5, 1)
                random_army_info[str(random_army_id)] = {
                    "id": random_army_id,
                    "num": army_count
                }
                total_capacity -= army_count
            else:
                self.client.LogDbg("max_allowed_count is {}".format(max_allowed_count))
        self.client.LogDbg("random_army_info is {}".format(random_army_info))
        return random_army_info

    def cure_wounded_army(self, cur_num=100):
        """
        治疗士兵
        @param cur_num:
        """
        wounded_army = self.client.sync_data.woundedArmy
        # 随机选择一个 id
        if wounded_army:
            army_id = random.choice(list(wounded_army.keys()))
            # 获取对应 id 的 num 和 count
            selected_item = wounded_army.get(army_id)
            army_count = selected_item.get('num') if selected_item else None
            # 检查 count 是否小于 num
            if army_count and army_count < selected_item['num']:
                self.client.LogDbg(f"Selected ID: {army_id}, Count: {army_count} is less than Num.")
            else:
                self.client.LogDbg(f"Selected ID: {army_id}, Count: {army_count} is equal to or greater than Num.")
            if cur_num <= army_count:
                army_count = cur_num
            res_pkt = self.healWoundedArmy(army_id, army_count)
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                self.client.alliance_task.reqAllianceHelp()
        else:
            self.client.LogDbg("Don't have any wounded army")

    def speed_up_army_queue(self, queue_cfg_id=4, item_id=130004, item_count=1):
        """
        加速士兵队列【自动计算所需道具】
        :return:
        """
        # time.sleep(1)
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
        self.client.LogDbg("speed_up_army_queue res_pkt is {}".format(res_pkt))
        return res_pkt

    def army_speed_up(self):
        self.client.sync_data.get_server_time()
        self.client.queue_task.check_free_queue()
        if self.client.queue_task.army_speed_list:
            speed_army_id = random.choice(self.client.queue_task.army_speed_list)
            res_pkt = self.client.army_task.speed_up_army_queue(speed_army_id)
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                return True
            else:
                return False
        return False
    
    def get_max_army_id(self, army_type=1):
        self.get_unlock_army_ids()
        max_cfg_id = self.AllUnlockArmyId

    def train_army_by_type(self, train_army_type=1, army_lv=1, army_num=0, is_fast=False, train_times=30):
        """
        训练士兵,根据士兵类型训练
        :return:
        """
        self.client.produce_task.unlock_all_arm_build_produce()

        self.client.LogDbg("train_army_type is {}, army_lv is {}, army_num is {}".format(train_army_type, army_lv, army_num))
        if train_army_type < 10:
            army_type_str = ArmyQueueTypeStr.get(train_army_type)
            self.client.LogDbg("army_type_str is {}, train_army_type is {}".format(army_type_str, train_army_type))
            self.get_unlock_army_ids()
            self.client.LogDbg("self.AllUnlockArmyId is {}".format(self.AllUnlockArmyId))
            army_id_list = self.AllUnlockArmyId.get(army_type_str)
            self.client.LogDbg("army_id_listis {}".format(army_id_list))
            if army_id_list:
                train_army_id = max(army_id_list)
                cfg_id = ArmyCfgIds.get(train_army_id)
                self.client.LogDbg("train_army_id is {}".format(train_army_id))
                self.client.LogDbg("cfg_id is {}".format(cfg_id))
                if cfg_id < 7000:
                    build_id = 1041
                    train_max_num = self.client.sync_data.army_train_max_battle
                else:
                    build_id = 1051
                    train_max_num = self.client.sync_data.army_train_max_res

                
                
                if not army_num:
                    army_num = train_max_num

                else:
                    army_num = min(army_num, train_max_num)

                self.client.LogDbg("army_num is {}".format(army_num))
                self.client.LogDbg("army_train_max_res is {}".format(self.client.sync_data.army_train_max_res))
                self.client.LogDbg("train_max_num is {}".format(train_max_num))
                if army_num > 0:
                    self.addProduceOrder(build_id=build_id, order_cfg=cfg_id, produce_num=army_num)
                


        else:
            train_army_id = train_army_type
            cfg_id = ArmyCfgIds.get(train_army_id)
            if cfg_id < 7000:
                build_id = 1041
                train_max_num = self.client.sync_data.army_train_max_battle
            else:
                build_id = 1051
                train_max_num = self.client.sync_data.army_train_max_res
            if not army_num:
                    army_num = train_max_num
            else:
                army_num = min(army_num, train_max_num)

            if army_num > 0:
                    self.addProduceOrder(build_id=build_id, order_cfg=cfg_id, produce_num=army_num)
        self.client.queue_task.finish_army_queue()

    # ==========================================
    def get_unlock_army_ids(self):
        list_23001 = []
        list_23002 = []
        list_23003 = []
        list_23004 = []
        self.unlockArmyCfgIds = self.client.sync_data.player_all_module_info.get("unlockArmyCfgIds")
        for data in self.unlockArmyCfgIds:
            prefix = str(data)[:5]  # 获取前五位
            if prefix == '23001':
                list_23001.append(data)
            elif prefix == '23002':
                list_23002.append(data)
            elif prefix == '23003':
                list_23003.append(data)
            elif prefix == '23004':
                list_23004.append(data)
        self.AllUnlockArmyId["INFANTRY"] = list_23001
        self.AllUnlockArmyId["CHARIOT"] = list_23002
        
        self.client.LogDbg("AllUnlockArmyId is {}".format(self.AllUnlockArmyId))

    def pending_all_army(self):
        """
        收取士兵
        """
        pending_army = self.client.sync_data.pendingArmy
        self.client.LogDbg("pending_army is {}".format(pending_army))
        if self.client.sync_data.pendingArmy:
            for army_type in list(pending_army.keys()):
                self.client.army_task.collectArmy(army_type)
                self.client.LogDbg("collect_army {}".format(army_type))
        # time.sleep(2)

    def army_random_train(self, speed_up=True):
        """
        随机训练士兵
        @param speed_up:
        """
        # self.army_type = random.choice(ArmyTypeList)
        self.get_unlock_army_ids()
        if self.client.queue_task.army_free_list:
            # 训练前收取士兵
            self.pending_all_army()
            self.army_type = random.choice(self.client.queue_task.army_free_list)
            army_type_str = ArmyQueueTypeStr.get(self.army_type)
            army_id_list = AllUnlockArmyId.get(army_type_str)
            army_id = random.choice(army_id_list)
            self.client.LogDbg("army_free_list is {}".format(self.client.queue_task.army_free_list))
            res_pkt = self.train_army_fast(army_id, army_num=15)
            if speed_up:
                self.speed_up_army_queue(self.army_type)
            return res_pkt.get("err")
        else:
            return False

    def get_train_army_id(self, train_army_type, army_lv):
        army_str_prefix = ArmyTypeStr.get(train_army_type)
        army_id_str = army_str_prefix + str(army_lv)
        army_id = int(army_id_str)

        army_type_str = ArmyQueueTypeStr.get(train_army_type)
        self.client.LogDbg("army_type_str is {}, train_army_type is {}".format(army_type_str, train_army_type))
        self.get_unlock_army_ids()
        self.client.LogDbg("self.AllUnlockArmyId is {}".format(self.AllUnlockArmyId))
        army_id_list = self.AllUnlockArmyId.get(army_type_str)
        if army_id in army_id_list:
            # train_army_id = army_id
            train_army_id = max(army_id_list)
        else:
            # 士兵还未解锁，升级对应的兵营
            army_build_id = ArmyTypeBuild.get(train_army_type)
            cur_lv = self.client.sync_data.get_building_info(army_build_id)
            if cur_lv == 0:
                # 未建造，则先建建筑
                self.client.city_task.BuildBuilding(army_build_id, 1, is_fast=True)
            elif cur_lv != 30:
                upgrade_army_build = self.client.city_task.upgrade_city(build_id=army_build_id, is_fast=True,
                                                                        sync_pro="syncPlayerInfo",
                                                                        sync_key="city", cur_lv=cur_lv)
                self.client.LogDbg("upgrade_army_build is {}".format(upgrade_army_build))
            army_id_list = self.AllUnlockArmyId.get(army_type_str)
            if army_id_list:
                train_army_id = max(army_id_list)
            else:
                train_army_id = 0
        return train_army_id

    def get_update_army_id(self, train_army_type):
        army_type_str = ArmyQueueTypeStr.get(train_army_type)
        self.client.LogDbg("army_type_str is {}, train_army_type is {}".format(army_type_str, train_army_type))
        self.get_unlock_army_ids()
        self.client.LogDbg("self.AllUnlockArmyId is {}".format(self.AllUnlockArmyId))
        army_id_list = self.AllUnlockArmyId.get(army_type_str)
        update_army_id = max(army_id_list)
        if update_army_id in army_id_list:
            # train_army_id = army_id
            train_army_id = max(army_id_list)
        else:
            # 士兵还未解锁，升级对应的兵营
            army_build_id = ArmyTypeBuild.get(train_army_type)
            cur_lv = self.client.sync_data.get_building_info(army_build_id)
            if cur_lv != 30:
                upgrade_army_build = self.client.city_task.upgrade_city(build_id=army_build_id, is_fast=True,
                                                                        sync_pro="syncPlayerInfo",
                                                                        sync_key="city", cur_lv=cur_lv)
                self.client.LogDbg("upgrade_army_build is {}".format(upgrade_army_build))
            army_id_list = self.AllUnlockArmyId.get(army_type_str)
            if army_id_list:
                train_army_id = max(army_id_list)
        return train_army_id

    def update_army_lv(self, army_type=0, update_times=10):
        """
        升级士兵等级
        @param army_type:
        """
        if not army_type:
            army_type = random.randint(1, 3)
        army_type_str = ArmyQueueTypeStr.get(army_type)
        self.client.LogDbg("army_type_str is {}, train_army_type is {}".format(army_type_str, army_type))
        self.get_unlock_army_ids()
        self.client.LogDbg("self.AllUnlockArmyId is {}".format(self.AllUnlockArmyId))
        army_id_list = self.AllUnlockArmyId.get(army_type_str)
        max_army_id = max(army_id_list)
        self.client.LogDbg("max_army_id is {}".format(max_army_id))
        update_num = 0
        old_army_id = 0
        max_num = self.client.sync_data.army_train_max_num
        while update_times:
            for army_id, info in self.client.sync_data.army.items():
                self.client.LogDbg("army_id is {}, {}".format(army_id, info ))
                if str(army_id)[4] == str(army_type):
                    if max_army_id != army_id:
                        if info['num'] < max_num:
                            update_num = info['num']
                        else:
                            update_num = max_num
                        old_army_id = army_id
                        self.client.LogDbg("old_army_id is {}, {}".format(old_army_id, army_id))
                        break
            self.client.LogDbg("old_army_id is {}".format(old_army_id))
            if old_army_id:
                self.client.queue_task.check_free_queue()
                if not self.client.queue_task.army_free_list:
                    self.army_speed_up()
                if self.client.queue_task.army_free_list:
                    # 训练前收取士兵
                    self.pending_all_army()
                    self.upgrade_army(upgrade_army_id=max_army_id, old_army_id=old_army_id, upgrade_num=update_num, is_fast=True)
                update_times -= 1
            else:
                break

    def find_max_army_dict(self, army_type):
        """
        找到三个类型中士兵ID最大的士兵信息
        @param army_type:
        @return:
        """
        max_army_id = -1  # 初始值设为一个负数或其他适当值
        max_army_info = None
        self.get_castle_army()
        self.client.LogDbg("army_type is ***** {}".format(army_type))
        self.client.LogDbg("castle_army info is {}".format(self.castle_army))
        # 定义各个兵种的ID范围
        troop_ranges = {
            1: range(230011, 230021),
            2: range(230021, 230031),
            # 3: range(230031, 230041)
        }

        # 过滤出指定兵种类型的士兵
        if army_type in troop_ranges:
            # filtered_army = {key: value for key, value in self.castle_army.items() if
            #                  any(key in troop_range for troop_range in troop_ranges[army_type])}
            filtered_army = {key: value for key, value in self.castle_army.items() if key in troop_ranges[army_type]}
            # self.client.LogDbg("filtered_army is {}".format(filtered_army))
        else:
            return None, None

        if not filtered_army:
            # self.client.LogDbg("filtered_army is {}".format(filtered_army))
            return None, None

        # 找到该兵种类型中士兵ID最大的士兵信息
        for soldier_id, soldier_data in filtered_army.items():
            if max_army_id == -1 or soldier_id > max_army_id:
                max_army_id = soldier_id
                max_army_info = soldier_data
        self.client.LogDbg("max_army_id is {}".format(max_army_id))
        self.client.LogDbg("max_army_info is {}".format(max_army_info))
        return max_army_id, max_army_info

    def get_castle_army(self):
        """
        获取城堡内的士兵信息
        """
        self.castle_army = {}
        self.client.LogDbg("total_troop_army is {}".format(self.client.sync_data.total_troop_army))
        if self.client.sync_data.army:
            for army_id, army_data in self.client.sync_data.army.items():
                troop_data = self.client.sync_data.total_troop_army.get(army_id)
                if troop_data:
                    castle_army_num = (army_data['num'] - troop_data['num']) // 2
                else:
                    castle_army_num = (army_data['num']) // 2
                self.castle_army[army_id] = {'id': army_id, 'num': castle_army_num}


