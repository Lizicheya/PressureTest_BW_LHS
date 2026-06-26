#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   com.py
'''

# 登录初始部队
import time

from localData.errDef import GameErrIds
import random
import json
from .scene_def import *
from modules.scene.scene_def import move_pos_list

ALL_TROOP_NUM = 0
ROBOT_SUCCESS_COUNT = {}


class SceneTask():
    def __init__(self, client):
        self.client = client

        self.monster_obj_id = 10001  # 一级怪
        self.boss_obj_id = 20001  # 一级BOSS
        self.res_obj_id = 30003  # 资源
        self.local_troop_can_speed_up = []  # 可加速队列
        self.enter_scene = False  # 进入场景
        self.set_auto_rally = False  # 是否设置
        self.monster_max_lv = 0  # 最大杀怪等级
        self.server_max_monster = 0  # 服务器最大怪物等级
        self.scenes = 0  # 场景ID，每个王国不一样

        self.troop_max_queue = False  # 队列满
        self.set_global_spro = False  # 是否设置全局推送
        self.alliance_build_target_id = 5463518165141815296  # 联盟战争目标建筑

        self.last_check_time = 0  # 上次校验时间
        self.check_interval_time = 300  # 校验间隔时间
        self.set_aoi = False  # 设置aoi
        self.move_medium_pos = False  # 迁城到中级地方【打高级怪的时候迁城】
        self.move_high_pos = False  # 迁城到高级地方

    def set_scene_global_sync(self):
        if not self.set_global_spro:
            if "syncRemoveSelfTroop" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncRemoveSelfTroop")
            if "syncAddBattlePanelInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncAddBattlePanelInfo")
            if "syncAddSceneObj" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncAddSceneObj")
            if "syncPlayerInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPlayerInfo")
                self.client.global_sync_key_list.append("lordKillNormalMonsterStat")
                self.client.global_sync_key_list.append("world")
            else:
                if "lordKillNormalMonsterStat" not in self.client.global_sync_pro_list:
                    self.client.global_sync_key_list.append("lordKillNormalMonsterStat")
                if "world" not in self.client.global_sync_pro_list:
                    self.client.global_sync_key_list.append("world")
            self.set_global_spro = True

    def enterScene(self):
        """
        sceneId是场景ID，在登录时候的syncLoginData中有
        @return:
        """
        self.client.LogDbg("Run in enterScene ************")
        if not self.scenes:
            # self.scenes = king_scene_dic.get(self.client.current_kid)
            self.client.LogDbg("world is {}".format(self.client.sync_data.world))
            print("enterScene中  world is", self.client.sync_data.world)
            world = self.client.sync_data.world
            if world:
                scenes = self.client.sync_data.world.get("scenes")
                if scenes is not None:
                    self.scenes = next(iter(scenes))
                    sproto_name = "enterScene"
                    msg = {"sceneId": self.scenes  # 王国1 35338588258304  # 105707332435968
                           }
                    res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.NOT_FOUND])
                    self.client.LogDbg(
                        "enterScene res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def get_scene_id(self, target_map):
        # world = self.client.sync_data.world
        scenes = self.client.sync_data.world.get("scenes")
        scenes_id = 0
        for scene_data in scenes.values():
            if scene_data['value'] == target_map:
                scenes_id = scene_data['key']
                break
        self.client.LogDbg("scenes_id is {}".format(scenes_id))
        return scenes_id

    def quitScene(self):
        """
        退出场景
        @return:
        """
        sproto_name = "quitScene"
        msg = {
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.NOT_FOUND])
        self.client.LogDbg(
            "quitScene res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    # 它能有效管理游戏对象，将游戏世界的坐标分割成网格，
    # 每个网格可看作一个容器，包含若干玩家，玩家拥有横纵坐标，属于某个网格，
    # 这样可以清晰地对游戏中的玩家对象进行组织和定位，实现对游戏对象的有效管理
    # 其他作用：不同灯塔之间的数据组合可看作相邻九宫格，AOI相关协议能精准处理这种数据同步，
    # 避免不必要的数据传输，从而减少服务器和客户端的负担，优化游戏性能
    def setAoiPos(self, cur_x=600, cur_y=600):
        # self.enterScene()
        self.client.LogDbg("Run in setAoiPos ************")
        print("Run in setAoiPos ************")
        if self.client.re_login:
            self.enter_scene = False
            self.scenes = 0
        if not self.enter_scene:
            self.client.LogDbg("Run in setAoiPos ************ 11111111")
            print("Run in setAoiPos ************111")
            castle_lv = self.client.sync_data.get_building_info(100)
            print("setAoiPos中 castle_lv = ", castle_lv)
            
            # --------------由于前面获取主堡等级失败，值为-1，暂时屏蔽玩家进入沙盘条件的判断------------
            # self.client.LogDbg("castle_lv is {}".format(castle_lv))
            # if castle_lv < 5:
            #     self.client.LogDbg("castle_lv is {} 111".format(castle_lv))
            #     return
            self.client.LogDbg("castle_lv is {} 222".format(castle_lv))
            self.enterScene()
            self.enter_scene = True
        else:
            self.client.LogDbg("enter_scene is {}".format(self.enter_scene))
        self.client.LogDbg("cur_x is {}, cur_y is {}".format(cur_x, cur_y))
        castle_lv = self.client.sync_data.get_building_info(100)
        self.client.LogDbg("castle_lv is {}".format(castle_lv))
        if not cur_x and not cur_y:
            cur_x = 600
            cur_y = 600
        cur_x = 0
        cur_y = 0
        sproto_name = "setAoiPos"
        msg = {
            "x": cur_x,
            "y": cur_y,
            "sceneId": self.scenes,
            "lod": 1,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.NOT_FOUND])
        self.client.LogDbg(
            "setAoiPos res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt

    def setAoiPosFirst(self):
        if not self.set_aoi:
            self.client.sync_data.get_base_info()
            res_pkt = self.setAoiPos(self.client.castle_x, self.client.castle_y)
            print("setAoiPosFirst中 setAoiPos后", res_pkt)
            
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                self.set_aoi = True

    def getObjDetailInfo(self, obj_id):
        sproto_name = "getObjDetailInfo"
        msg = {
            "objId": obj_id
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.NOT_FOUND])
        self.client.LogDbg(
            "getObjDetailInfo res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt

    def findSceneObjMonster(self, monster_lv=None, boj_ids={}):
        """
        怪物：objType 131 objCfgId 10001  BOS：objType 132 objCfgId 20001
        @return:
        """
        monster_id = None
        cur_x = 0
        cur_y = 0
        # if not self.server_max_monster:
        self.server_max_monster = self.get_max_monster_lv()
        self.monster_max_lv = self.client.sync_data.get_max_kill_monster()
        if monster_lv:
            if monster_lv <= self.monster_max_lv:
                self.monster_obj_id = 10001 + monster_lv - 1
            else:
                self.client.LogDbg("max_lv_1 is  {}".format(self.monster_max_lv))
                self.monster_obj_id = 10001 + self.monster_max_lv - 1
        else:
            self.client.LogDbg("max_lv is_2 {}".format(self.monster_max_lv))
            # monster_lv = self.monster_max_lv
            self.monster_obj_id = 10001 + self.monster_max_lv - 1
        self.client.LogDbg("Run in findSceneObjMonster")
        self.client.LogDbg(
            "self.server_max_monster is {}, monster_lv is {}".format(self.server_max_monster, monster_lv))
        if monster_lv and monster_lv > self.server_max_monster:
            self.client.heart_task.change_server_time(3600 * 24)
            self.client.LogAuto("##### monster_lv is {}, server_max_monster is {}, please wait".format(monster_lv,
                                                                                                       self.server_max_monster))
            return monster_id, cur_x, cur_y
        sproto_name = "findSceneObj"
        msg = {
            "isFullRes": False,
            "isIncludeOccupyRes": False,
            "isRadar": False,
            "objCfgId": self.monster_obj_id,
            "objIds": boj_ids,
            "objType": 131,
            # "scoreResourceLv": 1
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.NOT_FOUND
                                                                                     ])
        self.client.LogDbg(
            "findSceneObjMonster res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        result = res_pkt.get("result")
        err_code = res_pkt.get("err")
        if err_code == GameErrIds.NOT_ENTER_SCENE:
            self.client.LogDbg("findSceneObjMonster NOT_ENTER_SCENE, ****** 1")
            self.set_aoi = False
            self.setAoiPosFirst()

        if err_code == GameErrIds.NOT_FOUND or err_code == GameErrIds.CAN_NOT_FIND_OBJ or err_code == GameErrIds.CONDITION_NOT_MET:
            self.client.LogDbg("findSceneObjMonster CAN_NOT_FIND_OBJ")
            return 0, res_pkt, None
        self.client.LogDbg(
            "result_data is {}".format(result))
        if result:
            monster_id = result.get("objs")[0].get("id")
            cur_x = result.get("objs")[0].get("x")
            cur_y = result.get("objs")[0].get("y")
            self.client.LogDbg(
                "monster_id is {}".format(monster_id))
        return monster_id, cur_x, cur_y
    
    def findSceneObjMonster2(self, monster_lv=None, boj_ids={}):
        """
        压测学习使用   和上面的一样,但是不设置aoi(会提示没有get属性) ;
        怪物:objType 131 objCfgId 10001  BOS:objType 132 objCfgId 20001
        @return:
        """
        monster_id = None
        cur_x = 0
        cur_y = 0
        # if not self.server_max_monster:
        self.server_max_monster = self.get_max_monster_lv()
        self.monster_max_lv = self.client.sync_data.get_max_kill_monster()
        if monster_lv:
            if monster_lv <= self.monster_max_lv:
                self.monster_obj_id = 10001 + monster_lv - 1
            else:
                self.client.LogDbg("max_lv_1 is  {}".format(self.monster_max_lv))
                self.monster_obj_id = 10001 + self.monster_max_lv - 1
        else:
            self.client.LogDbg("max_lv is_2 {}".format(self.monster_max_lv))
            # monster_lv = self.monster_max_lv
            self.monster_obj_id = 10001 + self.monster_max_lv - 1
        self.client.LogDbg("Run in findSceneObjMonster")
        self.client.LogDbg(
            "self.server_max_monster is {}, monster_lv is {}".format(self.server_max_monster, monster_lv))
        if monster_lv and monster_lv > self.server_max_monster:
            self.client.heart_task.change_server_time(3600 * 24)
            self.client.LogAuto("##### monster_lv is {}, server_max_monster is {}, please wait".format(monster_lv,
                                                                                                       self.server_max_monster))
            return monster_id, cur_x, cur_y
        
        print("self.monster_obj_id =  ", self.monster_obj_id)     # 这里是有数据的
        
        # 程序说发搜索协议时要先进入场景，也就是设置aoi
        # if err_code == GameErrIds.NOT_ENTER_SCENE:
        #     self.client.LogDbg("findSceneObjMonster NOT_ENTER_SCENE, ****** 1")
        #     print("findSceneObjMonster NOT_ENTER_SCENE ")
        #     self.set_aoi = False
        #     print("self.set_aoi = False ")
        #     self.setAoiPosFirst()
        
        sproto_name = "findSceneObj"
        msg = {
            "isFullRes": False,
            "isIncludeOccupyRes": False,
            "isRadar": False,
            "objCfgId": self.monster_obj_id,
            "objIds": boj_ids,
            "objType": 131,
            # "scoreResourceLv": 1
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.NOT_FOUND
                                                                                     ])
        self.client.LogDbg(
            "findSceneObjMonster res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        # print(" 设置aoi前的 findSceneObjMonster res_pkt =", res_pkt)
        result = res_pkt.get("result")
        err_code = res_pkt.get("err")
        
        if err_code == GameErrIds.NOT_ENTER_SCENE:
            self.client.LogDbg("findSceneObjMonster NOT_ENTER_SCENE, ****** 1")
            print("findSceneObjMonster NOT_ENTER_SCENE ")
            self.set_aoi = False
            print("self.set_aoi = False ")
            self.setAoiPosFirst()
            
            # 因为未进入场景而导致搜索失败后，设置aoi后再次请求搜索
            res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.NOT_FOUND
                                                                                     ])
            print("设置aoi后重新搜索:findSceneObjMonster res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
            result = res_pkt.get("result")
            err_code = res_pkt.get("err")
            

        if err_code == GameErrIds.NOT_FOUND or err_code == GameErrIds.CAN_NOT_FIND_OBJ or err_code == GameErrIds.CONDITION_NOT_MET:
            self.client.LogDbg("findSceneObjMonster CAN_NOT_FIND_OBJ")
            return 0, res_pkt, None
        self.client.LogDbg(
            "result_data is {}".format(result))
        if result:
            monster_id = result.get("objs")[0].get("id")
            cur_x = result.get("objs")[0].get("x")
            cur_y = result.get("objs")[0].get("y")
            self.client.LogDbg(
                "monster_id is {}".format(monster_id))
        return result
    

    def findSceneObjMonsterPvp(self, pvp_type):
        monster_id = None
        cur_x = 0
        cur_y = 0
        score_lv = random.randint(1, 3)
        if pvp_type == 1:
            obj_id = 13001 + score_lv - 1
            obj_type = 131
        elif pvp_type == 2:
            obj_id = 13
            obj_type = 6
        elif pvp_type == 3:
            if score_lv == 1:
                obj_id = 11
                obj_type = 4
            elif score_lv == 2:
                obj_id = 7
                obj_type = 4
            else:
                obj_id = 2
                obj_type = 4
        else:
            obj_id = 12
            obj_type = 4
            score_lv = 4
        sproto_name = "findSceneObj"
        msg = {
            "isFullRes": False,
            "isIncludeOccupyRes": False,
            "isRadar": False,
            "objCfgId": obj_id,
            "objIds": {},
            "objType": obj_type,
            "scoreResourceLv": score_lv
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.NOT_FOUND
                                                                                     ])
        self.client.LogDbg(
            "findSceneObjMonsterPvp res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        result = res_pkt.get("result")
        err_code = res_pkt.get("err")

        if err_code == GameErrIds.NOT_FOUND or err_code == GameErrIds.CAN_NOT_FIND_OBJ or err_code == GameErrIds.CONDITION_NOT_MET:
            self.client.LogDbg("findSceneObjMonster CAN_NOT_FIND_OBJ")
            return 0, res_pkt, None
        self.client.LogDbg(
            "result_data is {}".format(result))
        if result:
            monster_id = result.get("objs")[0].get("id")
            cur_x = result.get("objs")[0].get("x")
            cur_y = result.get("objs")[0].get("y")
            self.client.LogDbg(
                "monster_id is {}".format(monster_id))
        return monster_id, cur_x, cur_y

    def findSceneObjBoss(self, boss_obj_id=None, obj_ids=[]):
        """
        Boss：objType 131 objCfgId 10001  BOS：objType 132 objCfgId 20001
        @return:
        """
        monster_id = 0
        cur_x = 0
        cur_y = 0
        if boss_obj_id:
            self.boss_obj_id = boss_obj_id
        self.client.LogDbg("Run in findSceneObjBoss")
        sproto_name = "findSceneObj"
        msg = {
            "isFullRes": False,
            "isIncludeOccupyRes": False,
            "isRadar": False,
            "objCfgId": self.boss_obj_id,
            "objIds": obj_ids,
            "objType": 132
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.NOT_FOUND
                                                                                     ])
        self.client.LogDbg(
            "findSceneObjMonster res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        result = res_pkt.get("result")
        err_code = res_pkt.get("err")
        if err_code == GameErrIds.NOT_ENTER_SCENE:
            self.client.LogDbg("findSceneObjMonster NOT_ENTER_SCENE, ****** 2")
            self.set_aoi = False
            self.enter_scene = False
            self.setAoiPosFirst()

        if err_code == GameErrIds.NOT_FOUND or err_code == GameErrIds.CAN_NOT_FIND_OBJ:
            self.client.LogDbg("findSceneObjBoss NOT_FOUND")
            # self.boss_obj_id += 1
            # return self.findSceneObjBoss()
        self.client.LogDbg(
            "result_data is {}".format(result))
        if result:
            monster_id = result.get("objs")[0].get("id")
            cur_x = result.get("objs")[0].get("x")
            cur_y = result.get("objs")[0].get("y")
            self.client.LogDbg(
                "monster_id is {}".format(monster_id))
        return monster_id, cur_x, cur_y

    def findSceneObjRes(self, res_obj_id=30003):
        """
        30001农场, 30011伐木场 30021岩石矿 30031 金币矿
        @param res_obj_id:
        @return:
        """
        if res_obj_id:
            self.res_obj_id = res_obj_id

        self.client.LogDbg("Run in findSceneObjRes")
        sproto_name = "findSceneObj"
        msg = {
            "isIncludeOccupyRes": False,
            "isRadar": False,
            "objCfgId": self.res_obj_id,
            "objIds": {},
            "objType": 2
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.NOT_FOUND])
        self.client.LogDbg(
            "findSceneObjRes res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        result = res_pkt.get("result")
        self.client.LogDbg(
            "result_data is {}".format(result))
        if res_pkt.get("err") == GameErrIds.NOT_ENTER_SCENE:
            self.client.LogDbg("findSceneObjMonster NOT_ENTER_SCENE, ****** 3")
            self.set_aoi = False
            self.scenes = 0
            self.enter_scene = False
            self.setAoiPosFirst()
        if res_pkt.get("err") == GameErrIds.SUCCESS:
            res_id = result.get("objs")[0].get("id")
            cur_x = result.get("objs")[0].get("x")
            cur_y = result.get("objs")[0].get("y")
        else:
            res_id = 0
            cur_x = 0
            cur_y = 0
        self.client.LogDbg(
            "res_id is {}".format(res_id))
        return res_id, cur_x, cur_y

    def troopSpeedUp(self, troop_id, loop_times=5):
        self.client.LogDbg("Run in troopSpeedUp")
        for i in range(loop_times):
            sproto_name = "troopSpeedUp"
            msg = {
                "items2use": {"230004": {
                    "key": 230004,
                    "value": 1
                }
                },
                "id": troop_id
            }
            res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                           ignoreErrs=[GameErrIds.NOT_FOUND, GameErrIds.STATUS_ERROR,
                                                                       GameErrIds.TROOP_ARRIVED])
            self.client.LogDbg(
                "troopSpeedUp res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
            if res_pkt.get("err") in [GameErrIds.STATUS_ERROR, GameErrIds.TROOP_ARRIVED]:  # ,
                self.client.sync_data.remove_troop(troop_id)
                self.client.LogDbg(
                    "After remove troop_can_speed_up is {}".format(self.client.sync_data.troop_can_speed_up))
                break
            elif res_pkt.get("err") == GameErrIds.SUCCESS:
                time.sleep(1)

    def moveCastle(self, center_x=675, center_y=221, range_num=30, move_times=20):
        """
        @param center_x:
        @param center_y:中心Y作弊
        @param range_num:范围
        @param move_times:移动次数
        @return:
        """
        self.client.LogDbg("move_times is {}".format(move_times))
        if not self.enter_scene:
            self.enterScene()
            self.enter_scene = True
        while move_times > 0:
            sproto_name = "moveCastle"
            pos_x = random.randint((center_x - range_num), (center_x + range_num))
            pos_y = random.randint((center_y - range_num), (center_y + range_num))
            msg = {
                "moveType": 1,
                "resExchanges": {
                    "240005": {
                        "key": 240005,
                        "value": 1}
                },
                "x": pos_x,
                "y": pos_y
            }
            res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                           ignoreErrs=[GameErrIds.PLACE_OBJ_FAIL,
                                                                       GameErrIds.PLACE_CASTLE_FAIL,
                                                                       GameErrIds.IN_RALLY,
                                                                       GameErrIds.CAN_NOT_FIND_OBJ,
                                                                       GameErrIds.NOT_FOUND,
                                                                       GameErrIds.LOWER_CASTLE_LV,
                                                                       ])
            self.client.LogDbg(
                "moveCastle res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
            if res_pkt.get("err") in [GameErrIds.PLACE_OBJ_FAIL, GameErrIds.PLACE_CASTLE_FAIL]:
                if move_times > 0:
                    move_times -= 1
            elif res_pkt.get("err") == GameErrIds.SUCCESS:
                self.client.castle_x = pos_x
                self.client.castle_y = pos_y
                return res_pkt
        return res_pkt

    def setAutoRallyInfo(self, is_open=True):
        """
        设置自动加入集结
        @return:
        """
        sproto_name = "setAutoRallyInfo"
        msg = {
            "addTroopType": 0,
            "isOpen": is_open,
            "selectedBoss": [5]
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.NOT_FOUND])
        self.client.LogDbg(
            "setAutoRallyInfo res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    # ======================================
    def getBuffHoldList(self):
        """
        获取联盟据点信息
        @return:
        """
        # self.enterScene()
        self.client.LogDbg("Run in getBuffHoldList")
        sproto_name = "getBuffHoldList"
        msg = {
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.NOT_FOUND])
        self.client.LogDbg(
            "getBuffHoldList res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        # target_id = res_pkt.get("result").get("forwardBuffHold").get("id")
        # result = res_pkt.get("result")
        # cur_x = result.get("forwardBuffHold").get("x")
        # cur_y = result.get("forwardBuffHold").get("y")
        target_id = 5464837901198035312
        cur_x = 736
        cur_y = 286
        return target_id, cur_x, cur_y

    def addAllTroop(self, army_info, hero_info=None, target_id=None, sync_pro=None, is_rally=False, rally_index=1,
                    is_radar=False, target_x=0, target_y=0, troop_type=1):
        """
        派遣所有类型部队
        @param target_id: 目标ID
        @param army_info: 部队信息
        @param hero_info: 英雄信息
        @param is_rally: 是否集结
        @param rally_index: 集结时间的Index
        """
        self.client.LogDbg("Run in addAllTroop")
        castle_lv = self.client.sync_data.get_building_info(100)
        self.client.LogDbg("castle_lv is {}".format(castle_lv))
        if castle_lv < 5:
            res_pkt = {"err": -2}
            sproto_info = {}
            return
        self.client.LogDbg("Run in addAllTroop")
        self.set_scene_global_sync()
        self.setAoiPosFirst()

        sproto_name = "addTroop"
        # self.setAoiPos(self.client.castle_x, self.client.castle_y)
        # troop_type = AddTroopType.get(troop_type)
        msg = {
            # "army": army_info,
            "heros": hero_info,
            "isRally": is_rally,
            "rallyReadyMinutesIndex": rally_index,
            "targetId": target_id,
            "isRadar": is_radar,
            "targetX": target_x,
            "targetY": target_y,
            "addTroopType": troop_type,
            "collectArmy": army_info,
            "collectIndex": 0,
        }
        if not is_rally:
            del msg['rallyReadyMinutesIndex']  # 如果个人战，则删除这个字段
            del msg['isRally']  # 如果个人战，则删除这个字段
        if not hero_info:
            del msg['heros']  # 如果没有英雄，就删除
        if is_radar:
            if 'army' in msg:  # 先检查键是否存在
                del msg['army']  # 如果不是雷达任务，删除
            del msg['isRally']  # 如果不是雷达任务，删除
            # del msg['heros']  # 如果不是雷达任务，删除
        if not is_radar:
            del msg['isRadar']  # 如果不是雷达任务，删除
        if not target_x:
            del msg['targetX']  # 没有X坐标，删除
        if not target_y:
            del msg['targetY']  # 没有X坐标，删除
        if not target_id:
            del msg['targetId']  # 没有X坐标，删除
        if troop_type != 2:
            del msg['collectArmy']  # 非采集队列，删除字段
            del msg['collectIndex']  # 非采集队列，删除字段
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, sync_pro=sync_pro,
                                                       ignoreErrs=[GameErrIds.NOT_FOUND,
                                                                   GameErrIds.STATION_MAX_TROOP,
                                                                   GameErrIds.USING,
                                                                   GameErrIds.TROOP_MAX_QUEUE,
                                                                   GameErrIds.HAS_START_RALLY,
                                                                   GameErrIds.HAS_JOIN_RALLY,
                                                                   GameErrIds.NOT_RALLYING,
                                                                   GameErrIds.NO_OBJ,
                                                                   GameErrIds.TROOP_MAX_CAPACITY,
                                                                   GameErrIds.TROOP_ARRIVED,
                                                                   ])
        self.client.LogDbg(
            "addAllTroop res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        self.client.heart_task.heartBeat()
        if res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
            pass
            # # 队列满的情况后面处理
            # if self.client.sync_data.troop_max_num < 4:
            #     castle_lv = self.client.sync_data.get_building_info(100)
            #     if castle_lv > 8:
            #         self.client.tech_task.tech_troop_queue()
        return res_pkt, sproto_info
    
    def addTroop_monster(self, army_info=None, hero_info=None, target_id=None, sync_pro=None, is_rally=False, rally_index=1,
                    is_radar=False, target_x=0, target_y=0, troop_type=1):
        """
        测试打怪压测用：派遣打怪部队
        """
        print("Run in addTroop_monster")
        self.set_scene_global_sync()
        self.setAoiPosFirst()
        
        army_info = {
                    "230011": {
                        "key": 230011,
                        "value": 3000
                }
                    }
        hero_info =  {
                    "1":{
                        "key": 1,
                        "value": 63503
                    },
                    "2":{
                        "key": 2,
                        "value": 63502
                    },
                    "3":{
                        "key": 3,
                        "value": 63501
                    },
                    "4":{
                        "key": 4,
                        "value": 62503
                    },
                    "5":{
                        "key": 5,
                        "value": 62502
                    }
                    }
        sproto_name = "addTroop"
        # self.setAoiPos(self.client.castle_x, self.client.castle_y)
        # troop_type = AddTroopType.get(troop_type)
        msg = {
            "army": army_info,
            "heros": hero_info,
            "isRally": is_rally,
            "rallyReadyMinutesIndex": rally_index,
            "targetId": target_id,
            "isRadar": is_radar,
            "targetX": target_x,
            "targetY": target_y,
            "isAutoBack": True,
            "formationId": 1
        }
        if not is_rally:
            del msg['rallyReadyMinutesIndex']  # 如果个人战，则删除这个字段
            del msg['isRally']  # 如果个人战，则删除这个字段
        if not hero_info:
            del msg['heros']  # 如果没有英雄，就删除
        if is_radar:
            if 'army' in msg:  # 先检查键是否存在
                del msg['army']  # 如果不是雷达任务，删除
            del msg['isRally']  # 如果不是雷达任务，删除
            # del msg['heros']  # 如果不是雷达任务，删除
        if not is_radar:
            del msg['isRadar']  # 如果不是雷达任务，删除
        if not target_x:
            del msg['targetX']  # 没有X坐标，删除
        if not target_y:
            del msg['targetY']  # 没有X坐标，删除
        if not target_id:
            del msg['targetId']  # 没有X坐标，删除
        # if troop_type != 2:
        #     del msg['collectArmy']  # 非采集队列，删除字段
        #     del msg['collectIndex']  # 非采集队列，删除字段
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, sync_pro=sync_pro,
                                                       ignoreErrs=[GameErrIds.NOT_FOUND,
                                                                   GameErrIds.STATION_MAX_TROOP,
                                                                   GameErrIds.USING,
                                                                   GameErrIds.TROOP_MAX_QUEUE,
                                                                   GameErrIds.HAS_START_RALLY,
                                                                   GameErrIds.HAS_JOIN_RALLY,
                                                                   GameErrIds.NOT_RALLYING,
                                                                   GameErrIds.NO_OBJ,
                                                                   GameErrIds.TROOP_MAX_CAPACITY,
                                                                   GameErrIds.TROOP_ARRIVED,
                                                                   ])
        self.client.LogDbg(
            "addAllTroop res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        self.client.heart_task.heartBeat()
        if res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
            pass
            # # 队列满的情况后面处理
            # if self.client.sync_data.troop_max_num < 4:
            #     castle_lv = self.client.sync_data.get_building_info(100)
            #     if castle_lv > 8:
            #         self.client.tech_task.tech_troop_queue()
        if res_pkt.get("err") != GameErrIds.SUCCESS:
            self.client.LogDbg(
                "addCastleTroop res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt, sproto_info
    

    def addCastleTroop(self, target_uid=0, target_id=None, is_rally=False, rally_index=1, join_troop=False):
        self.client.LogDbg("Run in addCastleTroop")
        # sproto_name = "addTroop"
        # self.setAoiPos(self.client.castle_x, self.client.castle_y)
        # target_id_list = [18014398510281992, 18014398510282000, 18014398510282008, 18014398510282016, 18014398510282024]
        # target_id = random.choice(target_id_list)
        target_id = target_id  # 18014398510281992 18014398510281992  1837468647967962378 1837468647967962378 18014398510284240
        if target_id:
            target_id = target_id
        elif target_uid:
            target_id = self.client.lord_task.get_target_id_by_uid(target_uid)
        army_info = self.client.army_task.set_troop_army_random_info()
        hero_info = self.client.hero_task.set_troop_hero_info()
        res_pkt, sproto_info = self.addAllTroop(target_id=target_id, army_info=army_info, hero_info=hero_info,
                                                sync_pro="syncAddSceneObj", is_rally=is_rally, rally_index=rally_index)
        # res_pkt, sproto_info = self.addAllTroop(target_id=target_id, army_info=army_info, hero_info=hero_info, is_rally=False, rally_index=1)
        self.client.LogDbg(
            "addCastleTroop res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        sync_recv = sproto_info.get("sync_recv")
        self.client.LogDbg("sync_recv is {}".format(sync_recv))
        if res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
            self.client.LogDbg("TROOP_MAX_QUEUE")
            self.troop_max_queue = True
        return res_pkt

    def addScoutTroop(self, target_id):
        sproto_name = "addTroop"
        msg = {
            "isScout": True,
            "targetId": target_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg,
                                                       ignoreErrs=[GameErrIds.NOT_FOUND,
                                                                   GameErrIds.STATION_MAX_TROOP,
                                                                   GameErrIds.USING,
                                                                   GameErrIds.TROOP_MAX_QUEUE,
                                                                   GameErrIds.HAS_START_RALLY,
                                                                   GameErrIds.HAS_JOIN_RALLY,
                                                                   GameErrIds.NOT_RALLYING,
                                                                   GameErrIds.NO_OBJ,
                                                                   GameErrIds.TROOP_MAX_CAPACITY,
                                                                   GameErrIds.TROOP_ARRIVED,
                                                                   ])
        self.client.LogDbg(
            "addScoutTroop res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def addMonsterTroop(self, target_id=None, is_rally=False, rally_index=None, is_radar=False, troop_type=1):
        self.client.LogDbg("target_id is {}, troop_type is {}".format(target_id, troop_type))
        self.client.LogDbg("Run in addMonsterTroop")
        if not target_id:
            target_id, cur_x, cur_y = self.findSceneObjMonster()
        if target_id:
            # army_info = self.client.army_task.set_troop_army_info(is_rally=is_rally)
            army_info = self.client.army_task.set_troop_army_random_info(troop_type=troop_type, max_army=True)
            self.client.LogDbg("army_info is {}".format(army_info))
            # army_info = self.client.army_task.set_troop_army_info(army_id=230011, army_count=50)
            if not is_radar:
                hero_info = self.client.hero_task.set_troop_hero_info()
            else:
                hero_info = {}
            res_pkt, sproto_info = self.addAllTroop(target_id=target_id, army_info=army_info, hero_info=hero_info,
                                                    sync_pro=["syncAddSceneObj", "syncPlayerInfo"], is_rally=is_rally,
                                                    rally_index=rally_index, is_radar=is_radar, troop_type=troop_type)
            self.client.LogDbg(
                "addMonsterTroop res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
            sync_recv = sproto_info.get("sync_recv")
            self.client.LogDbg("sync_recv is {}".format(sync_recv))
            if res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
                self.client.LogDbg("TROOP_MAX_QUEUE")
                # self.speed_up_all_troop()

            elif res_pkt.get("err") == GameErrIds.SUCCESS:
                # troop_id = res_pkt.get("result").get("troopId")
                pass
                # 通过推送获取到队列ID
                # if not sync_recv:
                #     self.client.RecvSyncInfo(sync_pro=["syncAddSceneObj"])
                # self.afterTroopSpeedUp()
            return res_pkt
        else:
            res_pkt = {"err": -1}
            # res_pkt["err"] = -1
            return res_pkt

    def addAllianceTroop(self, target_id=None, is_rally=False, rally_index=1):
        global ALL_TROOP_NUM
        global ROBOT_SUCCESS_COUNT
        self.client.LogDbg("Run in addAllianceTroop")
        self.client.LogDbg("target_id is {}".format(target_id))
        army_info = self.client.army_task.set_troop_army_random_info(train_army=False)
        hero_info = self.client.hero_task.set_troop_hero_info()  # hero_info=hero_info,
        res_pkt, sproto_info = self.addAllTroop(target_id=target_id, hero_info=hero_info, army_info=army_info,
                                                sync_pro=["syncAddSceneObj"], is_rally=is_rally,
                                                rally_index=rally_index)
        self.client.LogDbg(
            "addAllianceTroop res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        sync_recv = sproto_info.get("sync_recv")
        self.client.LogDbg("sync_recv is {}".format(sync_recv))
        if res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
            self.client.LogDbg("TROOP_MAX_QUEUE")
            # self.speed_up_all_troop()

        elif res_pkt.get("err") == GameErrIds.SUCCESS:
            ALL_TROOP_NUM += 1
            if self.client.uid in ROBOT_SUCCESS_COUNT:
                ROBOT_SUCCESS_COUNT[self.client.aid] += 1
            else:
                ROBOT_SUCCESS_COUNT[self.client.aid] = 1
            # if self.client.client_id == 1:
            #     self.client.LogAuto("ALL_TROOP_NUM is {}".format(ALL_TROOP_NUM))
            #     self.client.LogAuto("ROBOT_SUCCESS_COUNT is {}".format(ROBOT_SUCCESS_COUNT))
            pass
            # 通过推送获取到队列ID
            # if not sync_recv:
            #     self.client.RecvSyncInfo(sync_pro=["syncAddSceneObj"])
            # self.afterTroopSpeedUp()
        if self.client.client_id == 1:
            self.client.LogAuto("ALL_TROOP_NUM is {}".format(ALL_TROOP_NUM))
            self.client.LogAuto("ROBOT_SUCCESS_COUNT is {}".format(ROBOT_SUCCESS_COUNT))
        return res_pkt

    def send_troop_log(self):
        global ALL_TROOP_NUM
        global ROBOT_SUCCESS_COUNT
        self.client.LogAuto("ALL_TROOP_NUM is {}".format(ALL_TROOP_NUM))
        self.client.LogAuto("ROBOT_SUCCESS_COUNT is {}".format(ROBOT_SUCCESS_COUNT))

    def addResTroop(self, res_obj_id=30003, wait_time=1, troop_type=2):
        """
        采集资源
        @param res_obj_id:
        @param wait_time:
        @return:
        """

        self.client.LogDbg("Run in addResTroop, res_obj_id is {}, troop_type is {}".format(res_obj_id, troop_type))
        target_id, cur_x, cur_y = self.findSceneObjRes(res_obj_id)
        # army_info = self.client.army_task.set_troop_army_info()
        self.client.LogDbg("target_id is {}".format(target_id))
        # 设置随机士兵
        if target_id:
            self.client.LogDbg("Run in addResTroop, res_obj_id is {}, troop_type is {}".format(res_obj_id, troop_type))
            army_info = self.client.army_task.set_troop_army_random_info(troop_type=troop_type)

            # army_info = self.client.army_task.set_troop_army_random_info(max_army=True)
            hero_info = self.client.hero_task.set_troop_hero_info(troop_type=troop_type)
            res_pkt, sproto_info = self.addAllTroop(target_id=target_id, army_info=army_info, hero_info=hero_info,
                                                    troop_type=troop_type,
                                                    sync_pro=["syncAddSceneObj", "syncPlayerInfo"])
            self.client.LogDbg(
                "addResTroop res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
            if res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
                self.client.LogDbg("TROOP_MAX_QUEUE")

                # self.speed_up_all_troop()

            elif res_pkt.get("err") == GameErrIds.SUCCESS:
                self.client.LogDbg("Wait COLLECT_RESOURCE")
                time.sleep(wait_time)
        else:
            self.client.LogDbg("target_id is None *****")
            res_pkt = {"err": -1}
        return res_pkt

    def addPvpTroop(self, target_id=90908029406937088):
        """
        采集资源
        @param target_id:
        @return:
        """
        # army_info = self.client.army_task.set_troop_army_info()
        # 设置随机士兵
        if target_id:
            army_info = self.client.army_task.set_pvp_army_random_info()
            # hero_info = self.client.hero_task.set_troop_hero_info()
            res_pkt, sproto_info = self.addAllTroop(target_id=target_id, army_info=army_info,
                                                    sync_pro=["syncAddSceneObj", "syncPlayerInfo"])
            self.client.LogDbg(
                "addResTroop res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
            if res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
                self.client.LogDbg("TROOP_MAX_QUEUE")
            elif res_pkt.get("err") == GameErrIds.SUCCESS:
                self.client.LogDbg("Wait COLLECT_RESOURCE")
        else:
            res_pkt = {"err": -1}
        return res_pkt

    def addPvpMonsterTroop(self, target_id=None, is_rally=False, rally_index=None, is_radar=False):
        self.client.LogDbg("Run in addPvpMonsterTroop")
        if not target_id:
            pvp_type = random.randint(1, 4)
            target_id, cur_x, cur_y = self.findSceneObjMonsterPvp(pvp_type)

        if target_id:
            if pvp_type == 2:
                if target_id:
                    self.addScoutTroop(target_id)
            else:
                # army_info = self.client.army_task.set_troop_army_info(is_rally=is_rally)
                army_info = self.client.army_task.set_pvp_army_random_info(max_army=True)
                # army_info = self.client.army_task.set_troop_army_info(army_id=230011, army_count=50)
                if not is_radar:
                    hero_info = self.client.hero_task.set_troop_hero_info()
                else:
                    hero_info = {}
                res_pkt, sproto_info = self.addAllTroop(target_id=target_id, army_info=army_info, hero_info=hero_info,
                                                        sync_pro=["syncAddSceneObj", "syncPlayerInfo"],
                                                        is_rally=is_rally, rally_index=rally_index, is_radar=is_radar)
                self.client.LogDbg(
                    "addMonsterTroop res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
                sync_recv = sproto_info.get("sync_recv")
                self.client.LogDbg("sync_recv is {}".format(sync_recv))
                if res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
                    self.client.LogDbg("TROOP_MAX_QUEUE")
                    # self.speed_up_all_troop()

                elif res_pkt.get("err") == GameErrIds.SUCCESS:
                    # troop_id = res_pkt.get("result").get("troopId")
                    pass
                    # 通过推送获取到队列ID
                    # if not sync_recv:
                    #     self.client.RecvSyncInfo(sync_pro=["syncAddSceneObj"])
                    # self.afterTroopSpeedUp()
                return res_pkt
        else:
            res_pkt = {"err": -1}
            # res_pkt["err"] = -1
            return res_pkt

    def afterTroopSpeedUp(self):
        self.client.LogDbg("Run in afterTroopSpeedUp")
        troop_id = None
        if self.client.sync_data.troop_can_speed_up:
            troop_id = random.choice(self.client.sync_data.troop_can_speed_up)
        if troop_id:
            self.client.LogDbg("troop_id is {}".format(troop_id))
            self.client.scene_task.troopSpeedUp(troop_id, loop_times=5)

    def speed_up_all_troop(self, loop_times=5):
        """
        当部队数量满的时候，加速所有部队
        """
        self.client.LogDbg("Run in speed_up_all_troop")
        for troop_id in self.client.lord_task.default_troop_list:
            self.client.scene_task.troopSpeedUp(troop_id, loop_times=loop_times)
            time.sleep(2)
        self.client.heart_task.heartBeat()

    def speed_up_random_troop(self, loop_times=5):
        """
        当部队数量满的时候，随机加速一个队列
        """
        self.client.LogDbg("Run in speed_up_random_troop")
        troop_id = random.choice(self.client.lord_task.default_troop_list)
        self.client.scene_task.troopSpeedUp(troop_id, loop_times=loop_times)

    def speed_up_troop(self, loop_times=5):
        """
        当部队数量满的时候，随机加速一个队列
        """
        self.client.LogDbg("Run in speed_up_troop")
        if self.client.sync_data.troop_can_speed_up:
            for troop_id in self.client.sync_data.troop_can_speed_up:
                self.client.scene_task.troopSpeedUp(troop_id, loop_times=loop_times)

    def get_self_troop_info(self):
        """
        登录获取初始部队信息
        """
        troop_list = []
        self.client.scene_task.setAoiPos(self.client.castle_x, self.client.castle_y)
        self.client.RecvSyncInfo(sync_pro="syncAoiUpdateData")
        new_scene_objs = self.client.lord_task.player_all_module_info.get("newSceneObjs")
        if new_scene_objs:
            for troop_info in new_scene_objs:
                if troop_info.get("ownerId") == self.client.uid and troop_info.get("type") == 102:
                    troop_id = troop_info.get("id")
                    troop_list.append(troop_id)
            self.client.LogDbg("troop_list is {}".format(troop_list))
        self.local_troop_can_speed_up = troop_list
        return troop_list

    def addCastleAllTroop(self, target_id=18014398510281992):
        self.client.LogDbg("Run in addCastleTroop")
        # sproto_name = "addTroop"
        # self.setAoiPos(self.client.castle_x, self.client.castle_y)
        target_id = target_id  # 18014398510281992 18014398510281992  1837468647967962378 1837468647967962378
        army_info = self.client.army_task.set_troop_army_info()
        hero_info = self.client.hero_task.set_troop_hero_info()
        for i in range(1, 5):
            res_pkt, sproto_info = self.addAllTroop(target_id=target_id, army_info=army_info, hero_info=hero_info,
                                                    sync_pro=None)
            if res_pkt.get("err") != GameErrIds.SUCCESS:
                self.client.LogDbg(
                    "addCastleTroop res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
                break
        self.speed_up_all_troop()

    def troop_check(self):
        """
        校验所有部队
        @return:
        """
        now_time = time.time()
        if now_time - self.last_check_time < self.check_interval_time:
            return
        else:
            self.last_check_time = now_time
        if self.client.sync_data.all_self_troop:
            self.client.LogDbg("all_self_troop is {}".format(self.client.sync_data.all_self_troop))
            for troop_info in self.client.sync_data.all_self_troop.values():
                self.client.LogDbg("troop_info is {}".format(troop_info))
                troop_status = troop_info.get("status")
                path = troop_info.get("troop").get("path")
                troop_id = troop_info.get("id")
                if troop_status in [SceneObjStatusType.get("MARCHING"), SceneObjStatusType.get("BACK_CASTLE"),
                                    SceneObjStatusType.get("RALLY_JOINING")]:
                    if path:
                        self.client.LogDbg("troop_id: {} check path pass".format(troop_id))
                    else:
                        self.client.LogAuto("troop_id: {} check path failed".format(troop_id))
                        dingding_msg = ("troop_id: {} check path failed".format(troop_id))
                        self.client.common_fun.send_dingding_msg(dingding_msg)
                    start_time = troop_info.get("troop").get("startWalkRateTS")
                    total_time = troop_info.get("troop").get("initTotalTime")
                    self.client.LogDbg("start_time is {}, total_time is {}".format(start_time, total_time))
                    cur_server_time = self.client.sync_data.get_server_time()
                    if start_time + total_time >= cur_server_time:
                        self.client.LogDbg("troop_id: {} check time pass".format(troop_id))
                    else:
                        self.client.LogAuto("troop_id: {} check time failed".format(troop_id))
                        dingding_msg = ("{} troop_id: {} check time failed".format(self.client.uid, troop_id))
                        self.client.common_fun.send_dingding_msg(dingding_msg)

    # ===============================================
    def get_max_monster_lv(self):
        self.client.sync_data.get_server_time()
        server_day = self.client.sync_data.cur_server_day
        keys = sorted(SERVER_MAX_MONSTER.keys())
        for k in reversed(keys):
            if server_day >= k:
                return SERVER_MAX_MONSTER[k]
        return None

    # ===============================战斗相关可调用======================================
    def addCastleTroopTimes(self, target_uid=100005, troop_times=1000, speed_up=True, speed_times=5):
        """
        攻打完成城堡
        @param target_uid:目标uid
        @param troop_times:循环攻打次数
        @param speed_up:是否加速
        @param speed_times:加速次数
        """
        cur_lv = self.client.sync_data.get_building_info(100)
        if cur_lv < 5:
            return
        while troop_times > 0:
            res_pkt = self.addCastleTroop(target_uid=target_uid)
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                troop_times -= 1
            elif res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
                self.speed_up_all_troop()
            if speed_up:
                if self.client.sync_data.troop_can_speed_up:
                    troop_id = random.choice(self.client.sync_data.troop_can_speed_up)
                    self.client.LogDbg("troop_id is {}".format(troop_id))
                    self.client.scene_task.troopSpeedUp(troop_id, loop_times=speed_times)
                else:
                    self.client.LogDbg("troop_can_speed_up is none")

    def addCastleMassTroopTimes(self, target_uid=100005, troop_times=1000, speed_up=True, speed_times=5):
        """
        集结攻打完成城堡
        @param target_uid:目标uid
        @param troop_times:循环攻打次数
        @param speed_up:是否加速
        @param speed_times:加速次数
        """
        cur_lv = self.client.sync_data.get_building_info(100)
        if cur_lv < 5:
            return
        while troop_times > 0:
            res_pkt = self.addCastleTroop(target_uid=target_uid, is_rally=True)
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                troop_times -= 1
            if speed_up:
                if self.client.sync_data.troop_can_speed_up:
                    troop_id = random.choice(self.client.sync_data.troop_can_speed_up)
                    self.client.LogDbg("troop_id is {}".format(troop_id))
                    self.client.scene_task.troopSpeedUp(troop_id, loop_times=speed_times)
                else:
                    self.client.LogDbg("troop_can_speed_up is none")
            # 加入集结
            # self.client.RecvSyncInfo(sync_pro="syncAddBattlePanelInfo")
            if self.client.sync_data.troop_can_mass:
                self.client.alliance_task.join_mass_troop()

    def addMonsterTroopTimes(self, troop_times=1000, monster_lv=0, speed_up=True, speed_times=10):
        """
        攻打完怪物
        @param monster_lv: 打怪等级
        @param troop_times:循环攻打次数
        @param speed_up:是否加速
        @param speed_times:加速次数
        """

        cur_lv = self.client.sync_data.get_building_info(100)
        if cur_lv < 5:
            return
        lv_153 = self.client.sync_data.get_building_info(153)
        # 当探索方舟还没建的时候，退出
        if not lv_153:
            return
        lv_109 = self.client.sync_data.get_building_info(109)
        if not lv_109:
            self.client.city_task.BuildBuilding(109, 1, is_fast=True)
            self.client.alliance_task.createAndJoinAlliance(alliance_task=True)
        if monster_lv >= 13 and monster_lv < 20:
            if not self.move_medium_pos:
                pos_x, pos_y = random.choice(res_medium_pos)
                res_pkt = self.client.scene_task.moveCastle(pos_x, pos_y)
                if res_pkt.get("err") == GameErrIds.SUCCESS:
                    self.move_medium_pos = True

        elif monster_lv > 21:
            if not self.move_high_pos:
                pos_x, pos_y = random.choice(res_large_pos)
                res_pkt = self.client.scene_task.moveCastle(pos_x, pos_y)
                if res_pkt.get("err") == GameErrIds.SUCCESS:
                    self.move_high_pos = True

        while troop_times > 0:
            # 先不处理
            # if monster_lv >= 10:
            #     self.client.lord_task.up_lord_power()
            target_id, cur_x, cur_y = self.client.scene_task.findSceneObjMonster(monster_lv=monster_lv)
            if target_id:
                res_pkt = self.addMonsterTroop(target_id=target_id)
                if res_pkt.get("err") == GameErrIds.SUCCESS:
                    if monster_lv <= self.monster_max_lv:
                        troop_times -= 1
                    self.client.LogDbg("troop_times is {}".format(troop_times))
                    if speed_up:
                        troop_id = res_pkt.get("result").get("troopId")
                        if troop_id:
                            # if self.client.sync_data.troop_can_speed_up:
                            troop_id = random.choice(self.client.sync_data.troop_can_speed_up)
                            self.client.LogDbg("troop_id is {}".format(troop_id))
                            self.client.scene_task.troopSpeedUp(troop_id, loop_times=speed_times)
                        else:
                            self.client.LogDbg("troop_can_speed_up is none")
                elif res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
                    self.client.LogDbg("TROOP_MAX_QUEUE")
                else:
                    # 遇到错误，退出
                    break
            else:
                if cur_x != 0:
                    find_scene_err = cur_x.get("err")
                    if find_scene_err == GameErrIds.CAN_NOT_FIND_OBJ:
                        self.client.LogAuto("***** findSceneObjMonster CAN_NOT_FIND_OBJ")
                    else:
                        self.client.LogAuto("***** findSceneObjMonster {}".format(find_scene_err))
                break

    def addMonsterMassTroopTimes(self, troop_times=1000, boss_obj_id=20001, obj_ids=[2384270247220805632],
                                 auto_rally=True, speed_up=True, speed_times=5, troop_type=1):
        """
        攻打完成城堡
        @param boss_obj_id:BOSS的id
        @param troop_times:循环攻打次数
        @param speed_up:是否加速
        @param speed_times:加速次数
        @param obj_ids:BOSS的ID列表
        @param auto_rally:是否主动加入集结
        """
        cur_lv = self.client.sync_data.get_building_info(100)
        if cur_lv < 5:
            return
        # 集结比较慢，只集结一次
        if auto_rally and not self.set_auto_rally:
            self.setAutoRallyInfo()
            self.set_auto_rally = True

        target_id, cur_x, cur_y = self.findSceneObjBoss(boss_obj_id=boss_obj_id,
                                                        obj_ids=obj_ids)
        if target_id:
            self.client.LogDbg("target_id is {}".format(target_id))
            res_pkt = self.addMonsterTroop(target_id=target_id, is_rally=True, rally_index=1, troop_type=troop_type)
        if self.client.sync_data.troop_can_mass:
            self.client.alliance_task.join_mass_troop()
        if speed_up:
            if self.troop_max_queue:
                self.speed_up_all_troop()
                self.troop_max_queue = False
            if self.client.sync_data.troop_can_speed_up:
                troop_id = random.choice(self.client.sync_data.troop_can_speed_up)
                self.client.LogDbg("troop_id is {}".format(troop_id))
                self.client.scene_task.troopSpeedUp(troop_id, loop_times=speed_times)
            else:
                self.client.LogDbg("troop_can_speed_up is none")

    def addStrongholdTroop(self, target_id=5463518165141815296, is_rally=True, troop_times=1000, speed_up=True,
                           speed_times=5):
        """
        单人或者集结攻打据点
        @param target_id:据点id  5463518165141815296坐标(589,215)  5464837901217824768
        @param troop_times:循环攻打次数
        @param is_rally:是否集结
        @param speed_times:加速次数
        """
        while troop_times > 0:
            res_pkt = self.addAllianceTroop(target_id=target_id)  # 5464837901217824768
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                troop_times -= 1

            # 是否集结
            if is_rally:
                self.client.scene_task.addAllianceTroop(target_id=target_id, is_rally=True, rally_index=1)

            # 加入集结
            # self.client.RecvSyncInfo(sync_pro="syncAddBattlePanelInfo")
            if self.client.sync_data.troop_can_mass:
                self.client.alliance_task.join_mass_troop()

            if speed_up:
                if self.troop_max_queue:
                    self.speed_up_all_troop()
                    self.troop_max_queue = False
                if self.client.sync_data.troop_can_speed_up:
                    troop_id = random.choice(self.client.sync_data.troop_can_speed_up)
                    self.client.LogDbg("troop_id is {}".format(troop_id))
                    self.client.scene_task.troopSpeedUp(troop_id, loop_times=speed_times)
                else:
                    self.client.LogDbg("troop_can_speed_up is none")

    def addResTroopTimes(self, troop_times=1, res_type=1001, speed_up=True, speed_times=10, wait_time=1, res_count=1000,
                         day_task=False):
        """
        采集
        @param res_type: 采集资源类型
        @param troop_times:循环采集次数
        @param speed_up:是否加速
        @param speed_times:加速次数
        @param wait_time:等待时间
        @param wait_time:等待时间
        """
        cur_lv = self.client.sync_data.get_building_info(100)
        if cur_lv < 5:
            return
        # return
        self.client.LogDbg("Run in addResTroopTimes, res_type is {}".format(res_type))
        res_troop_num = len(self.client.sync_data.all_res_troop)
        if day_task:
            max_res_troop = 4
        else:
            max_res_troop = 2

        if res_troop_num < max_res_troop:
            if not res_type:
                res_type = random.choice(list(RES_OBJ_ID_DEF.keys()))
            res_obj_id_list = RES_OBJ_ID_DEF.get(res_type)
            if res_count < 500000:
                res_obj_id = res_obj_id_list[0]
            else:
                res_obj_id = res_obj_id_list[1]
            res_pkt = self.addResTroop(res_obj_id=res_obj_id, wait_time=wait_time, troop_type=2)
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                self.client.LogDbg("troop_times is {}".format(troop_times))
                if speed_up:
                    if self.client.sync_data.troop_can_speed_up:
                        troop_id = random.choice(self.client.sync_data.troop_can_speed_up)
                        self.client.LogDbg("troop_id is {}".format(troop_id))
                        self.troopSpeedUp(troop_id, loop_times=speed_times)
                    else:
                        self.client.LogDbg("troop_can_speed_up is none")
            elif res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
                if self.client.sync_data.troop_max_num < 5:
                    self.client.LogDbg("Research to add troop num")
                    self.client.tech_task.ResearchTech(3034)
                else:
                    pos_x, pos_y = random.choice(move_pos_list)
                    self.client.scene_task.moveCastle(pos_x, pos_y)
            elif res_pkt.get("err") == -1:
                pass
                # 暂时不迁城
                # 资源点没有资源
                # if res_count < 100000:
                #     pos_x, pos_y = random.choice(res_medium_pos)
                #     res_pkt = self.client.scene_task.moveCastle(pos_x, pos_y)
                # elif res_count > 10000 and res_count < 1000000:
                #     pos_x, pos_y = random.choice(res_medium_pos)
                #     res_pkt = self.client.scene_task.moveCastle(pos_x, pos_y)
                #     if res_pkt.get("err") == GameErrIds.SUCCESS:
                #         self.move_medium_pos = True
                # else:
                #     pos_x, pos_y = random.choice(res_large_pos)
                #     res_pkt = self.client.scene_task.moveCastle(pos_x, pos_y)
                #     if res_pkt.get("err") == GameErrIds.SUCCESS:
                #         self.move_high_pos = True

        else:
            if not day_task:
                self.client.heart_task.change_server_time(86400)
                self.client.LogAuto("res_troop_num is more than 2")

            # pos_x, pos_y = random.choice(move_pos_list)
            # self.client.scene_task.moveCastle(pos_x, pos_y)

    def addAllianceResTroop(self, target_id=3693093608825618432, troop_times=1000, speed_up=True, speed_times=5):
        """
        采集联盟资源矿
        @param target_id:目标id  3693093608825618432
        @param troop_times:循环攻打次数
        @param speed_times:加速次数
        """
        cur_lv = self.client.sync_data.get_building_info(100)
        if cur_lv < 5:
            return
        while troop_times > 0:
            res_pkt = self.addAllianceTroop(target_id=target_id)  # 5464837901217824768
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                troop_times -= 1
            elif res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
                self.client.scene_task.speed_up_all_troop(2)
            if speed_up:
                if self.client.sync_data.troop_can_speed_up:
                    troop_id = random.choice(self.client.sync_data.troop_can_speed_up)
                    self.client.LogDbg("troop_id is {}".format(troop_id))
                    self.client.scene_task.troopSpeedUp(troop_id, loop_times=speed_times)
                else:
                    self.client.LogDbg("troop_can_speed_up is none")




