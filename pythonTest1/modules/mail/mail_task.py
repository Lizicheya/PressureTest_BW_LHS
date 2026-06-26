# -*- coding: utf-8 -*-
"""
@file   mail_task.py
@brief:
"""
import random


from localData.errDef import GameErrIds


class MailTask():
    """邮件任务"""

    def __init__(self, client):
        self.client = client

    def getAllMailReward(self, mail_type=1):
        mail_type = random.randint(1, 3)
        sproto_name = "getAllMailReward"
        msg = {
            "labelType": mail_type,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, sync_pro="syncPlayerInfo",
                                                       ignoreErrs=[
                                                                   ])
        self.client.LogDbg(
            "getAllMailReward res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt