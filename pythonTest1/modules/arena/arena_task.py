# -*- coding: utf-8 -*-
"""
@file   arena_task.py
@brief:

"""
import random
import json
import time

from localData.errDef import GameErrIds
from modules.army.army_def import *


class ArenaTask():
    """竞技场"""

    def __init__(self, client):
        self.client = client

        self.buy_ticket = False

    def reqArenaChanllenge(self, arena_type=1):
        arena_act_id = 100003
        castle_lv = self.client.sync_data.get_building_info(100)
        self.client.LogDbg("castle_lv is {}".format(castle_lv))
        #
        if castle_lv < 5:
            self.client.LogDbg("castle_lv is {}".format(castle_lv))
            # self.client.account_task.build_all_build()
            self.client.account_task.build_all_build()

        if not self.buy_ticket:
            self.reqPayForTicket()
            self.reqPayForTicket()
            self.reqPayForTicket()
            self.reqPayForTicket()
            self.reqPayForTicket()
            self.buy_ticket = True
        target_uid = self.reqArenaOpponents()
        if target_uid != -1:
            self.reqArenaTeamDetail(target_uid)
            # target_uid = 1001  # 替换为实际的对手uid
            sproto_name = "reqArenaChanllenge"

            num_heroes = len(self.client.sync_data.hero_list)
            max_heroes_to_select = min(num_heroes, 15)  # 最多选择15个，但不超过可用的数量

            # 随机抽取最多 max_heroes_to_select 个不重复的英雄
            hero_id_list = random.sample(self.client.sync_data.hero_list, k=max_heroes_to_select)

            # 生成攻击阵型
            if arena_type == 1:
                attack_formation = self.set_formation(arena_type)
            else:
                team_num = 3
                attack_formation = self.set_formation(team_num)
            # num_rows = (len(hero_id_list) + 4) // 5  # 每行最多5个英雄，计算需要的行数

            # for i in range(num_rows):  # 循环行数
            #     formation_row = {
            #         "key": i + 1,
            #         "value": [
            #             {"key": j + 1, "value": hero_id_list[i * 5 + j]}
            #             for j in range(min(5, len(hero_id_list) - i * 5))  # 确保不超出范围
            #         ]
            #     }
            #     attack_formation.append(formation_row)

            # if arena_type == 1:
            #     attack_formation.pop()
            #     attack_formation.pop()
            msg = {
                "arenaActId": arena_act_id,
                "attackFormation": attack_formation,
                "targetUid": target_uid,
                "useItem": False
            }
            res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, sync_pro={},
                                                           ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                       GameErrIds.STATUS_CHANGE1,
                                                                       GameErrIds.STATUS_CHANGE2,
                                                                       GameErrIds.NUM_NOT_ENOUGH])

            self.client.LogDbg("reqArenaChanllenge res_pkt is {}".format(res_pkt))
            return res_pkt
        else:
            return {"err": 1}

    def reqArenaTeamDetail(self, target_uid, arena_act_id=100003):
        """
        获取某个对手详情
        @param arena_act_id:
        @param target_uid:
        @return:
        """
        sproto_name = "reqArenaTeamDetail"
        msg = {
              "arenaActId": arena_act_id,
              "targetUid": target_uid
            }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                                     GameErrIds.STATUS_CHANGE1,
                                                                                     GameErrIds.STATUS_CHANGE2,
                                                                                     GameErrIds.NUM_NOT_ENOUGH,
                                                                                     ])
        self.client.LogDbg("reqArenaTeamDetail res_pkt is {}".format(res_pkt))


    def reqChangeBattleFormation(self, arena_type=2, arena_act_id=100003):
        """
        调整竞技场防御阵容
        @param arena_act_id: 竞技场活动ID (默认100003)
        """
        sproto_name = "reqChangeBattleFormation"
        
        if arena_type == 1:
            team_num = 1
            defender_formation = self.set_formation(team_num)
        else:
            team_num = 3
            defender_formation = self.set_formation(team_num)
        msg = {
            "arenaActId": arena_act_id,
            "defenderFormation": defender_formation
        }
        
        # 发送请求并处理错误码
        res_pkt, sproto_info = self.client.SendAndRecv(
            sproto_name, 
            msg,
            ignoreErrs=[
                GameErrIds.STATUS_CHANGE,
                GameErrIds.STATUS_CHANGE1,
                GameErrIds.STATUS_CHANGE2
            ]
        )
        self.client.LogDbg(f"reqChangeBattleFormation响应: {res_pkt}")
        return res_pkt
    
    def set_formation(self, team_num):
        # 获取士兵配置
        army_info = self.client.army_task.set_troop_army_random_info(max_army=True)
        
        # 获取英雄列表
        hero_list = self.client.sync_data.hero_list
        
        if len(hero_list) < 15:            
            team_formation = []
            # 构造位置配置（移除index字段，因为key已经是index）
            team_dict = {
                    "key": 1,  # 关键修复：添加key字段表示队伍编号
                    "value": {}           # 用字典代替数组，key是position index
                }
            team_dict["value"][1] = {  # 关键修复：用index作为字典的key
                "heroId": 64102,
                "army": army_info,
                "index": 1,
            }
        
            team_formation.append(team_dict)
        else:
            selected_heroes = random.sample(hero_list, 15)
            
            team_formation = []
            for team_idx in range(team_num):  # 队伍编号从0开始或从1开始需要根据协议确认
                team_dict = {
                    "key": team_idx + 1,  # 关键修复：添加key字段表示队伍编号
                    "value": {}           # 用字典代替数组，key是position index
                }
                
                used_indexes = set()
                for _ in range(5):
                    # 生成位置索引（需与协议定义的位置范围一致）
                    while True:
                        index = random.randint(1, 9)  # 假设位置范围是1-9
                        if index not in used_indexes:
                            used_indexes.add(index)
                            break
                    
                    # 获取heroId（注意索引计算）
                    hero_idx = team_idx * 5 + _
                    hero_id = selected_heroes[hero_idx]  # 假设hero对象有id字段
                    
                    # 构造位置配置（移除index字段，因为key已经是index）
                    team_dict["value"][index] = {  # 关键修复：用index作为字典的key
                        "heroId": hero_id,
                        "army": army_info,
                        "index": index,
                    }
                
                team_formation.append(team_dict)
        return team_formation
        

    def reqArenaOpponents(self, arena_act_id=100003):
        """
        获取对手
        @return:
        """
        sproto_name = "reqArenaOpponents"
        msg = {
            "arenaActId": arena_act_id,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                                     GameErrIds.STATUS_CHANGE1,
                                                                                     GameErrIds.STATUS_CHANGE2,
                                                                                     GameErrIds.NUM_NOT_ENOUGH,
                                                                                     ])
        self.client.LogDbg("reqArenaOpponents res_pkt is {}".format(res_pkt))
        opponent_list = res_pkt.get("result").get("opponentList")
        if not opponent_list:
            self.client.LogDbg("opponent_list is none")
            attack_uid = -1
        else:
            self.client.LogDbg("opponent_list is {}".format(opponent_list))
            attack_uid = random.choice(list(opponent_list.keys()))
            self.client.LogDbg("attack_uid is {}".format(attack_uid))
        return attack_uid

    def reqPayForTicket(self):
        sproto_name = "reqPayForTicket"
        msg = {
            "arenaActId": 100003,
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[GameErrIds.STATUS_CHANGE,
                                                                                     GameErrIds.STATUS_CHANGE1,
                                                                                     GameErrIds.STATUS_CHANGE2,
                                                                                     GameErrIds.NUM_NOT_ENOUGH,
                                                                                     ])
        self.client.LogDbg("reqPayForTicket	 res_pkt is {}".format(res_pkt))

    def arena_challenge(self, arena_type=2):
        """
        竞技场循环挑战
        @param arena_type:
        """
        res_pkt = self.reqArenaChanllenge(arena_type)
        if res_pkt.get("err") == GameErrIds.SUCCESS:
            while res_pkt.get("err") == GameErrIds.SUCCESS:
                res_pkt = self.reqArenaChanllenge(arena_type)
            self.client.LogAuto("arena_challenge Success")
        elif res_pkt.get("err") == GameErrIds.ARENA_NO_TICKET_COUNT:
            self.client.LogAuto("arena_challenge Success")
        else:
            self.client.LogAuto("arena_challenge Fail **************")

