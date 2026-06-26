# -*- coding: utf-8 -*-
"""
@file   barrier_task.py
@brief:
"""
from localData.errDef import GameErrIds
from time import sleep
import random


class BarrierTask():
    """副本模块"""

    def __init__(self, client):
        self.client = client

    def OnChallengeBarrier(self):
        """
        挑战副本
        :return:
        """
        sproto_name = "challengeBarrier"
        msg = {
            "barrierID": 10001                           # 副本 ID
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.BARRIER_ALREADY_OPEN,
                                                                                     2506])
        self.client.LogDbg("OnChallengeBarrier res_pkt is {}".format(res_pkt))

    def OnSettleBarrier(self):
        """
        挑战副本
        :return:
        """

        sproto_name = "settleBarrier"
        msg = {
            "barrierID": 10001,  # 副本 ID
            "pass": True
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[2506
                                                                                     ])
        self.client.LogDbg("OnChallengeBarrier res_pkt is {}".format(res_pkt))

    def OnChallengeBarrier2(self):
        """
        挑战副本
        :return:
        """
        sproto_name = "challengeBarrier"
        msg = {
            "barrierID": 10002  # 副本 ID
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.BARRIER_ALREADY_OPEN,
                                                                                     ])
        self.client.LogDbg("OnChallengeBarrier2 res_pkt is {}".format(res_pkt))

    def OnSettleBarrier2(self):
        """
        挑战副本
        :return:
        """
        sproto_name = "settleBarrier"
        msg = {
            "barrierID": 10002,  # 副本 ID
            "pass": True
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
                                                                                     2506])
        self.client.LogDbg("OnSettleBarrier2 res_pkt is {}".format(res_pkt))

# ====================== modules

    def challenge_barrier(self, barrier_id):
        """
        挑战副本
        :param barrier_id:
        """
        barrier_info = self.client.sync_data.barrierData
        if barrier_info:
            if barrier_info.get("challengedCount", 0) >= 4:
                if barrier_info.get("latestCompletedBarrier") >= 10004:
                    return
        sproto_name = "challengeBarrier"
        msg = {
            "barrierID": barrier_id  # 副本 ID
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
                                                                                     GameErrIds.BARRIER_ALREADY_OPEN,
                                                                                     GameErrIds.BARRIER_NOT_EQUAL_OPENED_BARRIER,
                                                                                     GameErrIds.BARRIER_NOT_COMPLETED,
                                                                                     GameErrIds.BARRIER_CONDITION_NOT_MEET,
                                                                                     ])
        self.client.LogDbg("challenge_barrier res_pkt is {}".format(res_pkt))

    def settle_barrier(self, barrier_id, sync_pro=None, sync_key=None):
        """
        完成副本
        :param barrier_id:
        :sync_pro 解锁副本三的时候，会生成兵营，获取兵营ID
        :sync_key
        """
        sproto_name = "settleBarrier"
        msg = {
            "barrierID": barrier_id,  # 副本 ID
            "pass": True
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, sync_pro=sync_pro, sync_key=sync_key,
                                                       ignoreErrs=[GameErrIds.BARRIER_ALREADY_OPEN,
                                                                   GameErrIds.BARRIER_NOT_EQUAL_OPENED_BARRIER,
                                                                   GameErrIds.BARRIER_NOT_OPEN
                                                                   ])
        self.client.LogDbg("settle_barrier res_pkt is {}".format(res_pkt))

    def complete_all_barrier(self):
        """
        完成所有的副本
        """
        self.client.city_task.cheat_force_change_build_lv()
        self.challenge_barrier(barrier_id=10001)
        sleep(3)
        self.settle_barrier(barrier_id=10001)
        sleep(2)
        self.challenge_barrier(barrier_id=10002)
        sleep(2)
        self.settle_barrier(barrier_id=10002)
        sleep(2)
        self.challenge_barrier(barrier_id=10003)
        sleep(2)
        self.settle_barrier(barrier_id=10003)
        # 先建好弓兵营，才能解锁其他副本
        self.client.city_task.build_build(106)
        self.challenge_barrier(barrier_id=10004)
        sleep(2)
        self.settle_barrier(barrier_id=10004)
        return "Success ok"

