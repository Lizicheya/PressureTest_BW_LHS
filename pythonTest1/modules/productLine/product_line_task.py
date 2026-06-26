# -*- coding: utf-8 -*-
"""
@file   product_line_task.py
@brief:
"""
from localData.errDef import GameErrIds
from time import sleep
import random
from .product_def import *


class ProductLineTask():
    """生产线运行脚本"""

    def __init__(self, client):
        self.client = client

        self.robot_role = ""    # 大R  中R 小R
        self.build_speed_times = 0      # 建筑加速次数
        self.army_speed_times = 0       # 士兵训练加速次数
        self.troop_speed_times = 0      # 行军加速次数

    def init_robot_role(self):
        if not self.robot_role:
            self.robot_role = self.client.aow_config.get("ProductRole")

    def init_sync_info(self):
        """
        初始化全局推送设置
        """
        self.client.queue_task.set_queue_global_sync()

    def inside_city(self):
        self.client.queue_task.check_free_queue()

    def build_speed_up(self):
        """
        建造升级
        @return:
        """
        self.init_robot_role()
        if self.build_speed_times < DayBuildSpeedUpCount.get(self.robot_role):
            self.client.sync_data.get_server_time()
            self.client.queue_task.check_free_queue()
            if self.client.queue_task.build_speed_list:
                speed_build_queue = random.choice(self.client.queue_task.build_speed_list)
                res_pkt = self.client.queue_task.speedupQueue(speed_build_queue)
                if res_pkt.get("err") == GameErrIds.SUCCESS:
                    self.build_speed_times += 1
                    self.client.LogDbg("build_speed_up {}".format(self.build_speed_times))
                    return True
                else:
                    return False
            else:
                return False
        else:
            self.client.LogDbg("build_speed_times is max times {}".format(self.build_speed_times))
            return False

    def army_speed_up(self):
        """
        士兵训练加速
        @return:
        """
        self.init_robot_role()
        if self.army_speed_times < DayArmySpeedUpCount.get(self.robot_role):
            self.client.sync_data.get_server_time()
            self.client.queue_task.check_free_queue()
            if self.client.queue_task.army_speed_list:
                speed_army_id = random.choice(self.client.queue_task.army_speed_list)
                res_pkt = self.client.army_task.speed_up_army_queue(speed_army_id)
                if res_pkt.get("err") == GameErrIds.SUCCESS:
                    self.army_speed_times += 1
                    self.client.LogDbg("army_speed_times {}".format(self.army_speed_times))
                    return True
                else:
                    return False
            return False
        else:
            self.client.LogDbg("army_speed_times is max times {}".format(self.army_speed_times))
            return False
