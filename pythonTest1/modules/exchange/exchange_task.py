# -*- coding: utf-8 -*-
"""
@file   shop_taskset.py
@brief:

"""


class ExchangeTask():
    """兑换模块"""

    def __init__(self, client):
        self.client = client

    def resExchangeOne(self, item_id=200103, count=1):
        """
        兑换物品
        :return:
        """
        self.client.LogDbg("Run in resExchangeOne")
        sproto_name = "resExchangeOne"
        msg = {
            "id": item_id,
            "count": count
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[1])
        self.client.LogDbg(
            "resExchangeOne res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def resExchangeMultipleAndUse(self, item_id=200103, item_num=3):
        """
        兑换并使用物品
        :return:
        """
        sproto_name = "resExchangeMultipleAndUse"
        msg = {
            "exchanges": {
                item_id: {
                    "key": item_id,
                    "value": item_num
                }
            }
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                                                             ignoreErrs=[1])
        self.client.LogDbg("resExchangeMultipleAndUse res_pkt is {}".format(res_pkt))
        return res_pkt

    def resExchangeMultiple(self, item_id, item_count=1):
        sproto_name = "resExchangeMultiple"
        msg = {
            "exchanges": {
                item_id: {
                    "key": item_id,
                    "value": item_count
                }
            }
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[1])
        self.client.LogDbg(
            "resExchangeMultiple res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))