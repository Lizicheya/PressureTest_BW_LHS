# -*- coding: utf-8 -*-
"""
@file   account_task.py
@brief:
"""
from localData.errDef import GameErrIds
from time import sleep
import random

JOIN_AID_LIST = []  # 10005, 10006, 10007, 10008, 10009, 10010, 10011, 10012, 10013, 10014, 10015


class AccountTask():
    """账号模块"""

    def __init__(self, client):
        self.client = client

    def create_account_by_cheat(self):
        """
        作弊构建账号
        """
        # self.client.cheat_task.addAssets(100, 1)
        # self.client.cheat_task.forceChangeAllBuild2MaxLv()
        # 添加资源
        self.client.cheat_task.add_base_res()
        self.client.cheat_task.upAllTech()
        self.client.cheat_task.get_hero()
        self.client.cheat_task.finishChapter(1)
        self.client.cheat_task.finishChapter(2)
        self.client.cheat_task.finishChapter(3)
        self.client.cheat_task.finishChapter(4)
        self.client.cheat_task.finishChapter(5)
        # 完成章节任务【到第四章】
        self.client.task_task.cheat_challenge_barrier()
        # 建造建筑
        # self.client.city_task.cheat_build_default_build()
        self.client.city_task.remove_default_build()
        self.client.city_task.cheat_build_default_city()

        self.client.city_task.produceBlock()
        # self.client.city_task.remove_default_build()
        # self.client.city_task.cheat_build_default_city()

    def create_account_by_chapter_step(self, build_lv=1):
        self.client.cheat_task.add_base_res()
        # 完成章节任务【到第四章】无作弊
        self.client.task_task.chapter_task_one()
        self.client.task_task.chapter_task_two()
        self.client.task_task.chapter_task_three()
        self.client.task_task.chapter_task_four()
        self.client.Stop_user()

        self.client.task_task.chapter_task_unlock_city()
        self.client.city_task.cheat_build_default_city(build_lv=build_lv)
        self.client.lord_task.update_vip_lv()
        # self.client.Stop_user()

    def build_all_build(self):
        castle_lv = self.client.sync_data.get_building_info(100)
        self.client.LogDbg("castle_lv is {}".format(castle_lv))
        if castle_lv < 36:
            self.client.cheat_task.addAssets(100, 1)
            # 解锁区域
            self.client.cheat_task.unlockCityArea()
            # 添加资源
            self.client.cheat_task.add_base_res()
            # 升级科技
            # self.client.cheat_task.upAllTech()
            # 添加英雄
            self.client.cheat_task.get_hero()
            # 完成章节任务
            # self.client.cheat_task.finishChapter(1)
            # self.client.cheat_task.finishChapter(2)
            # self.client.cheat_task.finishChapter(3)
            # self.client.cheat_task.finishChapter(4)
            self.client.cheat_task.finishChapter(5)
            self.client.cheat_task.finishChapter(201)
            # 完成章节任务【到第四章】
            self.client.task_task.cheat_challenge_barrier()
            # 移除建筑
            self.client.city_task.remove_default_build()
            # 建造初始建筑
            self.client.task_task.task_chapter_one()
            # 建造建筑
            self.client.city_task.cheat_build_default_city(build_lv=30)
            # self.client.cheat_task.forceChangeAllBuild2MaxLv()
            # 获取并且穿装扮
            # self.client.cheat_task.cheat_get_and_wear_dress()

    def build_all_build_old(self, build_lv=1):
        """
        建造所有建筑
        """
        # self.client.cheat_task.unlockCityArea()

        self.client.task_task.chapter_task_one()
        self.client.task_task.chapter_task_two()
        self.client.task_task.chapter_task_three()
        self.client.task_task.chapter_task_four()

        # self.client.task_task.chapter_task_unlock_city()

        # 添加资源
        # self.client.cheat_task.add_base_res()
        # self.client.cheat_task.add_city_dress()

        # self.client.cheat_task.upAllTech()
        # self.client.cheat_task.get_hero()

        # self.client.city_task.cheat_build_default_city(build_lv=build_lv)
        # 建造装扮
        # self.client.city_task.cheat_build_all_dress()
        # 获取所有装扮道具
        # self.client.city_task.cheat_get_all_skins()
        # 使用道具
        # self.client.city_task.use_all_dress_item()
        # 建造付费装扮
        # self.client.city_task.build_money_dress()
        # 初始化个人装扮
        # self.client.city_task.init_all_skin()
        # self.client.cheat_task.unlockCityArea()

        # 出城不需要
        # self.client.city_task.build_default_city()
        # self.client.task_task.build_other_res_build()
        # self.client.lord_task.update_vip_lv()

    def change_build_pos(self):
        self.client.city_task.batchChangeBuildPos(104)
        self.client.city_task.batchChangeBuildPos(102)

    def creatOrJoinAlliance(self, join_aid=[], create_num=1):
        global JOIN_AID_LIST
        # self.build_all_build()
        # join_aid = JOIN_AID_LIST
        if not join_aid:
            # join_aid = random.choice(JOIN_AID_LIST)
            # self.client.alliance_task.applyJoinAlliance(join_aid, sync_pro="syncAllianceInfo",
            #                                             sync_key="allianceBasis")

            if self.client.client_id <= create_num:
                aid = self.client.alliance_task.get_alliance_id()
                self.client.LogDbg("aid is {}".format(aid))
                if not aid:
                    self.client.LogDbg("client_id is {}, creat_num is {}".format(self.client.client_id, create_num))
                    self.client.alliance_task.OnCreateAlliance(create_num, sync_pro="syncAllianceInfo",
                                                               sync_key="allianceBasis")
                    sleep(1)
                    self.client.alliance_task.recommendAlliance()
                    self.client.cheat_task.addAssets(1016, 99999999)
                    self.client.cheat_task.addAssets(1014, 99999999)
                    aid = self.client.alliance_task.get_alliance_id()
                if aid and aid not in JOIN_AID_LIST:
                    JOIN_AID_LIST.append(aid)
                    self.client.LogDbg("JOIN_AID_LIST {}".format(JOIN_AID_LIST))
            else:
                self.client.LogDbg("client_id is {}, creat_num is {}".format(self.client.client_id, create_num))
                sleep(10)
                while not JOIN_AID_LIST:
                    sleep(1)
                    self.client.LogDbg("JOIN_AID_LIST is None, please wait")

                join_aid = random.choice(JOIN_AID_LIST)
                self.client.alliance_task.applyJoinAlliance(join_aid, sync_pro="syncAllianceInfo",
                                                            sync_key="allianceBasis")
        else:
            if isinstance(join_aid, list):
                choice_aid = random.choice(join_aid)
            else:
                choice_aid = join_aid
            self.client.alliance_task.applyJoinAlliance(choice_aid, sync_pro="syncAllianceInfo",
                                                        sync_key="allianceBasis")

    def cheat_for_battle(self):
        self.client.cheat_task.unlockCityArea()
        self.client.cheat_task.forceChangeBuildLv(100, 30)
        self.client.cheat_task.forceChangeBuildLv(109, 30)
        self.client.cheat_task.add_base_res()
        self.client.cheat_task.add_army_item()
        self.client.cheat_task.addAllHero()
        self.client.cheat_task.upAllTech()
        self.client.cheat_task.add_hero_item()
        self.client.pve_battle_task.do_city_pve_battle(1003001)
        self.client.lord_task.update_vip_lv()
        self.creatOrJoinAlliance(create_num=3)
        self.client.cheat_task.addAssets(230020, 99999999)
        self.client.account_task.build_all_build()
        self.client.city_task.cheat_force_change_all_build(30)
        self.client.city_task.up_all_lv_0_build()
        self.client.cheat_task.get_hero()
        self.client.cheat_task.addAssets(1005, 999999)
        self.client.cheat_task.gmSimulateDeliver()
        self.client.cheat_task.addRadarRefreshExp()
        # self.client.Stop_user()

    def common_login_sync(self):
        """
        设置全局推送
        """
        # if self.client.re_login:
        #     self.client.city_task.set_global_spro = False
        #     self.client.radar_task.set_global_spro = False
        #     self.client.scene_task.set_global_spro = False
        #     self.client.tech_task.set_global_spro = False
        #     self.client.alliance_task.set_global_spro = False
        #     self.client.guide_task.set_global_spro = False
        #     self.client.task_task.set_global_spro = False
        #     self.client.hero_task.set_global_spro = False
        #     self.client.backpack_task.set_global_spro = False
        #     self.client.produce_task.set_global_spro = False
        #     self.client.queue_task.set_global_spro = False
        #     self.client.army_task.set_global_spro = False
        # self.client.city_task.set_city_global_sync()
        # self.client.radar_task.set_radar_global_sync()
        # self.client.scene_task.set_scene_global_sync()
        # self.client.tech_task.set_tech_global_sync()
        # self.client.alliance_task.set_alliance_global_sync()
        # self.client.guide_task.set_guide_global_sync()
        # self.client.task_task.set_task_global_sync()
        # self.client.hero_task.set_hero_global_sync()
        # self.client.backpack_task.set_item_global_sync()
        # self.client.produce_task.set_produce_global_sync()
        # self.client.queue_task.set_queue_global_sync()
        # self.client.army_task.set_army_global_sync()
        self.client.LogDbg("common_login_sync end")







