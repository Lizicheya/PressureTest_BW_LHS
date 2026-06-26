# -*- coding: utf-8 -*-
import random
import string
from time import time, sleep
# from alliance_mgr import AllianceMgr
from localData.errDef import GameErrIds
import threading
import random
CREATE_NUM = 2
semaphore = threading.Semaphore(CREATE_NUM)
class AllianceTask():
    def __init__(self, client):
        self.client = client
        self._version = "1"
        self.allianceInfo = {}
        self.aid_list = []
        self.applyIds = []
        self.kid = None
        self.aid = 0
        self.alliance_leader = 0    # 盟主UID

        self.used_hero_ids = set()  # 使用集合存储唯一ID

        self.set_global_spro = False    # 联盟全局推送
        self.hero_init = False      # 是否初始化英雄
        self.available_heroes = []

    def set_alliance_global_sync(self):
        if not self.set_global_spro:
            if "syncAllianceInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncAllianceInfo")
                self.client.global_sync_key_list.append("allianceBasis")
                self.client.global_sync_key_list.append("allianceTechnology")

            elif "allianceBasis" not in self.client.global_sync_key_list:
                self.client.global_sync_key_list.append("allianceBasis")
                self.client.global_sync_key_list.append("allianceTechnology")
            if "syncPendingTimes" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPendingTimes")
                self.client.global_sync_key_list.append("pendingTimes")
            if "syncPlayerInfo" not in self.client.global_sync_pro_list:
                self.client.global_sync_pro_list.append("syncPlayerInfo")
                self.client.global_sync_key_list.append("formations")
            elif "formations" not in self.client.global_sync_key_list:
                self.client.global_sync_key_list.append("formations")                
                

            self.set_global_spro = True

    # region 创建联盟
    def OnCreateAlliance(self,  create_num=2, sync_pro=None, sync_key=None):
        self.set_alliance_global_sync()
        alliance_name = self._RandomAllianceName()
        alliance_abbr = self._RandomAllianceAbbr()
        alliance_manifesto = self._RandomAllianceName()
        allianceNum = len(AllianceMgr.GetAlliance().keys())
        if allianceNum < create_num:
            res_pkt, sproto_info = self._CreateAlliance(alliance_abbr=alliance_abbr, alliance_name=alliance_name, alliance_manifesto=alliance_manifesto, sync_pro=sync_pro, sync_key=sync_key)
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                self.client.LogDbg("Create alliance success")
                # if sync_pro:
                #     sync_recv = sproto_info.get("sync_recv")
                #     if not sync_recv:
                #         sleep(3)
                #         self.client.RecvSyncInfo(sync_pro="syncAllianceInfo", sync_key="allianceBasis")
                self.aid = self.get_alliance_id()
                self.client.LogDbg("self.aid is {}".format(self.aid))
                AllianceMgr.AddNewAlliance(self.aid, self.client.uid)
                self.client.LogDbg("kid is {}".format(self.client.kid))
                AllianceMgr.AddAlliance(self.aid, self.client.kid)
            else:
                self.client.LogDbg("Create alliance failed err is {}".format(res_pkt.get("err")))
        else:
            self.client.LogDbg("allianceNum is {}".format(allianceNum))

    # region 解散联盟
    def disbandAlliance(self):
        sproto_name = "disbandAlliance"
        msg = {
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg(
            "disbandAlliance res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def reqAllianceHelp(self, queue_cfg_id=8):
        """
        请求联盟帮助
        @param queue_cfg_id:
        """
        sproto_name = "reqAllianceHelp"
        msg = {
            "queueCfgId": queue_cfg_id
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg(
            "reqAllianceHelp res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def getNpcTrialMonster(self, npc_diff=1):
        """
                获取怪物试炼怪物信息
                @param npc_diff: npcDiff 0: uint64 # 怪物难度 1=普通 2=精英
                """
        sproto_name = "getNpcTrialMonster"
        msg = {
            "npcDiff": npc_diff
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg(
            "getNpcTrialMonster res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        npc_objId = res_pkt.get("result").get("npcObjId")
        self.client.LogDbg("npc_objId is {}".format(npc_objId))
        return npc_objId

    def addNpcTrialTroop(self):
        target_id = self.getNpcTrialMonster()
        if target_id:
            army_info = self.client.army_task.set_troop_army_random_info()
            hero_info = self.client.hero_task.set_troop_hero_info()
            self.client.LogDbg("target_id is {}".format(target_id))
            res_pkt, sproto_info = self.client.scene_task.addAllTroop(target_id=target_id, army_info=army_info, hero_info=hero_info,
                                                                    sync_pro="syncAddSceneObj")
            # res_pkt, sproto_info = self.addAllTroop(target_id=target_id, army_info=army_info, hero_info=hero_info, is_rally=False, rally_index=1)
            self.client.LogDbg(
                "addCastleTroop res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
            sync_recv = sproto_info.get("sync_recv")
            self.client.LogDbg("sync_recv is {}".format(sync_recv))
            if res_pkt.get("err") == GameErrIds.TROOP_MAX_QUEUE:
                self.client.LogDbg("TROOP_MAX_QUEUE")
                self.troop_max_queue = True
            return res_pkt

    def reqHelpAllAllianceMember(self):
        """
        帮助所有成员
        """
        sproto_name = "reqHelpAllAllianceMember"
        msg = {
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg(
            "reqHelpAllAllianceMember res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def donateAllianceTechnology(self, donate_type=1, tech_id=1001):
        """
        联盟捐献
        @param queue_cfg_id:
        """
        sproto_name = "donateAllianceTechnology"
        msg = {
            "donateType": donate_type,
            "techId": tech_id
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg(
            "reqAllianceHelp res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def donateAllianceTimes(self, donate_time=5):
        """
        捐献多次
        @param donate_time:
        """
        self.aid = self.client.alliance_task.get_alliance_id()
        if not self.aid:
            castle_lv = self.client.sync_data.get_building_info(100)
            self.client.LogDbg("castle_lv is {}".format(castle_lv))
            if castle_lv < 6:
                self.client.LogDbg("castle_lv is {}".format(castle_lv))
                self.client.city_task.BuildBuilding(100, 6, is_fast=True)
            else:
                alliance_lv = self.client.sync_data.get_building_info(109)
                if not alliance_lv:
                    self.client.city_task.build_build(build_id=109, sync_pro="syncPlayerInfo", sync_key="city",
                                                      speed_up=True)
            self.createAndJoinAlliance(alliance_task=True)
            # return
        tech_list = self.get_alliance_tech()
        while donate_time > 0:
            tech_id = random.choice(tech_list)
            if not tech_id:
                self.client.LogDbg("tech_list is empty, cannot donate alliance times.")
                return  # 或者其他处理逻辑
            donate_type = random.randint(1, 2)
            self.donateAllianceTechnology(donate_type=donate_type, tech_id=tech_id)
            donate_time -= 1

    # def allianceAssist
            
    def arrangeFormation(self, formation_id=15, name="未命名15", team=None, team_index=1, hero_count=3):
        """
        布置阵型
        @param formation_id: 阵容id
        @param name: 阵容命名
        @param team: 队伍列表，每个元素是包含key和value的字典
        """
        sproto_name = "arrangeFormation"
        hero_value = self.set_arrange_hero_info(hero_count)
        # 默认队伍配置（严格按协议层级）
        default_team = [
            {  # 每个队伍是一个ComFormatiomTeam结构
                "key": team_index,  # 队伍编号(uint32)
                "value": hero_value
            }
        ]

        # 构建符合sproto协议的请求消息
        msg = {
            "formation": {
                "id": formation_id,    # uint32
                "name": name,          # string
                "team": team if team is not None else default_team,
                # "collectArmys": []    # *ComIntInt()（保留空数组）
            }
        }

        # 发送请求并接收响应
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])

        # 记录日志
        self.client.LogDbg(
            "arrangeFormation res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        
        return res_pkt, sproto_info
    
    def set_arrange_hero_info(self, count=3, random_num=False):
        # 获取可用英雄ID列表（排除已选过的）
        if not self.hero_init:
            self.available_heroes = [
                hero_id for hero_id in self.client.sync_data.hero_list 
                if hero_id not in self.used_hero_ids
            ]
            self.hero_init = True
        
        if not self.available_heroes:
            self.client.LogDbg("No available heroes left.")
            return []

        # 动态调整选择数量
        if random_num:
            count = random.randint(1, len(self.available_heroes))
        else:
            count = min(count, len(self.available_heroes))

        # 随机选择英雄ID
        selected_hero_ids = random.sample(self.available_heroes, count)
        
        
        # 记录已选ID
        # 正确代码（集合操作）
        self.used_hero_ids.update(selected_hero_ids)  # 集合可批量添加元素

        self.available_heroes = [
                hero_id for hero_id in self.available_heroes
                if hero_id not in self.used_hero_ids
            ]

        # 构建返回数据
        hero_info = []
        army_info = self.client.army_task.set_troop_army_random_info(max_army=True)
        for index, hero_id in enumerate(selected_hero_ids, start=1):
            hero_info.append({
                "army": army_info,
                "heroId": hero_id,
                "index": index
            })
        
        self.client.LogDbg(f"hero_info: {hero_info}")
        return hero_info

        # region 内部方法
    # region 创建联盟
    def _CreateAlliance(self, alliance_abbr=None, alliance_name=None, alliance_manifesto=None, sync_pro=None, sync_key=None, count=1):
        """
        :param allianceAbbr: 联盟缩写
        :param allianceName: 联盟名称
        :param allianceManifesto: 联盟宣言
        :param count:需要建多少个联盟，输入为1就只建一个
        :return:
        """
        sproto_name = "createAlliance"
        msg = {
            "setInfo": {
                "abbName": alliance_abbr,
                "announcement": alliance_manifesto,
                "colorId": 9,
                "flagId": 58,
                "fullName": alliance_name,
                "isVerify": False,
                "language": 10001,
                "patternId": 206,
                "power": 0
            }
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, sync_pro=sync_pro, sync_key=sync_key, ignoreErrs=[GameErrIds.ALLIANCE_HAD_ALLIANCE])
        self.client.LogDbg(
            "createAlliance res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        if res_pkt.get("err") == GameErrIds.SUCCESS:
            self.client.LogDbg("Create an alliance success")
        else:
            self.client.LogDbg("Create an alliance failed, error_code is {}".format(res_pkt.get("err")))
        return res_pkt, sproto_info

    # endregion

    # region _RandomSpechars
    def _RandomSpechars(self):
        Seed = "1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()_+=-?/|\',.~`"
        sa = []
        lenth = random.randint(2, 22)  # 使用 random.randint() 生成随机字符
        for _ in range(lenth):
            sa.append(random.choice(Seed))
        Spechars = ''.join(sa)
        return Spechars

    # endregion

    # region _RandomAllianceName
    def _RandomAllianceName(self):
        Seed = "1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
        sa = []
        length = random.randint(5, 20)  # 使用 random.randint() 生成随机整数
        for _ in range(length):
            sa.append(random.choice(Seed))
        AllianceName = ''.join(sa)
        return AllianceName

    # endregion

    # region _RandomAllianceAbbr
    def _RandomAllianceAbbr(self):
        Seed = "1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
        sa = []
        for _ in range(4):
            sa.append(random.choice(Seed))
        AllianceAbbr = ''.join(sa)
        return AllianceAbbr
    # endregion

    # region 外部接口
    # region 创建联盟
    def CreateAlliance(self, allianceAbbr=None, allianceName=None, allianceManifesto=None, count=1):
        """
        :param allianceAbbr: 联盟缩写
        :param allianceName: 联盟名称
        :param allianceManifesto: 联盟宣言
        :param count:需要建多少个联盟，输入为1就只建一个
        :return:
        """
        self.set_alliance_global_sync()
        isSucceed = False
        if allianceAbbr or allianceName or allianceManifesto is None:
            alliance_name = self._RandomAllianceName()
            alliance_abbr = self._RandomAllianceAbbr()
            alliance_manifesto = self._RandomAllianceName()
        else:
            alliance_abbr = allianceAbbr
            alliance_manifesto = allianceManifesto
            alliance_name = allianceName
        sproto_name = "createAlliance"
        msg = {
            "setInfo": {
                "abbName": alliance_abbr,
                "announcement": alliance_manifesto,
                "colorId": 9,
                "flagId": 58,
                "fullName": alliance_name,
                "isVerify": False,
                "language": 10001,
                "patternId": 206,
                "power": 0
            }
        }
        alliance_num = len(AllianceMgr.GetAlliance().keys())
        if alliance_num >= count:
            isSucceed = True
        else:
            res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
            self.client.LogDbg(
                "createAlliance res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
            if res_pkt.get("err") == GameErrIds.SUCCESS:
                self.client.LogDbg("Create an alliance success")
                if not self.aid:
                    self.aid = self.get_alliance_id()
                self.client.LogDbg("aid is {}".format(self.aid))
                AllianceMgr.AddNewAlliance(self.aid, self.client.uid)
                self.client.LogDbg("kid is {}".format(self.client.kid))
                AllianceMgr.AddAlliance(self.aid, self.client.kid)
            else:
                self.client.LogDbg("Create an alliance failed, error_code is {}".format(res_pkt.get("err")))
        return {'isSucceed': isSucceed}

    # endregion

    def applyJoinAlliance(self, aid, sync_pro=None, sync_key=None):
        """
        申请加入联盟
        @param aid: 联盟ID
        """
        self.set_alliance_global_sync()
        sproto_name = "applyJoinAlliance"
        msg = {
            "aid": aid
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, sync_pro=sync_pro, sync_key=sync_key,
                                                       ignoreErrs=[GameErrIds.ALLIANCE_HAD_ALLIANCE])

        self.client.LogDbg(
            "applyJoinAlliance res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        if res_pkt.get("err") == GameErrIds.SUCCESS:
            self.client.LogDbg("applyJoinAlliance  success")
            # if sync_pro:
            #     sync_recv = sproto_info.get("sync_recv")
            #     if not sync_recv:
            #         sleep(3)
            #         self.client.RecvSyncInfo(sync_pro="syncAllianceInfo", sync_key="allianceBasis", is_recv_all=True)
            self.aid = self.get_alliance_id()
            self.client.LogDbg("self.aid is {}".format(self.aid))
            AllianceMgr.AddNewAlliance(self.aid, self.client.uid)
            self.client.LogDbg("kid is {}".format(self.client.kid))
            AllianceMgr.AddAlliance(self.aid, self.client.kid)
            return res_pkt
        else:
            return res_pkt


    def cancelJoinAlliance(self, aid):
        """
        取消申请加入联盟
        @param aid: 联盟ID
        """
        sproto_name = "cancelJoinAlliance"
        msg = {
            "aid": aid
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg(
            "cancelJoinAlliance res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def agreeJoinAlliance(self, sid):
        """
        同意申请加入联盟
        @param sid: 玩家ID
        """
        sproto_name = "agreeJoinAlliance"
        msg = {
            "sid": sid
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg(
            "agreeJoinAlliance res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def refuseJoinAlliance(self, sid):
        """
        拒绝玩家申请
        @param sid: 玩家ID
        """
        sproto_name = "refuseJoinAlliance"
        msg = {
            "sid": sid
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg(
            "refuseJoinAlliance res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def kickoutAlliance(self, sid, reason):
        """
        拒绝玩家申请
        @param sid: 玩家ID
        @param reason: 踢人理由
        """
        sproto_name = "kickoutAlliance"
        msg = {
            "sid": sid,
            "reason": reason
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg(
            "kickoutAlliance res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def setAllianceMemberRank(self, sid, reason):
        """
        拒绝玩家申请
        @param sid: 玩家ID
        @param reason: 踢人理由
        """
        sproto_name = "setAllianceMemberRank"
        msg = {
            "sid": sid,
            "reason": reason
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg(
            "setAllianceMemberRank res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def getAllianceMembers(self):
        """
        获取联盟成员列表
        """
        sproto_name = "getAllianceMembers"
        msg = {
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg(
            "getAllianceMembers res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

    def recommendAlliance(self):
        """
        联盟推荐
        """
        sproto_name = "recommendAlliance"
        msg = {
            "beginPos": 1,
            "endPos": 10
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg(
            "res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
        alliance_list = res_pkt.get("result").get("allianceList")
        if alliance_list:
            for alliance_info in alliance_list:
                aid = alliance_info.get("aid")
                if aid not in self.aid_list:
                    self.aid_list.append(aid)
        self.client.LogDbg("aid list is {}".format(self.aid_list))
        return self.aid_list

    def reqAllianceDetailInfo(self, req_aid=None):
        """
        查看联盟信息
        """
        sproto_name = "reqAllianceDetailInfo"
        msg = {
            "aid": req_aid,
            "serverId": self.client.kid
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg(
            "reqAllianceDetailInfo res_pkt is {},\n sproto_info is {}".format(res_pkt, sproto_info))
        alliance_info = res_pkt.get("result")
        return alliance_info

    def reqAllianceMemberInfo(self, req_aid=None):
        """
        查看成员信息
        """
        sproto_name = "reqAllianceMemberInfo"
        msg = {
            "aid": req_aid,
            "serverId": self.client.kid
        }
        res_pkt, sproto_info = self.client.SendAndRecv(sproto_name, msg, ignoreErrs=[])
        self.client.LogDbg(
            "reqAllianceMemberInfo res_pkt is {},\n sproto_info is {}".format(res_pkt, sproto_info))
        return res_pkt.get("result").get("members")

    def get_alliance_id(self):
        """
        获取联盟ID
        """
        alliance_info = self.client.sync_data.get_alliance_login_data()
        if alliance_info:
            base_info = alliance_info.get("base")
            if base_info:
                self.aid = base_info.get("aid")
        return self.aid

    def get_alliance_leader(self, aid=None):
        """
        获取联盟ID
        """
        if not self.alliance_leader:
            if not aid and not self.alliance_leader:
                aid = self.client.aid
            self.client.LogDbg("aid is {}".format(aid))
            alliance_info = self.reqAllianceDetailInfo(aid)
            self.client.LogDbg("alliance_info is {}".format(alliance_info))
            if alliance_info:
                self.alliance_leader = alliance_info.get("detailInfo").get("leaderId")
            self.client.LogDbg("alliance_leader is {}".format(self.alliance_leader))
        return self.alliance_leader

    def get_member_list(self, target_aid):
        member_info = self.reqAllianceMemberInfo(target_aid)
        member_uid_list = list(member_info.keys())
        self.client.LogDbg("member_uid_list is {}, type is {}".format(member_uid_list, type(member_uid_list)))
        return member_uid_list

    def get_alliance_member_count(self, target_aid):
        member_info = self.reqAllianceMemberInfo(target_aid)
        member_count = len(member_info)
        self.client.LogDbg("member_count is {}".format(member_count))
        return member_count

    def createAndJoinAlliance(self, create_num=2, create_new=True, join_aid_list=[], alliance_task=False):
        """
        创建/加入联盟
        @param create_new:
        @param create_num:
        @return:
        """
        self.client.LogDbg("Run in createAndJoinAlliance")
        aid = self.get_alliance_id()
        self.client.LogDbg("aid is {}".format(aid))
        if not aid:
            if alliance_task:
                join_aid = random.randint(10001, 10030)
                # uid_num = self.client.uid // 2
                # if uid_num == 1:
                #     join_aid = 10005
                # else:
                #     join_aid = 10006
                res_pkt = self.client.alliance_task.applyJoinAlliance(join_aid, sync_pro="syncAllianceInfo",
                                                            sync_key="allianceBasis")
                if res_pkt.get("err") == GameErrIds.ALLIANCE_MEMBER_FULL:
                    allianceNum = len(AllianceMgr.GetAlliance().keys())
                    if allianceNum < create_num and self.client.client_id <= create_num:
                        with semaphore:
                            res_pkt = self.client.alliance_task.OnCreateAlliance(create_num=create_num,
                                                                       sync_pro="syncAllianceInfo",
                                                                       sync_key="allianceBasis")
                            sleep(1)
                            self.client.heart_task.heartBeat()
                            if res_pkt.get("err") == GameErrIds.SUCCESS:
                                self.client.cheat_task.addAssets(1016, 99999999)
                                self.client.cheat_task.addAssets(1014, 99999999)
                    else:
                        join_aid = AllianceMgr.RandomChoiceAlliance()
                        if join_aid:
                            self.client.LogDbg("join_aid is {}".format(join_aid))
                            res_pkt = self.client.alliance_task.applyJoinAlliance(join_aid, sync_pro="syncAllianceInfo",
                                                                        sync_key="allianceBasis")
                            if res_pkt.get("err") != GameErrIds.SUCCESS:
                                self.client.alliance_task.OnCreateAlliance(create_num=create_num,
                                                                           sync_pro="syncAllianceInfo",
                                                                           sync_key="allianceBasis")
                self.client.LogDbg("Run in createAndJoinAlliance *** ")
            elif join_aid_list:
                join_aid = random.choice(join_aid_list)
                self.client.LogDbg("join_aid_list is {}, join_aid is {}".format(join_aid_list, join_aid))
                self.client.alliance_task.applyJoinAlliance(join_aid, sync_pro="syncAllianceInfo",
                                                            sync_key="allianceBasis")

            elif create_new:
                # if self.client.client_id <= create_num:
                allianceNum = len(AllianceMgr.GetAlliance().keys())
                if allianceNum < create_num and self.client.client_id <= create_num:
                    with semaphore:
                        self.client.alliance_task.OnCreateAlliance(create_num=create_num, sync_pro="syncAllianceInfo", sync_key="allianceBasis")
                        self.client.cheat_task.addAssets(1016, 99999999)
                        self.client.cheat_task.addAssets(1014, 99999999)
                else:
                    join_aid = AllianceMgr.RandomChoiceAlliance()
                    if join_aid:
                        self.client.LogDbg("join_aid is {}".format(join_aid))
                        self.client.alliance_task.applyJoinAlliance(join_aid, sync_pro="syncAllianceInfo", sync_key="allianceBasis")
            else:
                self.client.LogDbg("Run in here")
                # join_aid = AllianceMgr.RandomChoiceAlliance()
                aid_list = self.client.alliance_task.recommendAlliance()
                join_aid = random.choice(aid_list)
                if join_aid:
                    self.client.LogDbg("join_aid is {}".format(join_aid))
                    self.client.alliance_task.applyJoinAlliance(join_aid, sync_pro="syncAllianceInfo", sync_key="allianceBasis")
                else:
                    if self.client.client_id < create_num:
                        with semaphore:
                            self.client.alliance_task.OnCreateAlliance(create_num=create_num, sync_pro="syncAllianceInfo", sync_key="allianceBasis")
                    else:
                        join_aid = AllianceMgr.RandomChoiceAlliance()
                        if join_aid:
                            self.client.LogDbg("join_aid is {}".format(join_aid))
                            self.client.alliance_task.applyJoinAlliance(join_aid, sync_pro="syncAllianceInfo", sync_key="allianceBasis")

            self.aid = self.get_alliance_id()
            if not self.aid:
                return self.createAndJoinAlliance(create_new=create_new, create_num=create_num)
        else:
            self.client.LogDbg("aid is {}".format(aid))
            self.client.LogDbg("self.aid is {}".format(self.aid))
            AllianceMgr.AddNewAlliance(self.aid, self.client.uid)
            self.client.LogDbg("kid is {}".format(self.client.kid))
            AllianceMgr.AddAlliance(self.aid, self.client.kid)

    def alliance_battle(self, is_leader_mass=True, target_aid=10001):
        """
        联盟之间的战争
        @param target_aid:  目标联盟ID
        @param is_leader_mass: 是否队长发起
        @return:
        """
        # if is_leader_mass:
        #     leader_uid = self.client.alliance_task.get_alliance_leader()
        #     if leader_uid != self.client.uid:
        #         return
        # sleep(10)
        self.client.LogDbg("Run in alliance_battle")
        if not self.aid:
            self.aid = self.client.alliance_task.get_alliance_id()
        # if self.aid == 10001:
        #     target_aid = 10002
        # else:
        #     target_aid = 10001

        # member_list = self.get_member_list(target_aid)
        # target_uid = random.choice(member_list)
        target_uid = random.choice([100001, 100002, 100003])
        self.client.LogDbg("target_uid is {}".format(target_uid))

        target_id = self.client.lord_task.get_target_id_by_uid(target_uid)
        self.client.scene_task.addCastleTroop(target_id=target_id, is_rally=True, rally_index=1)

    def join_mass_troop(self, join_troop=True):
        if self.client.sync_data.troop_can_mass:
            join_troop_id = random.choice(self.client.sync_data.troop_can_mass)
            self.client.scene_task.addCastleTroop(target_id=join_troop_id, join_troop=join_troop)
            self.client.LogDbg("join_mass_troop join_troop_id is {}".format(join_troop_id))

    def get_alliance_tech(self):
        """
        获取联盟科技ID
        """
        alliance_tech_info = self.client.sync_data.allianceTechnology
        self.client.LogDbg("alliance_tech_info is {}".format(alliance_tech_info))
        tech_list = [key for key, value in alliance_tech_info.items() if
                     isinstance(key, int) and value.get('status') == 2]
        self.client.LogDbg("tech_list is {}".format(tech_list))
        if not tech_list:
            tech_list.append(1001)
        return tech_list

    __Dummy = None

class AllianceMgr(object):
    _alliances = {}
    _alliances_kid = {}

    @classmethod
    def AddNewAlliance(cls, aid, uid):
        cls._alliances[aid] = uid

    @classmethod
    def RemoveAlliance(cls, aid):
        if aid in cls._alliances:
            del cls._alliances[aid]

    @classmethod
    def UpdateAlliance(cls, aid, oldUid, newUid):
        cls._alliances[aid] = newUid

    @classmethod
    def RandomChoiceAlliance(cls):
        if len(cls._alliances) == 0:
            return 0
        alliances_list = list(cls._alliances.keys())  # 转换为列表
        return random.choice(alliances_list)

    @classmethod
    def GetAlliance(cls):
        return cls._alliances

    # 新增存放aid 和 kid 关系
    @classmethod
    def AddAlliance(cls, aid, kid):
        cls._alliances_kid[aid] = kid
        print("after add the alliances_kid is {}".format(cls._alliances_kid))

    @classmethod
    def RandomChoiceAllianceByKid(cls, kid):
        aid_list = []
        if len(cls._alliances_kid) == 0:
            return 0
        for k, v in cls._alliances_kid.items():
            if v == kid:
                aid_list.append(k)
        return random.choice(aid_list)