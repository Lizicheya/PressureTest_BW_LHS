# -*- coding: utf-8 -*-
"""
@file   cheat_taskset.py
@Author: Hong AnHui
"""
import random
# -*- coding: utf-8 -*-
import urllib.request
import json
from .cheat_defs import *


class CheatTask():
    """作弊基础模块"""

    def __init__(self, client):
        self.client = client
        self.is_add_base_res = True
        self.is_add_dress_item = True
        self.is_add_army_item = True

    def OnAddItem(self):
        self.client.LogDbg('=====OnAddItem=====')
        """增加物品"""
        # self.add_item(414211)
        self.addAssets()

    def generate_json(self, obj):
        if isinstance(obj, dict):
            items = ', '.join('"{}":{}'.format(key, self.generate_json(value)) for key, value in obj.items())
            return '{{{}}}'.format(items)
        elif isinstance(obj, list):
            items = ', '.join(self.generate_json(item) for item in obj)
            return '[{}]'.format(items)
        elif isinstance(obj, (int, float)):
            return str(obj)
        else:
            return '"{}"'.format(obj)

    def generate_req_data(self, cmd_str, data_dict):
        """
        根据data_dict生成curl的字符串   6bb8c5202918721b84bf0d183b653c0e
        :param cmd_str:
        :param data_dict:
        :return:
        """
        data_str = self.generate_json(data_dict)
        # req_data = '{{"cmd":"{}","sign":"debug","time":0,"data":{}}}'.format(cmd_str, data_str)
        req_data = '{{"cmd":"{}","sign":"6bb8c5202918721b84bf0d183b653c0e","time":0,"data":{}}}'.format(cmd_str,
                                                                                                        data_str)
        return req_data

    # req_data = generate_req_data(cmd_str, data_dict)
    # print req_data

    def curl_cheat(self, cmd_str="addItems", data_dict_in=None):
        """
        直接根据cmd_str 和data_dic发送作弊命令
        curl -d '{"cmd":"addItems","sign":"124bd1296bec0d9d93c7b52a71ad8d5b","time":0,"data":{"uid":100008,"itemsData":[{"itemCfgId":414211 ,"num":1}]}}' http://192.168.10.93:9001/
        :param cmd_str:
        :param data_dict_in:
        :return:
        """
        # self.client.Stop_user()
        req_data = self.generate_req_data(cmd_str, data_dict=data_dict_in)
        # print req_data
        web_host_config = self.client.aow_config.get("WebHost")
        web_host = web_host_config[0]
        web_port = web_host_config[1]
        aow_url = "http://{}:{}/".format(web_host, web_port)
        self.client.LogDbg("aow_url is {}， cheat_data is {}".format(aow_url, data_dict_in))
        self.client.LogDbg("req_data is {}".format(req_data))
        res_value = self.curl_req_data(req_data, req_url=aow_url)
        self.client.LogDbg("cheat_res is {}".format(res_value))
        # print res_value
        self.client.heart_task.heartBeat()
        return res_value

    def curl_req_data(self, req_data_srt, req_url):
        """
        根据相关的url，发起http请求并返回结果
        :param req_url: 请求的地址
        :param req_data_srt: 请求的字符串
        :return: 返回结果
        """
        # req_data_byte = json.dumps(req_data_srt).encode('utf-8')
        req_data_byte = req_data_srt.encode('utf-8')
        req = urllib.request.Request(req_url, data=req_data_byte, headers={'Content-Type': 'application/json'})
        # self.client.LogDbg("*** req is {}, type is {}".format(req, type(req)))
        response = urllib.request.urlopen(req)
        value_str = response.read()
        # print ("value_str is {}".format(value_str))
        value_json = json.loads(value_str)
        # print (value_json)
        return value_json

    def addItems(self, item_id, item_account=1):
        """
        添加物品
        :param item_id:
        :param item_account:
        """
        cmd_str = "addItems"
        if item_id:
            data_dict = {
                "uid": self.client.uid,
                "itemsData": [{
                    "itemCfgId": item_id,
                    "num": item_account
                }]
            }
            self.curl_cheat(cmd_str, data_dict)

    def addAssets(self, cfg_id=1011, cfg_num=1):
        """
        添加资源
        :param cfg_id:
        :param cfg_num:
        """
        cmd_str = "addAssets"
        data_dict = {
            # "uid": self.client.user_info.get("uid"),
            "uid": self.client.uid,
            "assetsDatas": [{
                "cfgId": cfg_id,
                "num": cfg_num
            }]
        }

        self.curl_cheat(cmd_str, data_dict)
        
    def addArmy(self, cfg_id=230011, cfg_num=100):
        """
        添加士兵
        :param cfg_id:
        :param cfg_num:
        """
        cmd_str = "addArmy"
        data_dict = {
            # "uid": self.client.user_info.get("uid"),
            "uid": self.client.uid,
            "army": [{
                "id": cfg_id,
                "num": cfg_num
            }]
        }

        self.curl_cheat(cmd_str, data_dict)
        
    def finishChapter(self, task_id=1):
        """
        通关到章节任务
        :param cfg_id:
        :param cfg_num:
        """
        cmd_str = "finishChapter"
        data_dict = {
            # "uid": self.client.user_info.get("uid"),
            "uid": self.client.uid,
            "id": task_id
        }
        
        self.curl_cheat(cmd_str, data_dict)
        

    def addManyAssets(self, assesets):
        """
        批量添加资源
        :param cfg_id:
        :param cfg_num:
        """
        cmd_str = "addAssets"
        data_dict = {
            # "uid": self.client.user_info.get("uid"),
            "uid": self.client.uid,
            "assetsDatas": assesets
        }

        self.curl_cheat(cmd_str, data_dict)

    def get_player_info(self):
        """
        获取玩家的信息
        :return:
        """
        cmd_str = "reqSyncLoginData"
        data_dict = {
            "uid": self.client.uid,
        }
        cheat_res = self.curl_cheat(cmd_str, data_dict)
        player_info = cheat_res.get("data")
        return player_info

    def add_base_res(self):
        # 如果账号已有资源，则不再继续添加
        if self.is_add_base_res:
            self.client.LogDbg("Run in add_base_res")
            gold_num = self.client.sync_data.get_target_item_num(item_id=1000)

            if gold_num > 999999:
                self.is_add_base_res = False
                self.client.LogDbg("Do cheat add base_res")
            else:
                self.client.LogDbg("gold_num is {}".format(gold_num))
                cheat_task = self.client.cheat_task
                cmd_str = "addAssets"
                msg = {
                    "uid": self.client.uid,
                    "assetsDatas": [
                        {
                            "cfgId": 1062,
                            "num": 888888888
                        },
                        {
                            "cfgId": 202201,
                            "num": 9999
                        },
                        {
                            "cfgId": 1000,
                            "num": 999999999
                        },
                        {
                            "cfgId": 1006,
                            "num": 99999999999  #
                        },
                        {
                            "cfgId": 204001,
                            "num": 99999
                        },
                        {
                            "cfgId": 204101,
                            "num": 9999
                        },
                        {
                            "cfgId": 204201,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060101,
                            "num": 9999
                        },
                        {
                            "cfgId": 17001,
                            "num": 99999999
                        },
                        {
                            "cfgId": 17002,
                            "num": 99999999
                        },
                        {
                            "cfgId": 130004,
                            "num": 99999
                        },
                        # {
                        #     "cfgId": 230011,  # 士兵
                        #     "num": 999999999
                        # },
                        {
                            "cfgId": 230004,
                            "num": 99999
                        },
                        # {
                        #     "cfgId": 120001,
                        #     "num": 999999
                        # },
                        {
                            "cfgId": 130001,
                            "num": 9999
                        },
                        {
                            "cfgId": 130002,
                            "num": 9999
                        },
                        {
                            "cfgId": 130003,
                            "num": 9999
                        },
                        {
                            "cfgId": 130004,
                            "num": 9999
                        },
                        {
                            "cfgId": 130005,
                            "num": 9999
                        },
                        {
                            "cfgId": 130006,
                            "num": 9999
                        },
                        {
                            "cfgId": 130007,
                            "num": 9999
                        },
                        {
                            "cfgId": 130008,
                            "num": 9999
                        },
                        {
                            "cfgId": 900001,
                            "num": 100
                        },
                        {
                            "cfgId": 900002,
                            "num": 100
                        },
                        {
                            "cfgId": 900031,  # 命定之心
                            "num": 100
                        },
                        {
                            "cfgId": 1010,
                            "num": 8888
                        },
                        # {
                        #     "cfgId": 120002,
                        #     "num": 100
                        # },
                        {
                            "cfgId": 200805,
                            "num": 10
                        },

                        {
                            "cfgId": 590011,
                            "num": 10
                        },
                        {
                            "cfgId": 590012,
                            "num": 10
                        },
                        {
                            "cfgId": 590013,
                            "num": 10
                        },
                        {
                            "cfgId": 590014,
                            "num": 10
                        },
                        {
                            "cfgId": 10060101,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060102,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060103,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060104,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060201,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060202,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060203,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060204,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060205,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060206,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060207,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060208,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060209,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060210,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060211,
                            "num": 9999
                        },
                        {
                            "cfgId": 10060212,
                            "num": 9999
                        },
                        {
                            "cfgId": 310401,  # 磐石晶核
                            "num": 99999
                        },
                        {
                            "cfgId": 591501,  # 积木中心图纸
                            "num": 10
                        },
                        {
                            "cfgId": 591502,  # 积木中心图纸
                            "num": 10
                        },

                    ]  #
                }
                cheat_task.curl_cheat(cmd_str, msg)
                # self.client.LogDbg("cheat_res is {}".format(cheat_res))

                self.is_add_base_res = False
        else:
            self.client.LogDbg("Do not add anything")

    def add_only_base_res(self):
        # 如果账号已有资源，则不再继续添加
        if self.is_add_base_res:
            self.client.LogDbg("Run in add_base_res")
            gold_num = self.client.sync_data.get_target_item_num(item_id=1000)

            if gold_num > 99999999:
                self.is_add_base_res = False
                self.client.LogDbg("Do cheat add base_res")
            else:
                cheat_task = self.client.cheat_task
                cmd_str = "addAssets"
                msg = {
                    "uid": self.client.uid,
                    "assetsDatas": [
                        {
                            "cfgId": 1000,
                            "num": 9999999999
                        },

                        {
                            "cfgId": 130004,
                            "num": 99999
                        },
                        {
                            "cfgId": 230004,
                            "num": 99999
                        },
                        {
                            "cfgId": 900001,
                            "num": 100
                        },
                        {
                            "cfgId": 900002,
                            "num": 100
                        },
                        {
                            "cfgId": 1010,
                            "num": 8888
                        },
                    ]
                }
                cheat_task.curl_cheat(cmd_str, msg)
                # self.client.LogDbg("cheat_res is {}".format(cheat_res))
                self.is_add_base_res = False
        else:
            self.client.LogDbg("Do not add anything")

    def add_city_dress(self):
        # 添加内城装饰
        if self.is_add_dress_item:
            self.client.LogDbg("Run in add_city_dress")
            item_num = self.client.sync_data.get_target_item_num(item_id=890001)
            if item_num > 20:
                self.is_add_base_res = False
                self.client.LogDbg("Do cheat add add_city_dress")
            else:
                cheat_task = self.client.cheat_task
                cmd_str = "addAssets"
                msg = {
                    "uid": self.client.uid,
                    "assetsDatas": [
                        {
                            "cfgId": 890001,
                            "num": 22
                        },
                        {
                            "cfgId": 890002,
                            "num": 22
                        },
                        {
                            "cfgId": 890003,
                            "num": 22
                        },
                        {
                            "cfgId": 890047,
                            "num": 22
                        },
                        {
                            "cfgId": 890004,
                            "num": 22
                        },
                        {
                            "cfgId": 890005,
                            "num": 22
                        },
                        {
                            "cfgId": 890006,
                            "num": 22
                        },
                        {
                            "cfgId": 890007,
                            "num": 22
                        },
                        {
                            "cfgId": 890008,
                            "num": 22
                        },
                        {
                            "cfgId": 890009,
                            "num": 22
                        },
                        {
                            "cfgId": 890010,
                            "num": 22
                        },
                    ]
                }
                cheat_task.curl_cheat(cmd_str, msg)
                # self.client.LogDbg("cheat_res is {}".format(cheat_res))
                self.client.RecvSyncInfo(sync_pro="syncPlayerInfo", sync_key="item", is_recv_all=True)
                self.is_add_base_res = False
        else:
            self.client.LogDbg("Do not add anything")

    def add_time_item(self):
        self.client.LogDbg("Run in add_time_item")
        item_num = self.client.sync_data.get_target_item_num(item_id=130008)
        if item_num > 200:
            self.is_add_base_res = False
            self.client.LogDbg("Do cheat add add_time_item")
        else:
            self.client.LogDbg("130008 item_num is {}".format(item_num))
            cheat_task = self.client.cheat_task
            cmd_str = "addAssets"
            msg = {
                "uid": self.client.uid,
                "assetsDatas": [
                    {
                        "cfgId": 130008,
                        "num": 99999
                    },
                    {
                        "cfgId": 130007,
                        "num": 99999
                    },
                    {
                        "cfgId": 130006,
                        "num": 99999
                    },
                    {
                        "cfgId": 130005,
                        "num": 99999
                    },
                    {
                        "cfgId": 130004,
                        "num": 99999
                    },
                    {
                        "cfgId": 130003,
                        "num": 99999
                    },
                    {
                        "cfgId": 130002,
                        "num": 99999
                    },
                    {
                        "cfgId": 130001,
                        "num": 99999
                    },
                    {
                        "cfgId": 200805,
                        "num": 900
                    },
                    {
                        "cfgId": 240005,
                        "num": 900
                    },

                ]
            }
            cheat_task.curl_cheat(cmd_str, msg)
            # self.client.LogDbg("cheat_res is {}".format(cheat_res))
            self.client.RecvSyncInfo(sync_pro="syncPlayerInfo", sync_key="item", is_recv_all=True)
            self.is_add_base_res = False

    def add_hero_item(self):
        self.client.LogDbg("Run in add_hero_item")
        item_num = self.client.sync_data.get_target_item_num(item_id=320003)
        if item_num > 999999:
            self.is_add_base_res = False
            self.client.LogDbg("Do cheat add add_hero_item")
        else:
            self.client.LogDbg("310300 item_num is {}".format(item_num))
            cheat_task = self.client.cheat_task
            cmd_str = "addAssets"
            msg = {
                "uid": self.client.uid,
                "assetsDatas": [
                    {
                        "cfgId": 310401,
                        "num": 100000
                    },
                    {
                        "cfgId": 414111,
                        "num": 10
                    },
                    {
                        "cfgId": 414121,
                        "num": 10
                    },
                    {
                        "cfgId": 414131,
                        "num": 10
                    },
                    {
                        "cfgId": 414141,
                        "num": 10
                    },
                    {
                        "cfgId": 414211,
                        "num": 10
                    },
                    {
                        "cfgId": 414221,
                        "num": 10
                    },
                    {
                        "cfgId": 414231,
                        "num": 10
                    },
                    {
                        "cfgId": 414241,
                        "num": 10
                    },
                    {
                        "cfgId": 414311,
                        "num": 10
                    },
                    {
                        "cfgId": 414321,
                        "num": 10
                    },
                    {
                        "cfgId": 414331,
                        "num": 10
                    },
                    {
                        "cfgId": 414341,
                        "num": 10
                    },
                    {
                        "cfgId": 414341,
                        "num": 10
                    },
                    # {
                    #     "cfgId": 300001,
                    #     "num": 9999
                    # },
                    {
                        "cfgId": 900001,
                        "num": 9999
                    },
                    {
                        "cfgId": 900002,
                        "num": 9999
                    },
                    {
                        "cfgId": 330001,  # 英雄自选宝箱
                        "num": 5
                    },

                ]
            }
            cheat_task.curl_cheat(cmd_str, msg)
            # self.client.LogDbg("cheat_res is {}".format(cheat_res))
            self.client.RecvSyncInfo(sync_pro="syncPlayerInfo", sync_key="item", is_recv_all=True)
            self.is_add_base_res = False

    def add_hero_equip(self):
        self.client.LogDbg("Run in add_hero_equip")
        # item_num = self.client.sync_data.get_target_item_num(item_id=413111)
        # if item_num > 999999:
        #     self.is_add_base_res = False
        #     self.client.LogDbg("Do cheat add add_hero_item")
        # else:
        # equip_list = [413111, 413121]  # ,   413311, 413321, 413331, 413341, 414311, 414321, 414331, 414341
        # equip_list = [413111, 413121, 413131, 413141, 414111, 414121, 414131, 414141, 413211, 413221, 413231, 413241, 413311, 413321, 413331, 413341, 414211, 414221, 414231, 414241, 414311, 414321, 414331, 414341, 413211, 413221, 413231, 413241, 413311, 413321, 413331, 413341]
        equip_list_3 = [413111, 413121, 413131, 413141, 413211, 413221, 413231, 413241, 413311, 413321, 413331, 413341,
                        413411, 413421, 413431, 413441, 413511, 413521, 413531, 413541, 413611, 413621, 413631, 413641]
        equip_list_3 = []
        equip_list_4 = []
        equip_list_4 = [414111, 414121, 414131, 414141, 414211, 414221, 414231, 414241, 414311, 414321, 414331, 414341,
                        414411, 414421, 414431, 414441, 414511, 414521, 414531, 414541, 414611, 414621, 414631, 414641]
        cheat_task = self.client.cheat_task
        for equip_id in equip_list_3:
            cmd_str = "addEquip"
            msg = {
                "equipId": equip_id,
                # "lv": 0,
                "uid": self.client.uid,
                # "rankLv": 0
            }
            cheat_task.curl_cheat(cmd_str, msg)
            # self.client.LogDbg("cheat_res is {}".format(cheat_res))
            self.client.RecvSyncInfo(sync_pro="syncPlayerInfo", sync_key="item", is_recv_all=True)
        for equip_id in equip_list_4:
            cmd_str = "addEquip"
            msg = {
                "equipId": equip_id,
                # "lv": 0,
                "uid": self.client.uid,
                # "rankLv": 0
            }
            cheat_task.curl_cheat(cmd_str, msg)
            # self.client.LogDbg("cheat_res is {}".format(cheat_res))
            self.client.RecvSyncInfo(sync_pro="syncPlayerInfo", sync_key="item", is_recv_all=True)
            # self.is_add_base_res = False

    def add_hero_equip_item(self):
        item_num = self.client.sync_data.get_target_item_num(item_id=350001)
        if item_num > 1000000:
            self.is_add_army_item = False
            self.client.LogDbg("Do cheat add add_city_dress")
        else:
            cheat_task = self.client.cheat_task
            cmd_str = "addAssets"
            msg = {
                "uid": self.client.uid,
                "assetsDatas": [
                    {
                        "cfgId": 300005,
                        "num": 9999
                    },
                    {
                        "cfgId": 300000,
                        "num": 9999
                    },
                ]
            }
            cheat_task.curl_cheat(cmd_str, msg)
            # self.client.LogDbg("cheat_res is {}".format(cheat_res))
            self.client.RecvSyncInfo(sync_pro="syncPlayerInfo", sync_key="item", is_recv_all=True)
            self.is_add_base_res = False

    def add_badge_item(self):
        item_num = self.client.sync_data.get_target_item_num(item_id=350001)
        if item_num > 1000000:
            self.is_add_army_item = False
            self.client.LogDbg("Do cheat add add_city_dress")
        else:
            cheat_task = self.client.cheat_task
            cmd_str = "addAssets"
            msg = {
                "uid": self.client.uid,
                "assetsDatas": [
                    {
                        "cfgId": 350001,
                        "num": 4999999
                    },
                    {
                        "cfgId": 350002,
                        "num": 111111
                    },
                    {
                        "cfgId": 350003,
                        "num": 10000
                    },
                    {
                        "cfgId": 350004,
                        "num": 13000
                    },
                    {
                        "cfgId": 350005,
                        "num": 50000
                    },
                    {
                        "cfgId": 350006,
                        "num": 33333
                    },
                ]
            }
            cheat_task.curl_cheat(cmd_str, msg)
            # self.client.LogDbg("cheat_res is {}".format(cheat_res))
            self.client.RecvSyncInfo(sync_pro="syncPlayerInfo", sync_key="item", is_recv_all=True)
            self.is_add_base_res = False

    def add_army_item(self):
        # 添加内城装饰
        if self.is_add_army_item:
            self.client.LogDbg("Run in add_army_item")
            item_num = self.client.sync_data.get_target_item_num(item_id=230020)
            if item_num > 1000000:
                self.is_add_army_item = False
                self.client.LogDbg("Do cheat add add_city_dress")
            else:
                cheat_task = self.client.cheat_task
                cmd_str = "addAssets"
                msg = {
                    "uid": self.client.uid,
                    "assetsDatas": [
                        {
                            "cfgId": 230020,
                            "num": 3333333
                        },
                        {
                            "cfgId": 230021,
                            "num": 3333333
                        },
                        # {
                        #     "cfgId": 230040,
                        #     "num": 3333333
                        # },
                    ]
                }
                cheat_task.curl_cheat(cmd_str, msg)
                # self.client.LogDbg("cheat_res is {}".format(cheat_res))
                self.client.RecvSyncInfo(sync_pro="syncPlayerInfo", sync_key="item", is_recv_all=True)
                self.is_add_base_res = False
        else:
            self.client.LogDbg("Do not add anything")

    def upAllTech(self):
        """
        科技升级
        :param cfg_id:
        :param cfg_num:
        """
        cmd_str = "upAllTech"
        data_dict = {
            "uid": self.client.uid,
        }

        self.curl_cheat(cmd_str, data_dict)

    def lvUpAllAllianceTechnologyMax(self):
        """
        科技升级
        :param cfg_id:
        :param cfg_num:
        """
        cmd_str = "lvUpAllAllianceTechnologyMax"
        data_dict = {
            "uid": self.client.uid,
        }

        self.curl_cheat(cmd_str, data_dict)

    def get_hero(self):
        """
        作弊获得英雄
        @return:
        """
        # if not self.client.sync_data.hero_list or len(self.client.sync_data.hero_list) < 5:
        for hero_id in HERO_LIST:
            star_lv = 17
            hero_lv = random.randint(260, 300)
            cmd_str = "addOneHero"
            data_dict = {
                "heroCfgId": hero_id,
                "starLv": star_lv,
                "uid": self.client.uid,
                "slotIds": [{
                    "lv": 20,
                    "slotId": 1
                }, {
                    "lv": 20,
                    "slotId": 2
                }, {
                    "lv": 20,
                    "slotId": 3
                }],
                "lv": hero_lv
            }

            self.curl_cheat(cmd_str, data_dict)
            
    def cheatnewgethero(self):
        """
        BW作弊获得英雄
        @return:
        """
        # if not self.client.sync_data.hero_list or len(self.client.sync_data.hero_list) < 5:
        for hero_id in BW_HERO_LIST:
            star_lv = random.randint(5, 25)
            hero_lv = random.randint(40, 100)
            cmd_str = "addOneHero"
            data_dict = {
                "heroCfgId": hero_id,
                "starLv": star_lv,
                "lv": hero_lv,
                "uid": self.client.uid
            }

            self.curl_cheat(cmd_str, data_dict)

    def addAllHero(self):
        """
        获取所有英雄
        """
        cmd_str = "addAllHero"
        data_dict = {
            "uid": self.client.uid,
        }

        self.curl_cheat(cmd_str, data_dict)

    def cheat_get_one_hero(self, hero_id):
        """
        作弊获得英雄
        @return:
        """
        cmd_str = "addOneHero"
        data_dict = {
            "heroCfgId": hero_id,
            "starLv": 50,
            "uid": self.client.uid,
            "slotIds": [{
                "lv": 20,
                "slotId": 1
            }, {
                "lv": 20,
                "slotId": 2
            }, {
                "lv": 20,
                "slotId": 3
            }],
            "lv": 80
        }
        self.curl_cheat(cmd_str, data_dict)

    def getWaitTroop(self, target_id=5481418051240001536):
        cmd_str = "getWaitTroop"
        data_dict = {
            "targetId": target_id,
            "uid": self.client.uid
        }
        result = self.curl_cheat(cmd_str, data_dict)
        return result

    def gmSimulateDeliver(self, goods_id=800010):
        order_id = self.client.lord_task.payCreateGameOrder(goods_id=goods_id)
        cmd_str = "gmSimulateDeliver"
        data_dict = {
            "gameOrderId": order_id,
            "uid": self.client.uid,
            "goodsId": goods_id,
        }
        self.curl_cheat(cmd_str, data_dict)

    def forceChangeBuildLv(self, build_id=100, build_lv=20):
        """
        作弊升级建筑等级
        """
        cmd_str = "forceChangeBuildLv"
        data_dict = {
            "lv": build_lv,
            "buildCfgId": build_id,
            "uid": self.client.uid
        }
        self.curl_cheat(cmd_str, data_dict)
        
    def unlockCityAreaAll(self):
        """
        作弊解锁所有地块
        """
        cmd_str = "unlockCityAreaAll"
        data_dict = {

            "uid": self.client.uid
        }
        self.curl_cheat(cmd_str, data_dict)

    def changeServerTime(self, offsets=3600):
        """
        修改服务器时间
        @param offsets: 秒为单位
        """
        cmd_str = "changeServerTime"
        data_dict = {
            "uid": self.client.uid,
            "offsets": offsets}
        self.curl_cheat(cmd_str, data_dict)
        self.client.LogAuto("changeServerTime {}".format(offsets))

    def addNewRadarEvent(self, even_id):
        """
        刷新雷达事件
        @param even_id: 事件ID
        """
        cmd_str = "addNewRadarEvent"
        data_dict = {
            "eventId": even_id,
            "uid": self.client.uid}
        self.curl_cheat(cmd_str, data_dict)

    def radarRefresh(self):
        """
        雷达补刷事件[当事件没有的时候刷]
        """
        cmd_str = "radarRefresh"
        data_dict = {
            "uid": self.client.uid}
        self.curl_cheat(cmd_str, data_dict)

    def setRadarRefreshLevel(self, set_lv):
        """
        设置刷新等级
        """
        cmd_str = "setRadarRefreshLevel"
        data_dict = {
            "uid": self.client.uid,
            "level": set_lv,
        }
        self.curl_cheat(cmd_str, data_dict)

    def forceChangeAllBuild2MaxLv(self):
        """
        飞升
        """
        cmd_str = "forceChangeAllBuild2MaxLv"
        data_dict = {
            "uid": self.client.uid,
        }
        self.curl_cheat(cmd_str, data_dict)

    def awardSystem(self, award_id=600001):
        cmd_str = "awardSystem"
        data_dict = {
            "systemType": award_id
        }
        self.curl_cheat(cmd_str, data_dict)

    def finishChapter(self, chapter_id=5):
        cmd_str = "finishChapter"
        data_dict = {
            "id": chapter_id,
            "uid": self.client.uid,
        }
        self.curl_cheat(cmd_str, data_dict)

    def unlockCityArea(self):
        cmd_str = "unlockCityArea"
        data_dict = {
            "uid": self.client.uid,
        }
        self.curl_cheat(cmd_str, data_dict)

    def placeAllianceBuild(self, pos_x=0, pos_y=0):
        """
        放置联盟中心
        @param pos_x: x
        @param pos_y: y
        @return:
        """
        self.client.LogDbg("aid is {}".format(self.client.aid))
        if not pos_x:
            pos_x, pos_y = AlliancePos.get(self.client.aid)
        # pos_x = 418
        # pos_y = 276
        cmd_str = "placeAllianceBuild"
        data_dict = {
            "mapId": 1,
            "bid": 1000,
            "x": pos_x,
            "y": pos_y,
            "uid": self.client.uid,
        }
        self.curl_cheat(cmd_str, data_dict)

    def setTaskAwardStatus(self, task_id=4320):
        """
        完成任务
        @param task_id: 任务ID
        @return:
        """
        cmd_str = "setTaskAwardStatus"
        data_dict = {
            "id": task_id,
            "uid": self.client.uid,
        }
        self.curl_cheat(cmd_str, data_dict)

    def cheat_get_and_wear_dress(self):
        self.client.LogDbg("cheat_get_and_wear_dress add_city_dress")
        # 添加资源
        self.client.cheat_task.add_city_dress()
        # 建造装扮
        self.client.LogDbg("cheat_get_and_wear_dress cheat_build_all_dress")
        self.client.city_task.cheat_build_all_dress()
        # 获取所有装扮道具
        self.client.LogDbg("cheat_get_and_wear_dress cheat_get_all_skins")
        self.client.city_task.cheat_get_all_skins()
        # 使用道具
        self.client.LogDbg("cheat_get_and_wear_dress use_all_dress_item")
        self.client.city_task.use_all_dress_item()
        # 建造付费装扮
        self.client.LogDbg("cheat_get_and_wear_dress build_money_dress")
        self.client.city_task.build_money_dress()
        # 初始化个人装扮
        self.client.LogDbg("cheat_get_and_wear_dress init_all_skin")
        self.client.city_task.init_all_skin()

    def activityAdd(self, act_id=100003):
        """
        开启活动
        @param task_id: 任务ID
        @return:
        """
        cmd_str = "activityAdd"
        data_dict = {
            "actId": act_id,
            "servers": [1],
            "paramTemplateId": 1,
            "specialShow": False,
            "startTimestamp": 1743211410,
        }
        self.curl_cheat(cmd_str, data_dict)

    def add_hero_res(self):
        # # 增加英雄装备
        self.add_hero_equip()
        self.add_hero_equip_item()
        self.add_hero_item()

    def addRadarRefreshExp(self):
        # 增加雷达经验
        cmd_str = "addRadarRefreshExp"
        data_dict = {
            "exp": 2,
            "uid": self.client.uid,
        }
        self.curl_cheat(cmd_str, data_dict)




