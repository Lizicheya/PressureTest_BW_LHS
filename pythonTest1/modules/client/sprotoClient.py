#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
   Info:
       - File: sprotoClient.py
'''
# 一般找不到的self.client.XXX在sprotoClient文件去找一下定义        对应self.XXX

import gc
import asyncio
import os
import json
import sys

import pysproto
from gevent._semaphore import Semaphore
sys.stdout = sys.__stdout__
# 获取当前文件所在的目录
current_directory = os.path.dirname(os.path.abspath(__file__))

# 添加项目根目录到 sys.path
project_root = os.path.dirname(current_directory)
# sys.path.append(os.path.join(project_root, 'ergate'))
sys.path.append(os.path.join(project_root))
sys.path.append(os.path.join(project_root, 'modules'))
sys.path.append(os.path.join(project_root, 'modules', 'city'))
sys.path.append(os.path.join(project_root, 'commonUtils'))
from pysproto import sproto_create, sproto_type, sproto_encode, sproto_decode, sproto_pack, sproto_unpack, sproto_protocol
import contextlib, struct, time
from gevent import select
from pathlib import Path
import inspect
from commonUtils.commonLogger import CommonLogger

projectPath = Path(__file__).absolute().parent.parent.parent
log_directory = projectPath / "logs"
global_dbg_logger = None
global_msg_logger = None
global_auto_logger = None
global_robot_logger = None


class Tcp(object):

    # 登陆返回码定义(copy from server code)
    Err_Login_HandshakeFailed = 400  # 登录握手失败
    Err_Login_AuthTokenSuccess = 200  # token认证成功
    Err_Login_Unauthorized = 401  # 自定义的auth_handler不认可token
    Err_Login_Forbidden = 403  # 自定义的login_handler执行失败
    Err_Login_NotAcceptable = 406  # 该用户已经在登陆中(只发生在 multilogin 关闭时)
    Err_Login_NotExistServer = 501  # 网关不存在
    Err_Login_BeSealed = 502  # 账号处于封号状态

    # def __init__(self):
    #     # super(Tcp, self).__init__()
    def __init__(self, environment):
        # 调试
        # self.loop = asyncio.new_event_loop()
        # asyncio.set_event_loop(self.loop)
        self.locust_client = AowClient(environment)
        self.gameSock = None    # 初始变量
        self.data = {}  # 客户端数据
        self.observers = []     # 观察这一类推送消息
        self.observersList = []     # 观察记录list
        self.pktSessionId = 1
        self.doKickout = 0
        self.kickoutReason = "unknown"
        self.errAnalyses = {}       # 记录错误码
        self.c2s_sp = None
        self.s2c_sp = None
        self.uid = 0
        self.kid = 1        # 原王国ID
        self.cross_kid = 0  # 跨服战匹配王国ID
        self.current_kid = 0    # 当前王国ID
        self.aid = 0        # 联盟ID
        self.nick_name = None     # 玩家昵称
        self.castle_x = 0   # 城堡的X坐标
        self.castle_y = 0   # 城堡的Y坐标
        self.user_info = {}
        self.user_lt_id = ""
        self.client_id = 0  # 机器人ID
        self.max_client = 0     # 登录玩家数量

        self.aow_config = None
        self.client_info = {}
        self.re_login = False

        self.log_dbg = None
        self.log_msg = None
        self.log_auto = None
        self.log_robot = None
        self.log_lev = "Info"

        self.__session = {}
        # self.__sproto = {}
        self.__session2name = {}  # 存放name和session信息，可根据name找session
        self.__name2session = {}  # 存放session和name信息,  可根据session找name

        # 推送订阅管理
        self.global_sync_pro_list = []
        self.global_sync_key_list = []

        # 声明使用类
        # from modules.alliance.alliance_taskset import AllianceTask
        # # from modules.moduleData.module_data import ModuleData

        # 初始化全局推送相关函数
        from modules.syncData.sync_data import SyncData


        from modules.common.common import CommonFun
        # from modules.city.city_task import CityTask
        from modules.cheat.cheat_task import CheatTask
        # from modules.barrier.barrier_task import BarrierTask
        from modules.lord.lord_task import LordTask
        # from modules.army.army_task import ArmyTask
        # from modules.shop.shop_task import ShopTask
        from modules.heart.heart_task import HeartBeat
        from modules.protocol.protocol_task import ProtocolTaskSet
        from modules.scene.scene_task import SceneTask
        # from modules.hero.hero_task import HeroTask
        # from modules.task.task_task import TaskTask
        # from modules.pveBattle.pve_battle_task import PveBattleTask

        # 登录后账号模块信息，以及设置默认推送开关
        from modules.account.account_task import AccountTask
        # from modules.radar.radar_task import RadarTask
        # from modules.technology.technology_task import TechnologyTask
        # from modules.gameQueue.queue_task import QueueTask
        # from modules.productLine.product_line_task import ProductLineTask
        # from modules.exchange.exchange_task import ExchangeTask
        # from modules.mail.mail_task import MailTask
        # from modules.backpack.backpack_task import BackpackTask
        # from modules.guide.guide_task import GuideTask
        # from modules.arena.arena_task import ArenaTask
        # from modules.protocolTest.protocol_test_task import ProtocolTestTask
        # from modules.personPvp.person_pvp_task import PersonPvpTask
        # from modules.produce.produce_task import ProduceTask
        # from modules.alliance.alliance_transport_taskset import AllianceTransportTask

        # self.alliance_task = AllianceTask(self)
        # # self.module_data = ModuleData(self)
        self.sync_data = SyncData(self)
        self.common_fun = CommonFun(self)
        # self.city_task = CityTask(self)
        self.cheat_task = CheatTask(self)
        # self.barrier_task = BarrierTask(self)
        self.lord_task = LordTask(self)
        # self.army_task = ArmyTask(self)
        # self.shop_task = ShopTask(self)
        self.heart_task = HeartBeat(self)
        self.protocol_task = ProtocolTaskSet(self)
        self.scene_task = SceneTask(self)
        # self.hero_task = HeroTask(self)
        # self.task_task = TaskTask(self)
        # self.pve_battle_task = PveBattleTask(self)
        self.account_task = AccountTask(self)
        # self.radar_task = RadarTask(self)
        # self.tech_task = TechnologyTask(self)
        # self.queue_task = QueueTask(self)
        # self.product_task = ProductLineTask(self)
        # self.exchange_task = ExchangeTask(self)
        # self.mail_task = MailTask(self)
        # self.backpack_task = BackpackTask(self)
        # self.guide_task = GuideTask(self)
        # self.arena_task = ArenaTask(self)
        # self.pvp_task = PersonPvpTask(self)
        # self.produce_task = ProduceTask(self)
        # self.protocol_test = ProtocolTestTask(self)
        # self.alliance_trainsport_task = AllianceTransportTask(self)

        from modules.login.comAow import LoginComAow
        self.login = LoginComAow(self)

    def init_c2s_sp(self):
        self.LogDbg("projectPath is {}".format(projectPath))
        if self.c2s_sp is None:
            with open(projectPath / "sprotoGen/sproto/c2s.spb", "rb") as fh:
                content = fh.read()
                self.LogDbg("c2s.spb文件成功读取 is ")

                # 这里之前失败了，返回的是None（原因：项目根目录下缺少文件：pysproto.cp311-win_amd64.pyd）
                self.c2s_sp = sproto_create(content)
                self.LogDbg("sproto_create成功創建 is {}".format(self.c2s_sp))

    def get_c2s_st(self, structName):
        self.init_c2s_sp()
        self.LogDbg("self.c2s_sp 成功返回 {}".format(self.c2s_sp))
        # sproto_type定义一个消息类型（在此处是"package"）：表示一个特定的消息结构或数据格式
        st = sproto_type(self.c2s_sp, structName)
        self.LogDbg("st 成功创建 {}".format(projectPath))
        return st

    def get_c2s_req_resp(self, msgNameOrTag):
        self.init_c2s_sp()
        # 是创建一个协议对象，用于解析和生成消息帧；返回一个协议对象，包含消息结构定义和解析逻辑
        tag, req, resp = sproto_protocol(self.c2s_sp, msgNameOrTag)
        return tag, req, resp

    def init_s2c_sp(self):
        if self.s2c_sp is None:
            with open(projectPath / "sprotoGen/sproto/s2c.spb", "rb") as fh:
                content = fh.read()
                self.s2c_sp = sproto_create(content)

    def get_s2c_st(self, structName):
        self.init_s2c_sp()
        st = sproto_type(self.s2c_sp, structName)
        return st

    def get_s2c_req_resp(self, msgNameOrTag):
        self.init_s2c_sp()
        tag, req, resp = sproto_protocol(self.s2c_sp, msgNameOrTag)
        if req == -1:
            req = None
        if resp == -1:
            resp = None
        return tag, req, resp

    def get_s2c_name_or_type(self, name_or_tag):
        res_name_or_tag, req, resp = self.get_s2c_req_resp(name_or_tag)
        return res_name_or_tag

    # 1、auth方法登录游戏服时，通过switchBackground方法调用，传入参数为：protoName="switchBackground", msg=msg
    def SendAndRecv(self, protoName, msg, sync_pro=None, sync_key=None, errKill=False, ignoreErrs=None):
        """
        发送协议包，并在发送完后直接接收指定协议的游戏包，在不指定recvMsgCmd及recvMsgId时将接收跟发送消息时用的protoName完成接收
        :returns: 协议包, 原始包大小

        """
        # self.LogDbg("SendAndRecv, protoName is {}".format(protoName))
        self.Send(protoName, msg, errKill)
        return self.Recv(protoName,
                         ignoreErrs=ignoreErrs,
                         errKill=errKill,
                         sync_pro=sync_pro,
                         sync_key=sync_key,
                         )

    def packNetMsg(self, session, msgNameOrTag, msg):
        self.LogDbg("msgNameOrTag is {} msg is{}".format(msgNameOrTag, msg))
        # stPackage是一个"package"的新定义的消息结构或数据类型
        # 在SProto中，'package'类型通常被用来表示一个包含其他类型的容器结构。通过sproto_type('package')，可以生成一个专门用于处理这种容器类型的对象

        # STPACKAGE和PACKAGE的区别:\
        # 在Sproto中, stPackage通常是指协议中定义的消息类型名称，而package则可以理解为实际的数据包内容。
        # 例如，在上面的示例中：stPackage是协议定义的一部分，描述了消息的结构。package是具体的内容，包含了需要编码的实际数据。
        stPackage = self.get_c2s_st("package")
        # 登录时这里的msgNameOrTag大概率是"reqlogin"
        retTag, req, resp = self.get_c2s_req_resp(msgNameOrTag)
        # 判断是否为字符串类型，否：则msgNameOrTag表示消息的名称
        if type(msgNameOrTag) == type('a'):
            tag = retTag
            # self.LogDbg("tag = retTag")
        else:
            tag = msgNameOrTag
            # self.LogDbg("tag = msgNameOrTag")

        self.LogDbg("tag:" + str(tag))
        package = {
            "type": tag,
            "session": session,
        }
        # sproto_encode和sproto_decode通常会搭配使用（即使不需要解码后的数据，尽量给个定义）
        # sproto_encode将消息内容package编码为二进制数据,由于这个过程需要依赖协议对象(该对象通过 sproto_protocol 创建)，stPackage是一个类型对象，表示要编码的数据类型
        packageData = sproto_encode(stPackage, package)                 # 这个仅是协议名称和type、session相关
        # sproto_decode用于将二进制数据解码为Lua表结构；stPackage是一个类型对象，表示要解码的数据类型；packageData表示上面编码后的二进制字符串，表示要被解码的数据包
        dest, r = sproto_decode(stPackage, packageData)

        # self.LogDbg("dest package.type:" + str(dest["type"]))
        # self.LogDbg("dest package.session:" + str(dest["session"]))
        # self.LogDbg("req is {} type is {}, msg is {} msg type is {}".format(req, type(req), msg, type(msg)))

        # 对真正的数据内容进行编码（账号和sdktoken）
        msgData = sproto_encode(req, msg)
        # self.LogDbg("pack encode msg")
        netData = packageData + msgData
        # 用于将 Python 数据结构序列化为 SProto 协议格式的数据流；netData：需要序列化的 Python 字典对象
        netData = sproto_pack(netData)
        netMsgLen = netData.__len__()
        # self.LogDbg("netMsgLen:" + str(netMsgLen))

        # struct.pack将Python数据类型转换为C语言中的二进制数据格式；           后面可以使用struct.unpack将二进制数据解包为Python数据类型
        packedMsg = struct.pack('>h{}s'.format(netMsgLen), netMsgLen, netData)
        # self.LogDbg("packedMsg:" + str(packedMsg))
        if resp is not None:
            self.__session[session] = resp
        else:
            self.__session[session] = True
        # self.LogDbg("In packNetMsg update __session, session is {}, __session is {}".format(session, self.__session))
        return packedMsg

    def Send(self, protoName, msg=None, errKill=False):
        """
        sproto_Send 函数
        :param errKill: 错误时是否kill掉client
        :param protoName: proto名字, 字符串 如：login
        :param pkt: 包体内容，{‘xxxx':'xxxx"}
        :param outerMsg: 外围消息
        :return:
        """
        try:
            if self.gameSock is None:
                raise Exception('game socket is None, could not send msg: {}'.format(msg))
            session = self.pktSessionId
            self.pktSessionId += 1
            
            self.LogDbg("这里是packNetMsg 打包前  {}".format(protoName))
            
            packed_msg = self.packNetMsg(session, protoName, msg)
            
            self.LogDbg("这里是packNetMsg 打包后  {}".format(packed_msg))
            
            self.gameSock.send(packed_msg)
            # 测试是否发送成功
            # 发送数据
            # sent_bytes = self.gameSock.send(packed_msg)
            # if sent_bytes == len(packed_msg):
            #     print("发送成功")
            # else:
            #     print("发送部分数据，可能存在问题")

            if protoName != "confirmNetMsg":
                self.__session2name[session] = protoName
                self.__name2session[protoName] = session
            if msg:
                self.LogDbg('>>>>>>>>>>>>>>>>>>>>Send: {}:{} session is {}'.format(protoName, msg, session))
            else:
                self.LogDbg('>>>>>>>>>>>>>>>>>>>>Send: {} session is {}'.format(protoName, session))
            self.LogMsg('Send [{}:{}]:\n{}'.format(session, protoName, json.dumps(
                msg, sort_keys=True, separators=(',', ': '), indent=4)))
            self.LogDbg('Send [{}:{}]:\n{}'.format(session, protoName, json.dumps(
                msg, sort_keys=True, separators=(',', ': '), indent=4)))

        except Exception as e:
            self.LogDbg("e is {} ***".format(e), log_lev="Error")
            # 遇到断开情况，重新链接
            errMsg = 'Send packet failed, pro_name:{}, msg:{}, e:{}'.format( protoName, msg, e)
            if errKill:
                # self.Kill()
                self.Stop_user()
                self.LogDbg(errMsg)
                raise
            else:
                re_login = self.aow_config.get("IsReLogin")
                if re_login:
                    self.LogDbg("Reconnect *********")
                    self.re_login = True
                    self.login.autoLogin()
                    self.getLoginInit()
                    return self.Send(protoName, msg, errKill)
                else:
                    raise

    def Recv(self, protoName=None, ignoreErrs=None, errKill=False, sync_pro=None, sync_key=None):
        recv_sproto_type = None
        recv_sproto_name = None
        recv_session = -2
        result = {}
        error_code = -2
        sync_recv = False
        try:
            if self.gameSock is None:
                raise Exception('Client not connect to server, Recv failed')
            self.LogDbg("@@@ Run in Recv, protoName is {}, sync_pro is {}, sync_key is {}".format(protoName, sync_pro, sync_key))
            # self.LogDbg("call recvOne 3")
            try:
                recv_sproto_type, recv_sproto_name, recv_session, result, error_code = self.recvOne()
                print("recvOne接受后result =  ",recv_sproto_name, result)
                self.LogDbg("recv_sproto_name is {}, recv_session is {}".format(recv_sproto_name, recv_session))
            except Exception as e:
                # self.LogDbg("=====================In Recv Exception is {}".format(e), log_lev="Error")
                self.LogAuto("=====================In Recv Exception is {}".format(e))
            self.LogDbg("recvOne后面，recv_sproto_name is {}, recv_session is {}".format(recv_sproto_name, recv_session))
            if protoName:
                # 处理Recv不关心的协议包
                send_session = self.__name2session.get(protoName)
                while recv_session != send_session:
                    # self.LogDbg("send_session is {}, recv_session is {}， recv_sproto_name is {}".format(send_session, recv_session, recv_sproto_name))
                    # self.LogDbg("global_sync_pro_list is {}".format(self.global_sync_pro_list))
                    # self.LogDbg("global_sync_key_list is {}".format(self.global_sync_key_list))
                    if self.global_sync_pro_list:
                        if recv_sproto_name in self.global_sync_pro_list:
                            # self.LogDbg("Run in here 1")
                            if recv_sproto_name == "syncAddSceneObj":
                                owner_id = result.get("sceneObj").get("ownerId")
                                
                                # 测试怪物时输出用：
                                monster_x = result.get("x")
                                monster_y = result.get("y")
                                print("Recv中syncAddSceneObj monster_x = ", monster_x)
                                print("Recv中syncAddSceneObj monster_y = ", monster_y)
                                
                                if owner_id == self.uid:
                                    self.sync_data.update_sync_module_data(recv_sproto_name, result)
                            elif recv_sproto_name == "syncAddBattlePanelInfo":
                                # self.LogDbg("***** result is {}".format(result))
                                owner_id = result.get("battlePanelInfo").get("attackTroop").get(
                                    "playerUId")
                                attack_aid = result.get("battlePanelInfo").get("attackTroop").get(
                                    "aid")
                                battle_panel_type = result.get("battlePanelInfo").get("battlePanelType")
                                if owner_id != self.uid and attack_aid == self.aid and battle_panel_type == 1:
                                    self.sync_data.update_sync_module_data(recv_sproto_name, result)
                            else:
                                if not self.global_sync_key_list:
                                    # self.LogDbg("Run in here 2")
                                    # self.LogDbg("recv_sproto_name is {}, result is {}".format(recv_sproto_name, result))
                                    self.sync_data.update_sync_module_data(recv_sproto_name, result)
                                else:
                                    has_subdict = any(isinstance(value, dict) for value in result.values())
                                    if has_subdict:
                                        # self.LogDbg("Run in here 3")
                                        # self.LogDbg("result is {}".format(result))
                                        result_list = [{key: value} for key, value in result.items()]
                                        # self.LogDbg("result_list is  {}".format(result_list))
                                        for sub_result in result_list:
                                            sub_result_key = list(sub_result.keys())[0]
                                            # self.LogDbg("sub_result_key is {}".format(sub_result_key))
                                            if sub_result_key in self.global_sync_key_list:
                                                # self.LogDbg("Run in here 4")
                                                sub_dic_list = self.generate_sub_dicts(sub_result)
                                                # self.LogDbg("sub_dic_list 1 is {}".format(sub_dic_list))
                                                for result_info in sub_dic_list:
                                                    # if sub_result_key == "task":
                                                    #     result_info = self.create_custom_dict(result, 1)
                                                    has_removes_key = self.common_fun.check_key_existence(result_info, "removes")
                                                    if has_removes_key:
                                                        change_sproto_name = recv_sproto_name + "_removes"
                                                        self.sync_data.update_sync_module_data(change_sproto_name, result_info,
                                                                                               target_key=sub_result_key,
                                                                                               check_key="removes")
                                                    else:
                                                        self.sync_data.update_sync_module_data(recv_sproto_name, result_info,
                                                                                               target_key=sub_result_key)
                                    else:
                                        # self.LogDbg("***** Run in here 5")
                                        # self.LogDbg("sub_result_key is {}, global_sync_key_list is {}".format(
                                        #     sub_result_key, self.global_sync_key_list))
                                        self.sync_data.update_sync_module_data(recv_sproto_name, result)

                        else:
                            if sync_pro:
                                # self.LogDbg("sync_pro is {}, recv_sproto_name is {}".format(sync_pro, recv_sproto_name))
                                if not recv_sproto_name:
                                    self.LogDbg("*** Stop_user")
                                    # self.Stop_user()
                                if recv_sproto_name in sync_pro:
                                    # self.LogDbg("result is {}".format(result))
                                    if not sync_key:
                                        # 如果是syncAddSceneObj，则判断是否是自己的
                                        if recv_sproto_name == "syncAddSceneObj":
                                            owner_id = result.get("sceneObj").get("ownerId")
                                            if owner_id == self.uid:
                                                sync_recv = True
                                                self.sync_data.update_sync_module_data(recv_sproto_name, result)
                                        elif recv_sproto_name == "syncAddBattlePanelInfo":
                                            owner_id = result.get("battlePanelInfo").get("attackTroop").get(
                                                "playerUId")
                                            attack_aid = result.get("battlePanelInfo").get("attackTroop").get(
                                                "aid")
                                            if owner_id != self.uid and attack_aid != self.aid:
                                                sync_recv = True
                                                self.sync_data.update_sync_module_data(recv_sproto_name, result)

                                        else:
                                            sync_recv = True
                                            self.sync_data.update_sync_module_data(recv_sproto_name, result)
                                    else:
                                        if isinstance(sync_key, str):
                                            key_result = result.get(sync_key)
                                            if key_result:
                                                if recv_sproto_name == "syncAddSceneObj":
                                                    owner_id = result.get("result").get("sceneObj").get("ownerId")
                                                    if owner_id == self.uid:
                                                        sync_recv = True
                                                        self.sync_data.update_sync_module_data(recv_sproto_name, result)
                                                else:
                                                    sync_recv = True
                                                    self.sync_data.update_sync_module_data(recv_sproto_name, result)

                                        elif isinstance(sync_key, list):
                                            # 循环遍历 sync_key 列表
                                            for key in sync_key:
                                                key_result = result.get(key)
                                                if key_result:
                                                    # 如果是syncAddSceneObj，则判断是否是自己的
                                                    if recv_sproto_name == "syncAddSceneObj":
                                                        owner_id = result.get("result").get("sceneObj").get("ownerId")
                                                        if owner_id == self.uid:
                                                            sync_recv = True
                                                            self.sync_data.update_sync_module_data(recv_sproto_name, result)
                                                    else:
                                                        sync_recv = True
                                                        self.sync_data.update_sync_module_data(recv_sproto_name, result)


                    else:
                        if sync_pro and recv_sproto_name in sync_pro:
                            # self.LogDbg("result is {}".format(result))
                            if not sync_key:
                                sync_recv = True
                                self.sync_data.update_sync_module_data(recv_sproto_name, result)
                            else:
                                if isinstance(sync_key, str):
                                    key_result = result.get(sync_key)
                                    if key_result:
                                        sync_recv = True
                                        self.sync_data.update_sync_module_data(recv_sproto_name, result)
                                elif isinstance(sync_key, list):
                                    # 循环遍历 sync_key 列表
                                    for key in sync_key:
                                        key_result = result.get(key)
                                        if key_result:
                                            sync_recv = True
                                            self.sync_data.update_sync_module_data(recv_sproto_name, result)
                                # key_result = result.get(sync_key)
                                # if key_result:
                                #     sync_recv = True
                                #     self.sync_data.update_sync_module_data(recv_sproto_name, result)
                    send_session = self.__name2session.get(protoName)
                    recv_sproto_type, recv_sproto_name, recv_session, result, error_code = self.recvOne()
                    # self.LogDbg("Run in Recv while =====================")
                if send_session:
                    del self.__session2name[send_session]
                    del self.__name2session[protoName]
                    # self.LogDbg("send_session is {}, recv_session is {}".format(send_session, recv_session))
                self.LogDbg("recv_sproto_name is {}, result is {}".format(recv_sproto_name, result))
                print("Recv中recv_sproto_name is {}, result is {}".format(recv_sproto_name, result))
            else:
                protoName = recv_sproto_name

            # 服务端返回逻辑错误，errKill为True且错误号不在忽略列表  errKill and
            if error_code != 0:
                # self.LogDbg("error_code is {}".format(error_code))
                if error_code in [-1]:    # , 3, 2507, 27 , 1102
                    self.LogAuto("protoName {} error_code is {} Uid:{}".format(protoName, error_code, self.uid))
                    dingding_msg = {
                        "sprotoName": protoName,
                        "errorCode": error_code,
                        "uid": self.uid,
                    }
                    self.common_fun.send_dingding_msg(dingding_msg)
                    # self.Stop_user()
                elif error_code in []: #[1102, 1402, 1103, 1107, 502, 1108] 1108, 19, 27 2, 1401,  1402 1108, , 2
                    self.Stop_user()
                    # if self.uid == 100053:
                    #     self.Stop_user()
                    pass
                if ignoreErrs is None or \
                        error_code not in ignoreErrs:
                    pass
                    # self.Stop_user("Errcode is {}, protoName is {}".format(error_code, protoName))
                    # raise Exception('Client[{}] recv packet: {}, err[{}] not Err_None'
                    #                 .format(self, protoName, error_code))
            sproto_info = {
                "sproto_type": recv_sproto_type,
                "sproto_name": recv_sproto_name,
                "session": recv_session,
                "sync_recv": sync_recv
                }
            res_pkt = {
                "result": result,
                "err": error_code
            }
            print("Recv结尾，返回前数据 ", res_pkt)
            
            return res_pkt, sproto_info
        except Exception:
            raise

    def recvOne(self, game_sock=None):
        # self.LogDbg("Run in recvOne")
        if game_sock:
            sock = game_sock
            self.LogDbg("game_sock   有值")
        else:
            sock = self.gameSock
            self.LogDbg("game_sock    没有值")

        # recvex这个是手动添加到sock的一个属性，在com.py中
        # pktHeader是包含头部信息的二进制数据，以大端表示的 0x0800（代表 IP 协议）
        self.LogDbg("接受头部信息前")

        # 检查 socket 是否有效
        if sock is None:
            raise Exception('recvOne: socket is None')

        # 检查 socket 连接状态
        timeout = 10
        try:
            sock.getpeername()
            self.LogDbg('[recvOne] socket is connected')
        except Exception as e:
            self.LogDbg('[recvOne] socket connection check failed')

            # 设置超时以防止无限期等待
            sock.settimeout(timeout)

            # 添加异常处理
            try:
                pktHeader = sock.recvex(2)
            except sock.timeout:
                raise Exception('recvOne: timeout waiting for header')


        pktHeader = sock.recvex(2)
        self.LogDbg("接受头部信息后")

        # 许多协议（如TCP / IP中的IP和TCP报头）采用大端字节顺序进行传输，也就是当使用 '>H' 格式时，表示以大端（Big-endian）方式解析一个 16 位无符号整数（H 表示两个字节）
        pktSize, = struct.unpack('>H', pktHeader)           # 返回一个元组
        # self.LogDbg("1---------------msg sz:" + str(pktSize))
        pktMsg = sock.recvex(pktSize)
        pktMsg = sproto_unpack(pktMsg)          # 返回一个 Lua 表，其中包含了协议名称、标签（tag）、以及具体的 payload 数据
        # pktMsg = self.spClient.dispatch(pktMsg)
        # 将二进制数据转换为十六进制字符串
        # hex_str = ' '.join(['{:02X}'.format(ord(byte)) for byte in pktMsg])
        # print("{} hex_str is {}".format(self.uid, hex_str))
        # print(hex_str)

        pktSize = pktMsg.__len__()
        stPackage = self.get_s2c_st("package")
        head, szHead = sproto_decode(stPackage, pktMsg)
        # self.LogDbg("2----------------msg sz:" + str(pktSize))
        if "type" in head:
            head_type = head["type"]
            sp_type = int(head_type)
            # self.LogDbg("%%% head.type: is {}".format(sp_type))
            sproto_name, req, resp = self.get_s2c_req_resp(sp_type)
            # self.LogDbg("%%% sproto_name is {} req is {}, resp is {}".format(sproto_name, req, resp))
            szData = pktSize - szHead
            msgData = pktMsg[-szData:]
            msg = None
            try:
                msg = sproto_decode(req, msgData)
            except Exception as e:
                self.LogDbg("Sproto decoding error:{}".format(str(e)), log_lev="Error")

            # self.LogDbg('<<<<<<<<<<<<<<<<<<<< 1 Recv protoName is {} type is {} msg is {} type is {}'.format(sproto_name, sp_type, msg, type(msg)))
            request_dic = {}
            if msg is not None:
                request_dic["result"] = msg[0]
            else:
                request_dic["result"] = {}
            request_dic["sproto_name"] = sproto_name
            request_dic["sproto_type"] = sp_type

            # region 协议包统一派遣(unify dispatch)
            self.LogDbg('REQUEST <<<<<<<<<<<<<<<<<<<<Rec {}:{}'.format(sproto_name, request_dic))

            self.LogMsg('Client[{}] Recv {}:\n{}'.format(sproto_name, sp_type, json.dumps(
                request_dic, sort_keys=True, separators=(',', ': '), indent=4)))
            self.handle_push_message(sproto_name, request_dic)
            # self.sync_data.update_sync_module_data(sproto_name, request_dic)
            # if not TeddyPacketHandlerMgr.UnifyPreHandle(client=self, packet=request_dic):
            #     raise Exception('Client[{}] unify prehandle protoName[{}], msg {} return not True'.format(self, sproto_name, request_dic))
            return "REQUEST", sproto_name, None, request_dic["result"], 0
        else:
            session = head["session"]
            # self.LogDbg("***** __session is {}, session is {}".format(self.__session, session))
            resp = self.__session[session]
            szData = pktSize - szHead
            msgData = pktMsg[-szData:]
            errorCode = head["ud"]
            # self.LogAutoTest("session is {}".format(session))
            response_name = self.__session2name.get(session, "confirmNetMsg")
            if errorCode != 0:
                self.LogDbg("response_name {} Rec errorCode is {}".format(response_name, errorCode))
            # self.LogDbg("resp is {}".format(resp))
            self.__session[session] = None
            if session - 1 in self.__session:
                del self.__session[session -1]
            # self.LogDbg("In response update __session, session is {}, __session is {}".format(session, self.__session))
            if resp == True:
                rec_result = {}
                self.LogDbg('RESPONSE <<<<<<<<<<<<<<<<<<<<Recv [{}:{}],  result is {}'.format(session, response_name,
                                                                                              rec_result))
                # self.LogDbg('Recv [{}:{}]:\n{}'.format(session, response_name, rec_result))
                # self.LogMsg('Recv [{}:{}]:\n{}'.format(session, response_name, rec_result))
                return "RESPONSE", response_name, session, rec_result, errorCode
            else:
                result = sproto_decode(resp, msgData)
                result = result[0]
                print("recv中解码后result = ", result)
                response_name = self.__session2name.get(session, "confirmNetMsg")
                # 调试
                # if session == 1:
                #     response_name = "reqlogin"
                # elif session == 2:
                #     response_name = "reqAuth"
                # self.LogDbg('Decode result is {}, type is {}'.format(result, type(result)))
                rec_result = {
                    "result": json.dumps(result),
                    "err": errorCode
                }
                self.LogDbg('RESPONSE <<<<<<<<<<<<<<<<<<<<Recv [{}:{}],  result is {}'.format(session, response_name, json.dumps(result)))
                self.LogDbg('Recv [{}:{}]:\n{}'.format(session, response_name, json.dumps(
                    rec_result, sort_keys=True, separators=(',', ': '), indent=4)))

                # self.LogDbg(("rec_result is {}, type is {}".format(rec_result, type(rec_result))))
                temp_json = json.dumps(rec_result, sort_keys=True, separators=(',', ': '), indent=4)
                # self.LogDbg("temp_json is {}, type is {}".format(temp_json, type(temp_json)))

                # if not result:
                #     self.Stop_user()

                self.LogMsg('Recv [{}:{}]:\n{}'.format(session, response_name, json.dumps(
                    rec_result, sort_keys=True, separators=(',', ': '), indent=4)))

                # # region 错误统计
                # msgCmdDesc = '{}:{}'.format(response_name, msg['subcmd'])
                analyseResult = self.errAnalyses.get(response_name)

                if not analyseResult:
                    analyseResult = {}
                    if errorCode != 0:
                        self.errAnalyses[response_name] = analyseResult
                if errorCode != 0:
                    if errorCode not in analyseResult:
                        analyseResult[errorCode] = 1
                    else:
                        analyseResult[errorCode] += 1

                return "RESPONSE", response_name, session, result, errorCode

    def TryRecv(self, sprotoName=None, sync_key=None, ignoreErrs=None, is_recv_all=False):
        """
        尝试收取，跟Recv类似，只是不挂起机器人，如果没有收到包，将会返回None, 0
        """
        sync_recv = False
        target_pkt = {}
        target_sproto_info = {}
        if self.gameSock is None:
            raise Exception('Client not connected to the server, Recv failed')
        self.LogDbg("@@@ Run in TryRecv, sprotoName is {}, global_sync_pro_list is {}".format(sprotoName, self.global_sync_pro_list))
        try:
            rlist = [self.gameSock.fileno()]
            # self.LogDbg("Begin recv message in while ===================================")
            while True:
                ready_to_read, _, _ = select.select(rlist, [], [], 0)
                if not ready_to_read:
                    # 没有准备好进行读取，退出循环
                    self.LogDbg("No any message=========================================")
                    break
                recv_sproto_type, recv_sproto_name, recv_session, result, error_code = self.recvOne()
                sproto_info = {
                    "sproto_type": recv_sproto_type,
                    "sproto_name": recv_sproto_name,
                    "session": recv_session,
                    "sync_recv": sync_recv
                }
                res_pkt = {
                    "result": result,
                    "err": error_code
                }
                if self.uid == self.aow_config.get("CheckUid"):
                    self.sync_data.update_sync_module_data(recv_sproto_name, result)
                if self.global_sync_pro_list:
                    if recv_sproto_name in self.global_sync_pro_list:
                        # self.LogDbg("recv_sproto_name is {}".format(recv_sproto_name))
                        # self.LogDbg("global_sync_pro_list is {}".format(self.global_sync_pro_list))
                        # self.LogDbg("global_sync_key_list is {}".format(self.global_sync_key_list))
                        if not self.global_sync_key_list:
                            # self.LogDbg("Run TryRecv here 1")
                            self.sync_data.update_sync_module_data(recv_sproto_name, result)
                        else:
                            self.LogDbg("Run TryRecv here 2")
                            for target_key in self.global_sync_key_list:
                                key_result = result.get(target_key)
                                if key_result:
                                    has_removes_key = self.common_fun.check_key_existence(result, "removes")
                                    if has_removes_key:
                                        change_sproto_name = recv_sproto_name + "_removes"
                                        self.sync_data.update_sync_module_data(change_sproto_name, result,
                                                                               target_key=target_key,
                                                                               check_key="removes")
                                    else:
                                        self.sync_data.update_sync_module_data(recv_sproto_name, result,
                                                                               target_key=target_key)
                    elif sprotoName and recv_sproto_name in sprotoName:
                        if not sync_key:
                            sync_recv = True
                            target_pkt = res_pkt
                            target_sproto_info = sproto_info
                            # 有需要的时候进行数据同步
                            self.sync_data.update_sync_module_data(recv_sproto_name, result)
                            if not is_recv_all:
                                break
                        else:
                            if res_pkt.get("result").get(sync_key):
                                success_recv = True
                                target_pkt = res_pkt
                                target_sproto_info = sproto_info
                                # 有需要的时候进行数据同步
                                self.sync_data.update_sync_module_data(recv_sproto_name, result)
                                if not is_recv_all:
                                    break

                elif sprotoName and recv_sproto_name in sprotoName:
                    if not sync_key:
                        sync_recv = True
                        target_pkt = res_pkt
                        target_sproto_info = sproto_info
                        # 有需要的时候进行数据同步
                        self.sync_data.update_sync_module_data(recv_sproto_name, result)
                        if not is_recv_all:
                            break
                    else:
                        if res_pkt.get("result").get(sync_key):
                            success_recv = True
                            target_pkt = res_pkt
                            target_sproto_info = sproto_info
                            # 有需要的时候进行数据同步
                            self.sync_data.update_sync_module_data(recv_sproto_name, result)
                            if not is_recv_all:
                                break

                # self.LogDbg("In TryRecv recv_sproto_name is {}, result is {}".format(recv_sproto_name, result))
                # self.LogDbg("Run in TryRecv while ============ sync_recv is {}".format(sync_recv))

            return target_pkt, target_sproto_info
        except Exception as e:
            self.LogDbg("=====================In Recv Exception is {}".format(e), log_lev="Error")

    def RecvSyncInfo(self, sync_pro=None, sync_key=None, is_recv_all=False):
        """接收推送"""
        self.LogDbg("Run in RecvSyncInfo, sync_pro is {}".format(sync_pro))
        recv_time = 0
        success_recv = False
        target_pkt = {}
        target_sproto_info = {}
        if sync_pro:
            # 去掉循环获取推送
            # while not success_recv and recv_time <= 10:
            result = self.TryRecv(sprotoName=sync_pro, sync_key=sync_key, is_recv_all=is_recv_all)
            if result is not None:
                res_pkt, sproto_info = result
            # res_pkt, sproto_info = self.TryRecv(sprotoName=sync_pro)

                if sproto_info and sproto_info.get("sproto_name") == sync_pro:
                    if not sync_key:
                        success_recv = True
                        target_pkt = res_pkt
                        target_sproto_info = sproto_info
                        self.LogDbg("In RecvSyncInfo target %%% res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))

                    else:
                        if res_pkt.get("result").get(sync_key):
                            success_recv = True
                            target_pkt = res_pkt
                            target_sproto_info = sproto_info
                            self.LogDbg(
                                "In RecvSyncInfo target %%% res_pkt is {}, sproto_info is {}".format(res_pkt,
                                                                                                     sproto_info))
                    # while res_pkt:
                    #     self.LogDbg("In RecvSyncInfo res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
                    #     res_pkt, sproto_info = self.TryRecv()
                elif res_pkt:
                    while res_pkt:
                        self.LogDbg("In RecvSyncInfo res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
                        res_pkt, sproto_info = self.TryRecv()
                else:
                    recv_time += 1
                    if recv_time == 1:
                        time.sleep(1)
                self.LogDbg("In RecvSyncInfo res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
                self.LogDbg("In RecvSyncInfo recv_time is {}".format(recv_time))
        else:
            res_pkt, sproto_info = self.TryRecv()
            self.LogDbg("res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
            while res_pkt:
                self.LogDbg("res_pkt is {}, sproto_info is {}".format(res_pkt, sproto_info))
                res_pkt, sproto_info = self.TryRecv()
        return success_recv, target_pkt, target_sproto_info

    def handle_push_message(self, sproto_name, request_dic):
        # 在这里根据不同的 sproto_name 更新相应的模块
        if sproto_name == "syncLoginData":
            # self.update_sync_login_data(request_dic)
            self.sync_data.update_sync_module_data(sproto_name, request_dic.get("result"))
        elif sproto_name == "syncAllianceLoginData":
            base_info = request_dic.get("result").get("allianceBasis").get("base")
            if base_info:
                self.sync_data.update_sync_module_data(sproto_name, request_dic.get("result"))
        elif sproto_name == "syncPlayerInfo":
            cross_war = request_dic.get("result").get("crossWarData")
            if cross_war:
                self.sync_data.update_sync_module_data(sproto_name, request_dic.get("result"))
                self.LogDbg("Run in crossWarData")
        # 添加更多的处理逻辑
        # 先不处理
        # elif sproto_name == "syncLoginDataFinish":
        #     self.update_sync_login_data(request_dic)

    def set_session_name(self, session, protoName):
        self.__session2name[session] = protoName
        self.__name2session[protoName] = session

    def update_sync_login_data(self, login_data):
        # 更新 syncLoginData 相关的模块
        # self.LogDbg("Rec data is {}".format(login_data))
        # self.sync_data.player_all_module_info = login_data.get("result")
        self.LogDbg("player_all_module_info is {}".format(self.sync_data.player_all_module_info))

        self.sync_data.init_lord_info()
        # 更新初始信息
        self.sync_data.get_module_login_info()

    def generate_sub_dicts(self, result_dic):
        sub_dic_list = []
        for key, value in result_dic.items():
            if isinstance(value, dict) and len(value) > 1:
                for sub_key, sub_value in value.items():
                    if sub_value:
                        sub_dic = {key: {sub_key: sub_value}}
                        sub_dic_list.append(sub_dic)
            else:
                if value:
                    sub_dic = {key: value}
                    sub_dic_list.append(sub_dic)
        return sub_dic_list

    def modifierMsg(self,*args):
        return {
            key: value
            for key, value in locals()['args'][0].items()
            if value != None and key not in ["pkt", "self"] # 不能if value 否则 =0 的情况会被过滤
        }

    def _CleanupRes(self):
        if self.gameSock:
            with contextlib.suppress(Exception):
                self.gameSock.close()
            self.gameSock = None

    def LogDbg(self, msg, log_lev="Info"):
        """获取到调用函数的名字"""
        caller_frame = inspect.currentframe().f_back
        caller_func_name = caller_frame.f_code.co_name
        log_uid = self.aow_config.get("LogUid")
        log_message = "[uid:{}:{}][{}] {}".format(self.uid, self.user_lt_id, caller_func_name, msg)
        # self.log_dbg.info(log_message)
        if self.log_lev == "One":
            log_uid = self.aow_config.get("LogUid")
            # if self.uid == log_uid: # and caller_func_name in ["Send", "Recv", "recvOne"]
            if log_uid:
                if self.uid == log_uid:
                    self.log_auto.info(log_message)
            else:
                if self.client_id == 1:
                    self.log_auto.info(log_message)
        elif self.log_lev == "Info":
            self.log_dbg.info(log_message)
        elif self.log_lev == "Error":
            pass
        # elif self.log_lev == "auto":
        #     pass
            # self.log_dbg.info(log_message)
        # self.log_auto.info(log_message)
        # self.log_dbg.info("[uid:{}] {}".format(self.uid, msg))

    def LogMsg(self, msg):
        caller_frame = inspect.currentframe().f_back
        caller_func_name = caller_frame.f_code.co_name
        log_message = "[uid:{}:{}][{}] {}".format(self.uid, self.user_lt_id, caller_func_name, msg)
        # if self.log_lev == "Info":
        #     self.log_msg.info(log_message)

    def LogAuto(self, msg):
        caller_frame = inspect.currentframe().f_back
        caller_func_name = caller_frame.f_code.co_name
        log_message = "[uid:{}:{}][{}] {}".format(self.uid, self.user_lt_id, caller_func_name, msg)
        self.log_auto.info(log_message)
        self.log_dbg.info(log_message)

    def LogRobot(self, msg):
        caller_frame = inspect.currentframe().f_back
        # caller_func_name = caller_frame.f_code.co_name
        # log_message = "{}".format(self.uid, self.user_lt_id, caller_func_name, msg)
        self.log_robot.info(msg)

    def Stop_user(self, reason="None"):
        self.LogDbg("Stop user reason:{}".format(reason))
        self.locust_client.stop_user()

        # self._CleanupRes()
        # self.gameSock.close()
        # self.gameSock = None

    def getLoginInit(self):
        """
        初始化获取玩家各个模块信息
        """
        self.sync_data.init_lord_info()
        # 更新初始信息
        self.sync_data.get_module_login_info()
        self.LogDbg("Run in getLoginInit")
        self.sync_data.set_login_global_sync()
        # self.scene_task.setAoiPos(self.castle_x, self.castle_y)
        time.sleep(2)
        self.sync_data.get_base_troop_info()
        self.sync_data.del_login_global_sync()


        # 启用垃圾回收
        gc.enable()
        # # 追踪对象的引用
        # gc.set_debug(gc.DEBUG_LEAK)


    @classmethod
    def GlobalLock(cls):
        cls._clientsLock.acquire()

    @classmethod
    def GlobalUnlock(cls):
        cls._clientsLock.release()
    _maxClientId = 0
    _clientsLock = Semaphore(1)
    _logoutClient = 0

    def initialize_loggers(self):
        projectPath = Path(__file__).absolute().parent.parent.parent
        log_directory = projectPath / "logs"
        robot_directory = projectPath / "robots"
        log_time = time.strftime("%m-%d")  # 生成月-日的时间字符串，如：10-25

        all_log_file_path = os.path.join(log_directory, f"all_log_{log_time}.log")
        msg_log_file_path = os.path.join(log_directory, f"msg_log_{log_time}.log")
        auto_log_file_path = os.path.join(log_directory, f"auto_log_{log_time}.log")
        robot_log_file_path = os.path.join(robot_directory, f"robot_{log_time}.txt")

        global global_dbg_logger
        global global_msg_logger
        global global_auto_logger
        global global_robot_logger
        # 仅当机器人ID为1时实例化日志记录器
        if self.client_id == 1:
            global_dbg_logger = CommonLogger(filename=all_log_file_path, level="debug").logger
            global_msg_logger = CommonLogger(filename=msg_log_file_path, level="info").logger
            global_auto_logger = CommonLogger(filename=auto_log_file_path, level="debug").logger
            global_robot_logger = CommonLogger(filename=robot_log_file_path, level="debug").logger
        else:
            while not global_dbg_logger:
                time.sleep(1)
        self.log_dbg = global_dbg_logger
        self.log_msg = global_msg_logger
        self.log_auto = global_auto_logger
        self.log_robot = global_robot_logger

    def create_custom_dict(self, task_info, task_type):
        new_dict = {}
        new_dict['task'] = {task_type: {'task': {}}}
        new_dict['task'][task_type] = task_info
        self.LogDbg("new_task_info is {}".format(new_dict))
        return new_dict

        # self.LogDbg("task_info is {}".format(task_info))
        # new_task_info = {}
        # for key, value in task_info.items():
        #     new_task_info[key] = {
        #         task_type: {
        #             "task": {key: value}
        #         }
        #     }

        # return new_task_info
from .aow_client import AowClient

def singleton(cls):
  instances = {}
  def _singleton(*args,**kwargs):
    if cls not in instances:
      instances[cls] = cls(*args,**kwargs)
    return instances[cls]
  return _singleton



