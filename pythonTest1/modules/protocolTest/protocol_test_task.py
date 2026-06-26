# -*- coding: utf-8 -*-
"""
@file   protocol_test_task.py
@brief:

"""
import json


class ProtocolTestTask():
    """商店模块"""

    def __init__(self, client):
        self.client = client

    # ===============achievementProto===========================
    def awardAchievementBox(self, box_id=200101):
        """
        awardAchievementBox 4401 { #领取成就宝箱奖励
            request {
                boxId 1: uint32     #宝箱ID
            }
            response {
                ress 0: *ComRes     # 获得的资源
            }
        }
        """
        proto_name = "awardAchievementBox"
        msg = {
            "boxId": box_id
        }
        res_pkt, sproto_info = self.client.SendAndRecv(proto_name, msg, ignoreErrs=[1])
        self.client.LogAuto(
            "awardAchievementBox res_pkt is {}, , sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt

    # ===============actBossProto===========================

    def openActBossBox(self, boxgroup=1, boxid=1):
        """
        openActBossBox 7056 { # boss活动副本内开宝箱
            request {
                boxgroup 0 : uint32             # 宝箱group id
                boxid 1 : uint32                # 宝箱id
            }
            response {
                boxes 0 : *ComIntBool()  # 开启的宝箱
                ress 1: *ComActBossBoxRess() # 获得的资源
                doors 2 : *ComIntBool()  # 开启的门
                k 3 : integer            # 触发的效果
            }
        }
        @return:
        """
        proto_name = "openActBossBox"
        msg = {
            "boxgroup": boxgroup,
            "boxid": boxid
        }
        res_pkt, sproto_info = self.client.SendAndRecv(proto_name, msg, ignoreErrs=[1])
        self.client.LogAuto(
            "openActBossBox res_pkt is {}, , sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt

        # ===============barrierRogueProto===========================
    def buyRogueShopItem(self, count=1, slotId=5):
        """
        buyRogueShopItem 7276 { # 商店购买
        request {
            slotId 1: uint32                   # 槽位ID
            count 2: uint32                    # 购买商品次数
        }
        response {
            slots 1: *ComRogueSlot(slotId)      # 商店数据
            ress 2: *ComRes                     # 获得的资源
        }
    }
        @return:
        """
        proto_name = "buyRogueShopItem"
        msg = {
            "count": count,
            "slotId": slotId
        }
        res_pkt, sproto_info = self.client.SendAndRecv(proto_name, msg, ignoreErrs=[1])
        self.client.LogAuto(
            "buyRogueShopItem res_pkt is {}, , sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt
