# -*- coding: utf-8 -*-
import random
import json

from localData.errDef import GameErrIds
from modules.common.Types import Tables
from .heros_defs import *


class ChampionshipTask():
    """冠绝对决任务集"""
    _shared_table_lord_talent_lv = None

    def __init__(self, client):
        self.client = client
        self.cur_server_time = 0  # 当前服务器时间
        self.match_time = 0  # 当前测试机器时间

        self.do_curl_cheat = True  # 是否进行curl作弊

        # self.team_id = 0        # 玩家队伍信息
        # self.map_id = 0         # 玩家地图ID
        self.troop_id_min = 1837468647967962377  # 玩家部队的最小值
        self.default_troop_list = []  # 默认的部队ID

        self.max_client = 0  # 客户端登录数
        self.logout_client = 0  # 客户端退出数
        self.login_ing_client = 0  # 游戏中的客户端数

        self.vip_lv = 0  # 玩家VIP等级
        self.active_outfit = False  # 是否激活装备
        self.active_badge = False  # 是否激活宝物
        
        self.hero_formation = []

        # 领主天赋
        self.table_lord_talent_lv = self.get_shared_lord_talent_lv()

    # ======================================================
    @classmethod
    def get_shared_lord_talent_lv(cls):
        if cls._shared_table_lord_talent_lv is None:
            cls._shared_table_lord_talent_lv = Tables.get_shared_table_lord_talent_lv()
        return cls._shared_table_lord_talent_lv

    def get_talent_info(self, talent_id, talent_lv):
        talent_pre_id = 0
        talent_info = self.table_lord_talent_lv.get_by_id_lv(talent_id, talent_lv).conditions
        if talent_info:
            talent_info_list = list(talent_info.keys())
            talent_pre_id = random.choice(talent_info_list)
        self.client.LogDbg(
            "talent_info is {}, type is {}, talent_pre_id is {}".format(talent_info, type(talent_info), talent_pre_id))
        return talent_pre_id

    def get_all_talent_list(self, talent_id):
        talent_pre_list = [talent_id]
        talent_pre_id = self.get_talent_info(talent_id, 1)
        while talent_pre_id:
            if talent_pre_id not in talent_pre_list:
                talent_pre_list.append(talent_pre_id)
            talent_pre_id = self.get_talent_info(talent_pre_id, 1)
        self.client.LogDbg("talent_pre_list is {}".format(talent_pre_list))
        sorted_list = sorted(talent_pre_list)
        return sorted_list
    
    def championshipDuelChangeFormation(self):
        """
        设置冠军对决编队
        @param part_id:
        @return:
        """
        num = 0
        while num < 15:
            for hero_id in BW_HERO_LIST:
                self.client.LogDbg("取出的英雄id {}".format(hero_id))
                use_probability = random.randint(1, 100)
                if use_probability > 50:
                    if hero_id not in self.hero_formation:
                        self.hero_formation.append(hero_id)
                        num += 1
                    if num >= 15:
                        break
            if num >= 15:
                break
        
        self.client.LogDbg("self.hero_formation is {}".format(self.hero_formation))
        sproto_name = "championshipDuelChangeFormation"
        if (len(self.hero_formation) > 1):
            self.client.LogDbg("self.hero_formation 有数据")
            hero_1 = self.hero_formation[0]
            hero_2 = self.hero_formation[1]
            hero_3 = self.hero_formation[2]
            hero_4 = self.hero_formation[3]
            hero_5 = self.hero_formation[4]
            hero_6 = self.hero_formation[5]
            hero_7 = self.hero_formation[6]
            hero_8 = self.hero_formation[7]
            hero_9 = self.hero_formation[8]
            hero_10 = self.hero_formation[9]
            hero_11 = self.hero_formation[10]
            hero_12 = self.hero_formation[11]
            hero_13 = self.hero_formation[12]
            hero_14 = self.hero_formation[13]
            hero_15 = self.hero_formation[14]
            msg = {
            "actId" : 300071,
            "formations": {
                    "1": {
                        "key": 1,
                        "value": {
                            "1": {
                                "key": 1,
                                "value": hero_1
                            },
                            "2": {
                                "key": 2,
                                "value": hero_2
                            },
                            "3": {
                                "key": 3,
                                "value": hero_3
                            },
                            "4": {
                                "key": 4,
                                "value": hero_4
                            },
                            "5": {
                                "key": 5,
                                "value": hero_5
                            }
                        }
                    },
                    "2": {
                        "key": 2,
                        "value": {
                            "1": {
                                "key": 1,
                                "value": hero_6
                            },
                            "2": {
                                "key": 2,
                                "value": hero_7
                            },
                            "3": {
                                "key": 3,
                                "value": hero_8
                            },
                            "4": {
                                "key": 4,
                                "value": hero_9
                            },
                            "5": {
                                "key": 5,
                                "value": hero_10
                            }
                        }
                    },
                    "3": {
                        "key": 3,
                        "value": {
                            "1": {
                                "key": 1,
                                "value": hero_11
                            },
                            "2": {
                                "key": 2,
                                "value": hero_12
                            },
                            "3": {
                                "key": 3,
                                "value": hero_13
                            },
                            "4": {
                                "key": 4,
                                "value": hero_14
                            },
                            "5": {
                                "key": 5,
                                "value": hero_15
                            }
                        }
                    }
                }
            }
        else:
            msg = {
            "actId" : 300071,
            "formations": {
                    "1": {
                        "key": 1,
                        "value": {
                            "1": {
                                "key": 1,
                                "value": 61301
                            },
                            "2": {
                                "key": 2,
                                "value": 62301
                            },
                            "3": {
                                "key": 3,
                                "value": 63301
                            },
                            "4": {
                                "key": 4,
                                "value": 62302
                            },
                            "5": {
                                "key": 5,
                                "value": 61302
                            }
                        }
                    },
                    "2": {
                        "key": 2,
                        "value": {
                            "1": {
                                "key": 1,
                                "value": 62303
                            },
                            "2": {
                                "key": 2,
                                "value": 62401
                            },
                            "3": {
                                "key": 3,
                                "value": 62402
                            },
                            "4": {
                                "key": 4,
                                "value": 61401
                            },
                            "5": {
                                "key": 5,
                                "value": 62403
                            }
                        }
                    },
                    "3": {
                        "key": 3,
                        "value": {
                            "1": {
                                "key": 1,
                                "value": 63401
                            },
                            "2": {
                                "key": 2,
                                "value": 63402
                            },
                            "3": {
                                "key": 3,
                                "value": 63403
                            },
                            "4": {
                                "key": 4,
                                "value": 61402
                            },
                            "5": {
                                "key": 5,
                                "value": 61403
                            }
                        }
                    }
                }
            }
        
        self.client.LogDbg("添加编队英雄后 msg is {}".format(msg))
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
        ])
        self.client.LogDbg("reqUpgradeLordOutfit res_pkt is {}".format(res_pkt))
    
    def rename_user(self, new_name=None, min_len=3, max_len=15):
        """
        自己改写的修改名字，改为玩家的登录账号
        @return:
        """
        self.client.LogDbg("rename_user")
        if not new_name:
            new_name = self.client.rename_id
            # new_name = self.client.common_fun.RandomChar(min_len, max_len)
        elif len(new_name) < 3:
            new_name = self.client.common_fun.RandomChar(min_len, max_len)
        self.client.LogDbg("new_name is {}".format(new_name))
        sproto_name = "rename"
        msg = {
                "items2use" : {},
                "name" : str(new_name)
                }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
        ])
        self.client.LogDbg("rename res_pkt is {}".format(res_pkt))

    def reqUpgradeLordOutfit(self, part_id):
        """
        升级领主装备
        @param part_id:
        @return:
        """
        sproto_name = "reqUpgradeLordOutfit"
        msg = {
            "part": part_id
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[
        ])
        self.client.LogDbg("reqUpgradeLordOutfit res_pkt is {}".format(res_pkt))

    def get_target_id_by_uid(self, target_uid):
        """
        根据uid返回玩家的实际ID
        @param target_uid:
        @return:
        """
        base_id = 18014405063147520
        target_id = base_id + (target_uid - 100001) * 65536
        return target_id

    def up_lord_talent_random(self, talent_id):
        self.reqResetTalentPage()
        talent_pre_list = self.get_all_talent_list(talent_id)
        if talent_pre_list:
            for talent_pre_id in talent_pre_list:
                self.reqUpgradeLordTalent(talent_pre_id)

    # region 内部方法
    def _RandomNewName(self):
        return "lord" + str(random.randint(10000000, 99999999))

    # region _RandomSpechars
    def _RandomSpechars(self):
        Seed = "1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ !@#$%^&*()_+=-?/|\',.~`"
        sa = []
        lenth = random.randint(2, 22)  # 使用 random.randint() 生成随机整数
        for _ in range(lenth):
            sa.append(random.choice(Seed))
        Spechars = ''.join(sa)
        return Spechars

    __Dummy = None
