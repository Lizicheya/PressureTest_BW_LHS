# -*- coding: utf-8 -*-
"""
@file   shop_taskset.py
@brief:

"""
import json


class ShopTask():
    """商店模块"""

    def __init__(self, client):
        self.client = client

    def getShopInfo(self, shop_id=1):
        """
        获取商店物品, shopId 1为基础商品 4联盟商品  6 神秘商人
        :return:
        """
        proto_name = "getShopInfo"
        msg = {
            "shopId": shop_id
        }
        res_pkt, sproto_info = self.client.SendAndRecv(proto_name, msg, ignoreErrs=[1])
        self.client.LogDbg(
            "getShopInfo res_pkt is {}, , sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt

    def buyShopItem(self, count=2, shop_id=60, slot_id=6005):
        """
        购买商店物品
        @param count: 物品数量
        @param shop_id: 商店ID
        @param slot_id: 槽位ID
        @return:
        """
        proto_name = "buyShopItem"
        msg = {
            "count": count,
            "shopId": shop_id,
            "slotId": slot_id,

        }
        res_pkt, sproto_info = self.client.SendAndRecv(proto_name, msg, ignoreErrs=[1])
        self.client.LogDbg(
            "buyShopItem res_pkt is {}, , sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt

    def refreshShop(self, shop_id=60):
        """
        refreshShop 2602 { #刷新商店
            request {
                shopId 0: uint32                   # 商店ID
            }
            response {
                shop 0: ComShop                     #商店数据同步
            }
        }
        """
        proto_name = "refreshShop"
        msg = {
            "shopId": shop_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(proto_name, msg, ignoreErrs=[1])
        self.client.LogDbg(
            "refreshShop res_pkt is {}, , sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt

    def buyActivityShopItem(self, item_id, activiy_id, count=1, ):
        """
        buyActivityShopItem 2604 { #购买活动商店物品
            request {
                activiyId 0: uint32                #活动ID
                itemId 1: uint32                   #购买物品ID
                count 2: uint32                    #购买商品次数
            }
            response {
                ress 2: *ComRes                     # 获得的资源
            }
        }
        """
        proto_name = "buyActivityShopItem"
        msg = {
            "activiyId": activiy_id,
            "itemId": item_id,
            "count": count
        }
        res_pkt, sproto_info = self.client.SendAndRecv(proto_name, msg, ignoreErrs=[1])
        self.client.LogDbg(
            "buyActivityShopItem res_pkt is {}, , sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt



