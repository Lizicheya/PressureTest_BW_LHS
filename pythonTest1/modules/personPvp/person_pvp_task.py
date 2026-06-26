# -*- coding: utf-8 -*-
import time
import gevent
from localData.errDef import GameErrIds

class PersonPvpTask():
    """个人Pvp"""
    def __init__(self, client):
        self.client = client

    def personPvpSignUp(self):
        """
        活动报名
        @return:
        """
        sproto_name = "personPvpSignUp"
        msg = {
            "actId": 300037,
            "sectionId": 6
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg("personPvpSignUp res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        err_code = res_pkt.get("err")
        if err_code == GameErrIds.SUCCESS:
            self.client.LogAuto("personPvpSignUp success")

    def enterScene(self):
        """
        进入战场
        @return:
        """
        pvp_scene = self.client.scene_task.get_scene_id(3000)
        sproto_name = "enterScene"
        msg = {
            "sceneId": pvp_scene,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg("enterScene res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        err_code = res_pkt.get("err")
        if err_code == GameErrIds.SUCCESS:
            self.client.LogAuto("enterScene success")

    def findSceneObjPvp(self):
        self.client.scene_task.findSceneObjMonsterPvp()

