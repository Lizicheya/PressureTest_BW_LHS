# -*- coding: utf-8 -*-
"""
@file   pve_battle_task.py
@brief:
"""
from localData.errDef import GameErrIds
from time import sleep
import random
from modules.common.Types import Tables


class PveBattleTask():
    """PVE挑战"""
    _shared_table_pve_lv = None

    def __init__(self, client):
        self.client = client

        self.table_pve_lv = self.get_shared_pve_lv()  # pve章节表

        self.set_save_battle_formation = False      # 设置阵容
        self.set_global_spro = False  # 设置全局推送接收
        self.pass_max_lev = 0           # 已过最大关卡
        self.battle_max_lev = 3006030     # 关卡最大值

        self.move_153 = False           # 移动建筑
        self.pass_max_tower = 0         # 已过最大塔

    def set_pve_global_sync(self):
        if not self.set_global_spro:
            if "syncPlayerInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPlayerInfo")
                self.client.global_sync_key_list.append("cityPveData")
                self.client.global_sync_key_list.append("pveBossTower")
            elif "cityPveData" not in self.client.global_sync_key_list:
                self.client.global_sync_key_list.append("cityPveData")
            elif "pveBossTower" not in self.client.global_sync_key_list:
                self.client.global_sync_key_list.append("pveBossTower")
            self.set_global_spro = True

    @classmethod
    def get_shared_pve_lv(cls):
        """
        初始化 pveChapterLevel
        @return:
        """
        if cls._shared_table_pve_lv is None:
            cls._shared_table_pve_lv = Tables.get_shared_table_pve_lv()
        return cls._shared_table_pve_lv
    
    def get_pve_info(self, pve_lv):
        """
        获取 pve信息
        @param pve_lv: pve ID
        """        

        pve_next_id = self.table_pve_lv.get(pve_lv).nextLevel
        self.client.LogDbg("pve_next_id is {}".format(pve_next_id))
        return pve_next_id

    def cityPveSaveBattleFormation(self, mode=0, hero_id=64102):
        """
        保存战斗阵容
        """
        # 生成攻击阵型
        # 随机抽取最多 max_heroes_to_select 个不重复的英雄
        num_heroes = len(self.client.sync_data.hero_list)
        max_heroes_to_select = min(num_heroes, 15)  # 最多选择15个，但不超过可用的数量
        hero_id_list = random.sample(self.client.sync_data.hero_list, k=max_heroes_to_select)
        attack_formation = []
        num_rows = (len(hero_id_list) + 4) // 5  # 每行最多5个英雄，计算需要的行数

        for i in range(num_rows):  # 循环行数
            formation_row = {
                "key": i + 1,
                "value": [
                    {"key": j + 1, "value": hero_id_list[i * 5 + j]}
                    for j in range(min(5, len(hero_id_list) - i * 5))  # 确保不超出范围
                ]
            }
            attack_formation.append(formation_row)

        teams = {
                2: {"army": {230011: 1}, "heroId": 64202, "index": 2},
                5: {"army": {230011: 1}, "heroId": 64307, "index": 5},
                8: {"army": {230011: 1}, "heroId": 64203, "index": 8}
            }
        armys = [
                {
                    "key": 230011,
                    "value": 1
                }
                ]
        
        teams = {
            "key": 1,
            "value": {
                "2": {
                    "army": armys,
                    "heroId": hero_id,
                    "index": 2
                }               
            }
        }
        


        sproto_name = "cityPveSaveBattleFormation"
        msg = {
                "formation":{
                    "mode": mode,
                    "team": [teams]
                }
            }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
                                                                                     ])
        self.client.LogDbg("cityPveSaveBattleFormation res_pkt is {}".format(res_pkt))

    def cityPveBattleResult(self, level_id=1):
        """
        内城PVE战斗结果
        """
        # if level_id >= 8040:
        #     self.client.hero_task.up_hero_power()
        # hero_id_list = random.sample(self.client.sync_data.hero_list, k=3)
        # hero_1 = hero_id_list[0]
        # hero_2 = hero_id_list[1]
        # hero_3 = hero_id_list[2]
        
        self.client.LogDbg("level_id is {}".format(level_id))
        # 升级领主战力
        # self.client.hero_task.up_hero_power()
        hero_info = self.generate_hero_info()     
        army_info = self.client.army_task.set_troop_army_random_info()   
        sproto_name = "cityPveBattleResult"
        # armys = [
        #         {
        #             "key": 230011,
        #             "value": 1
        #         }
        #         ]
        
        teams = {
            "key": 1,
            "value": {
                "2": {
                    "army": army_info,
                    "heroId": 64102,
                    "index": 2
                }               
            }
        }
         
        mode = self.table_pve_lv.get(level_id).modeType    
        msg = {
            
            "formation":{
                "mode": 0,
                "team": [teams]
            },
            
            "levelId": level_id,
            "iswin": True,
            "mode": mode
        }
       
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
                                                                            GameErrIds.CITY_PVE_BATTLE_ALREADY_PASS,
                                                                            GameErrIds.CITY_PVE_FORMATION_HERO_REPETED,
                                                                            GameErrIds.CITY_PVE_PRE_LEVEL_NOT_FINISH,
                                                                            GameErrIds.CITY_PVE_REWARD_IS_EMPTY,
                                                                            GameErrIds.CONDITION_NOT_MET,
                                                                                     ])
        self.client.LogDbg("cityPveBattleResult res_pkt is {}".format(res_pkt))
        if res_pkt.get("err") == GameErrIds.CITY_PVE_RESULT_EXCEPTION:
            self.client.hero_task.up_hero_power()
            self.client.hero_task.up_hero_power()
        elif res_pkt.get("err") == GameErrIds.SUCCESS:
            obstacle_id = self.table_pve_lv.get(level_id).obstacleId       
            if obstacle_id:
                self.reqPveCleanBarrier(obstacle_id)
        elif res_pkt.get("err") == GameErrIds.LORD_LORD_LV_MAX:
            obstacle_id = self.table_pve_lv.get(level_id).obstacleId       
            if obstacle_id:
                self.reqPveCleanBarrier(obstacle_id)
        return res_pkt

    def getCityPveOnhookReward(self):
        """
        获得内城挂机奖励
        """
        sproto_name = "getCityPveOnhookReward"
        msg = {}
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
                                                                                    GameErrIds.CITY_PVE_GET_REWARD_CD,
                                                                                    GameErrIds.CITY_PVE_PRE_LEVEL_NOT_FINISH,
                                                                                    GameErrIds.CITY_PVE_REWARD_IS_EMPTY,
                                                                                     ])
        self.client.LogDbg("cityPveBattleResult res_pkt is {}".format(res_pkt))

    def cityPveQueryReward(self):
        """
        查询内城挂机奖励
        """
        sproto_name = "cityPveQueryReward"
        msg = {}
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
                                                                                    GameErrIds.CITY_PVE_GET_REWARD_CD,
                                                                                    GameErrIds.CITY_PVE_PRE_LEVEL_NOT_FINISH,
                                                                                    GameErrIds.CITY_PVE_REWARD_IS_EMPTY,
                                                                                     ])
        self.client.LogDbg("cityPveQueryReward res_pkt is {}".format(res_pkt))

    def getCityPveOnhookAddSpeedReward(self):
        """
        挂机领奖
        """
        sproto_name = "getCityPveOnhookAddSpeedReward"
        msg = {}
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
                                                                                    GameErrIds.CITY_PVE_GET_REWARD_CD,
                                                                                    GameErrIds.CITY_PVE_PRE_LEVEL_NOT_FINISH,
                                                                                    GameErrIds.CITY_PVE_REWARD_IS_EMPTY,
                                                                                     ])
        self.client.LogDbg("getCityPveOnhookAddSpeedReward res_pkt is {}".format(res_pkt))

    def do_city_pve_battle(self, target_level_id=None):
        """
        @param target_level_id: 目标关卡ID
        """
        self.client.LogDbg("target_level_id is {}".format(target_level_id))
        # if target_level_id >= 1001:
        #     lv_153 = self.client.sync_data.get_building_info(153)
        #     if not lv_153:
        #         self.client.city_task.build_build(build_id=153)
            # if not self.move_153:
            #     # 移动建筑
            #     self.client.city_task.batchChangeBuildPos(153)
        if not self.set_save_battle_formation:
            self.cityPveSaveBattleFormation()
            self.set_save_battle_formation = True
        self.set_pve_global_sync()
        if self.client.sync_data.cityPveData:
            self.client.LogDbg("cityPveData is {}".format(self.client.sync_data.cityPveData))
            # target_mode = int(str(target_level_id)[0])
            # self.pass_max_lev = self.client.sync_data.cityPveData.get("passMaxLevels").get(target_mode).get("levelId")
            self.get_pass_max_level()
        else:
            self.client.LogDbg("cityPveData is none **********")
        self.client.LogDbg("pass_max_lev is {}, target_level_id is {}".format(self.pass_max_lev, target_level_id))
        if target_level_id:
            if target_level_id < 1001:
                level_id = target_level_id
                self.client.LogDbg("level_id is {}".format(level_id))
                res_pkt = self.cityPveBattleResult(level_id)
                if res_pkt.get("err") == GameErrIds.SUCCESS:
                    self.get_pass_max_level()
                    # target_mode = int(str(target_level_id)[0])
                    # self.pass_max_lev = self.client.sync_data.cityPveData.get("passMaxLevels").get(target_mode).get("levelId")
                    # self.pass_max_lev = self.client.sync_data.cityPveData.get("passMaxLevels").get(1).get("levelId")
            else:
                if target_level_id > 41001000:
                    level_id = target_level_id
                    res_pkt = self.cityPveBattleResult(level_id)
                    if res_pkt.get("err") == GameErrIds.SUCCESS:
                        self.get_pass_max_level()

                else:
                    if not self.pass_max_lev:
                        self.pass_max_lev = 0
                    while self.pass_max_lev < target_level_id:
                        

                        if self.pass_max_lev == 0:
                            level_id = 1001001

                        else:
                            level_id = self.get_pve_info(self.pass_max_lev)

                        
                        self.client.LogDbg("level_id is {}".format(level_id))
                        res_pkt = self.cityPveBattleResult(level_id)
                        if res_pkt.get("err") == GameErrIds.SUCCESS:
                            self.get_pass_max_level()
                            # target_mode = int(str(target_level_id)[0])
                            # self.pass_max_lev = self.client.sync_data.cityPveData.get("passMaxLevels").get(target_mode).get("levelId")
                            # self.pass_max_lev = self.client.sync_data.cityPveData.get("passMaxLevels").get(1).get("levelId")
                        else:
                            break
        else:
            if self.pass_max_lev == 0:
                level_id = 1001001
            else:
                level_id = self.get_pve_info(self.pass_max_lev)
            self.client.LogDbg("else level_id is {}".format(level_id))
            res_pkt = self.cityPveBattleResult(level_id)
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                self.get_pass_max_level()
                # self.pass_max_lev = self.client.sync_data.cityPveData.get("passMaxLevels").get("levelId")
        self.client.LogDbg("passMaxLevelId is {}".format(self.pass_max_lev))

    def get_pass_max_level(self):
        """
        获取PVE通过的最大关卡
        """
        pass_info = self.client.sync_data.cityPveData.get("passMaxLevels")
        mode_3_level = 0
        mode_2_level = 0
        mode_1_level = 0
        if pass_info.get(3):
            mode_3_level = pass_info.get(3).get("levelId")
        if pass_info.get(2):
            mode_2_level = pass_info.get(2).get("levelId")
        if pass_info.get(1):
            mode_1_level = pass_info.get(1).get("levelId")
        if mode_3_level:
            self.pass_max_lev = mode_3_level
        elif mode_2_level:
            self.pass_max_lev = mode_2_level
        else:
            self.pass_max_lev = mode_1_level
        self.client.LogDbg("pass_max_lev is {}".format(self.pass_max_lev))

    def get_tower_pass_max_level(self):
        """
        获取魔塔通过的最大关卡
        """
        max_tower = self.client.sync_data.pveBossTower.get("curTowerCfgId")
        self.pass_max_tower = max_tower
        self.client.LogDbg("pass_max_tower is {}".format(self.pass_max_tower))
         

    def generate_hero_info(self):
        hero_list = self.client.sync_data.hero_org_list
        hero_ids = {}

        selected_heroes = random.sample(hero_list, k=min(5, len(hero_list)))  # 最多只取 hero_list 长度和 3 的最小值

        for idx, hero in enumerate(selected_heroes, start=1):
            hero_ids[idx] = {"key": idx, "value": hero}

        hero_info = hero_ids
        self.client.LogDbg("hero_info is {}".format(hero_info))
        return hero_info
    
    def reqPveCleanBarrier(self, barrier_id=101):
        """
        请求清理障碍物
        """
        sproto_name = "reqPveCleanBarrier"
        msg = {
            "barrierId": barrier_id,
            "immediately": False,
            "items2use": {},
            "mode": 1,
            "optionalItems2use": {},
            "resExchanges": {}
            }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
                                                                                    GameErrIds.CITY_PVE_GET_REWARD_CD,
                                                                                    GameErrIds.CITY_PVE_PRE_LEVEL_NOT_FINISH,
                                                                                    GameErrIds.CITY_PVE_REWARD_IS_EMPTY,
                                                                                     ])
        self.client.LogDbg("reqPveCleanBarrier res_pkt is {}".format(res_pkt))
        if res_pkt.get("err") == GameErrIds.CONDITION_NOT_MET:
            self.do_city_pve_battle()
            return self.reqPveCleanBarrier(barrier_id)
        
    # ==========================
    def pveBossTowerBattleResult(self, level_id):
        """
        内城PVE战斗结果
        """
        
        self.client.LogDbg("level_id is {}".format(level_id))
        # 升级领主战力
        # self.client.hero_task.up_hero_power()
        hero_info = self.generate_hero_info()        
        sproto_name = "pveBossTowerBattleResult"
        armys = [
                {
                    "key": 230011,
                    "value": 1
                }
                ]
        
        teams = {
            "key": 1,
            "value": {
                "2": {
                    "army": armys,
                    "heroId": 64102,
                    "index": 2
                }               
            }
        }
         
        mode = self.table_pve_lv.get(level_id).modeType    
        msg = {
            
            "formation":{
                "mode": 1,
                "team": [teams]
            },
            
            "towerCfgId": level_id,
            "isWin": True,
            # "mode": mode
        }
       
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
                                                                            GameErrIds.CITY_PVE_BATTLE_ALREADY_PASS,
                                                                            GameErrIds.CITY_PVE_FORMATION_HERO_REPETED,
                                                                            GameErrIds.CITY_PVE_PRE_LEVEL_NOT_FINISH,
                                                                            GameErrIds.CITY_PVE_REWARD_IS_EMPTY,
                                                                            GameErrIds.CONDITION_NOT_MET,
                                                                                     ])
        self.client.LogDbg("cityPveBattleResult res_pkt is {}".format(res_pkt))
        if res_pkt.get("err") == GameErrIds.CITY_PVE_RESULT_EXCEPTION:
            self.client.hero_task.up_hero_power()
            self.client.hero_task.up_hero_power()
        elif res_pkt.get("err") == GameErrIds.SUCCESS:
            obstacle_id = self.table_pve_lv.get(level_id).obstacleId       
            if obstacle_id:
                self.reqPveCleanBarrier(obstacle_id)
        return res_pkt
    

    def do_boss_tower_pve_battle(self, target_level_id=None):
        """
        @param target_level_id: 目标关卡ID
        """
        self.client.LogDbg("target_level_id is {}".format(target_level_id))        
        if not self.set_save_battle_formation:
            self.cityPveSaveBattleFormation()
            self.set_save_battle_formation = True
        self.set_pve_global_sync()
        if self.client.sync_data.pveBossTower:
            self.client.LogDbg("pveBossTower is {}".format(self.client.sync_data.pveBossTower))
            
            self.get_tower_pass_max_level()
        else:
            self.client.LogDbg("pveBossTower is none **********")
        self.client.LogDbg("pass_max_tower is {}, target_level_id is {}".format(self.pass_max_tower, target_level_id))
        if target_level_id:
            if not self.pass_max_tower:
                self.pass_max_tower = 0
            while self.pass_max_tower < target_level_id:
                if self.pass_max_tower == 0:
                            level_id = 21001001
                else:
                    level_id = self.get_pve_info(self.pass_max_tower)
                    self.client.LogDbg("level_id is {}".format(level_id))
                res_pkt = self.pveBossTowerBattleResult(level_id)
                if res_pkt.get("err") == GameErrIds.SUCCESS:
                    self.get_tower_pass_max_level()                        
                else:
                    break
        else:
            if self.pass_max_tower == 0:
                level_id = 21001001
            else:
                level_id = self.get_pve_info(self.pass_max_tower)
            self.client.LogDbg("else level_id is {}".format(level_id))
            res_pkt = self.pveBossTowerBattleResult(level_id)
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                self.get_tower_pass_max_level()
        self.client.LogDbg("pass_max_tower is {}".format(self.pass_max_tower))





