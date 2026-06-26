#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
   Info:
       - File: com.py
'''
import random
import sys
import os
import json
import time
import uuid
from gevent import socket as gsocket
import socket
# 现在你可以导入你的自定义模块了
from aow_test_config import AOWTestConfig
from locust import events

# 获取当前脚本所在的目录
current_directory = os.path.dirname(os.path.abspath(__file__))

# 获取当前脚本所在目录的上级再上级目录
parent_parent_directory = os.path.abspath(os.path.join(current_directory, os.pardir, os.pardir))
# 相对于上级再上级目录的子目录，这里假设 aow_test_config.py 位于子目录 PRJ_aow 中
custom_module_path = os.path.join(parent_parent_directory)
user_file_path = os.path.join(custom_module_path, 'robots')

# 如果目录路径不在 sys.path 中，就将它添加进去
if custom_module_path not in sys.path:
    sys.path.append(custom_module_path)

from gevent._semaphore import Semaphore

all_locusts_spawned = Semaphore()
all_locusts_spawned.acquire()


def get_loging_user(user_count, **kwargs):
    all_locusts_spawned.release()
    LoginCom.login_user_count = user_count


events.spawning_complete.add_listener(get_loging_user)
login_cfg = None

# 检查socket.socket是否有recvex属性（即self.recvex）
if not hasattr(socket.socket, 'recvex'):
    def _gsocket_recvex(self, bufsize, flags=0):
        print("这里走到socket.recvex里了")
        print("bufsize数据：", bufsize)
        received = self.recv(bufsize, flags)

        print("有成功接收到数据： 以及数据长度： ", received, len(received))
        if not received:
            raise Exception('socket [{}] has been closed from the other end'.format(self))
        while len(received) != bufsize:
            partmsg = self.recv(bufsize - len(received), flags)
            if not partmsg:
                raise Exception('socket [{}] has been closed from the other end'.format(self))
            received += partmsg

        return received
    socket.socket.recvex = _gsocket_recvex
    gsocket.socket.recvex = _gsocket_recvex

class LoginCom():
    login_user_count = 0

    def __init__(self, client):
        self.client = client
        self.client.handshakeSize = self.client.handshakeTime = 0
        self.client.loginSize = self.client.loginTime = 0
        self.client.gameSize = self.client.gameTime = 0
        self.client.initSize = self.client.initTime = 0
        
        client.rename_id = ""

        # 读取配置
        self.client.aow_config = AOWTestConfig
        self.client.task_cfg = self.client.aow_config.get("TaskCfgs")
        self.client.log_lev = self.client.aow_config.get("LogLev")
        self.creat_new_role = self.client.aow_config.get("createNewRole")
        self.fixed_kid = self.client.aow_config.get("FixedKid")
        self.client.user_number = 0  # 机器人ID
        self._user = ""
        self._spec_user_idx = 0

    def _SplitHandshakeRet(self, msg):
        """内部切割函数

        Args:
               msg (str): msg

        Returns:
               res (tuple): code, cnt
        """
        code, cnt = msg.decode().split(' ', 1)
        return int(code), cnt

    def b2s(self, v):
        return str(v, encoding='utf8')

    def s2b(self, v):
        return bytes(v, encoding='utf8')

    # def loginServer(self,user=None,server=None):
    # 获取登录账号
    def get_self_user(self):
        global login_cfg
        if self.client.client_id == 1:
            login_cfg = self.client.task_cfg['LoginLSTaskSet']
            # 拼接路径，账号文件绝对路径位置
            user_file = os.path.join(custom_module_path, login_cfg['UserIdsFile'])
            if login_cfg['TestSpecUser']:
                # 在获取锁的情况下执行文件读取操作
                if os.path.exists(user_file):
                    with open(user_file, 'r') as f:
                        # readlines()方法会将文件的所有行读取为一个JSON字符串列表1。这种情况下，文件对象本身是可迭代的
                        # 接着，通过列表推导式[line.strip() for line in f.readlines()] 对每一行调用 strip() 方法，从而去除行首和行尾的空白字符。
                        lines = [line.strip() for line in f.readlines()]
                        # json.loads：将 JSON 字符串解析为 Python 对象
                        # 列表解析：通过 [user["userId"] for user in data if "userId" in user] 提取每个字典中的 userId 值。
                        # 条件： if "userId" in user 确保只有包含 userId 键的字典才会被处理（本处未使用，只是扩展下）
                        # lines[1:]：从索引1开始，到列表末尾
                        login_cfg['UserIds'] = [json.loads(userInfo)['user'] for userInfo in lines[1:]]

                        if not login_cfg['UserIds']:
                            self.client.LogDbg(
                                'Not found any userIds from UserId file:{}'.format(login_cfg['UserIdsFile']))
                            self.client.LogDbg('Change config <TaskCfgs:LoginLSTaskSet:TestSpecUser> to False')
                            login_cfg['TestSpecUser'] = False
                        else:
                            # 使用列表第一个账号
                            userIdsFileRcdTime = lines[0]
                            self.client.LogDbg('Load UserIds file from [{}], {}, User count:{}'.format(
                                login_cfg['UserIdsFile'], userIdsFileRcdTime, len(lines) - 1))

                # self.login_cfg = login_cfg
                # user = login_cfg['UserIds'][self._spec_user_idx - 1]
            else:
                # 当发现不需要登录指定玩家时，使用随机库生成一个id以便成功登录
                user = GUID.generate()
        else:
            # 当前账号id不是第一个账号id时
            while not login_cfg.get("UserIds"):
                self.client.LogDbg("login_cfg id is {}".format(login_cfg))
                if not login_cfg['TestSpecUser']:
                    break
                else:
                    time.sleep(1)
        if login_cfg['TestSpecUser']:
            self.client.LogDbg("Run here TestSpecUser")
            # 玩家账号总数
            user_ids_count = len(login_cfg['UserIds'])
            if user_ids_count < self.client.client_id:
                self.client.LogDbg('Config UserIds count[{}] < my clientId'.format(user_ids_count))

            # 例如当前客户端id为2，账号总数为10，那么2%10的值为2，则为第二个账号
            self._spec_user_idx = self.client.client_id % user_ids_count
            self.client.LogDbg('_spec_user_idx is {}'.format(self._spec_user_idx))
            # 例如当前为第二个账号，那么列表中的[2-1]，则为第二个账号（因为列表的第一个元素是第[0]个）
            user = login_cfg['UserIds'][self._spec_user_idx - 1]
        else:
            self.client.LogDbg("Run here GUID.generate")
            user = GUID.generate()
        # # if login_cfg['TestSpecUser']:
        #     # 存储读取的login_cfg到类属性
        #     # self._shared_login_cfg = login_cfg
        #     #
        #     user_ids_count = len(self._shared_login_cfg['UserIds'])
        #     if user_ids_count < self.client.client_id:
        #         self.client.LogDbg('Config UserIds count[{}] < my clientId'.format(user_ids_count))
        #     self._spec_user_idx = self.client.client_id % user_ids_count
        #     self.client.LogDbg('_spec_user_idx is {}'.format(self._spec_user_idx))
        #     user = self._shared_login_cfg['UserIds'][self._spec_user_idx - 1]
        # else:
        #     user = GUID.generate()
        return user

    def loginServer(self):
        # sourcery skip: raise-specific-error
        """登录登录服

        Args:
               user (str): 龙腾ID
               server (str): 需要登陆的服务器

        Returns:
               res (dict): res

        """
        # 打开连接
        # self.client.LogDbg("{} loginServer".format(self.client.user_lt_id))
        client = self.client
        server_host = self.client.aow_config.get("LoginHost")
        # 实现运行过程中账号的切换
        # 运行时，第一个账号跑到此处，龙腾id默认为空
        if self.client.user_lt_id:
            user = self.client.user_lt_id
            self._user = user
        # 从账号文件中获取当前使用的登录账号
        user = self.get_self_user()
        self.client.LogDbg("user is {}".format(user))
        
        client.rename_id = user
        
        self._user = user
        # 将登陆账号赋给龙腾id用于登录
        self.client.user_lt_id = user
        # 创建一个基于AF_INET和SOCK_STREAM的套接字对象通常用于实现TCP通信
        # AF_INET表示使用IPv4地址族1，而SOCK_STREAM表示创建的是面向连接的流式套接字（TCP协议）2。这种类型的套接字提供可靠的、有序的数据传输，并且需要在通信之前建立连接
        self._loginSock = gsocket.socket(gsocket.AF_INET, gsocket.SOCK_STREAM)
        # 连接到远程服务器：server_host：服务器地址和端口号
        self._loginSock.connect(server_host)
        # 此处没有设置超时时间，客户端连接请求会被迫等待很长时间。为了解决这个问题，可以设置连接超时时间
        # sock.settimeout(5)

        # pktSessionId的作用
        # ·会话标识：pktSessionId用于唯一标识一次通信会话。当多个客户端同时连接到服务器时，服务器可以通过pktSessionId来区分不同的会话。
        # ·数据包匹配：在复杂的通信场景中，发送方和接收方可能会通过pktSessionId来匹配数据包，确保接收到的数据属于正确的会话。
        # ·状态跟踪：服务器端可以利用pktSessionId跟踪每个会话的状态(如是否处于活动状态、是否有未完成的请求等）。
        session = client.pktSessionId               # 第一次默认是1
        client.pktSessionId += 1                    # 当这个id用过后，给下一个用时需要加1做区分

        self.client.LogDbg("server_host is {}".format(server_host))
        # 区分ip地址和端口号
        server_str = server_host[0]
        server_port = server_host[1]
        if server_str == "10.0.0.142" and server_port == 8011:
            sdk_token = "skip"
        elif server_str == "10.0.0.142" and server_port == 8001:
            sdk_token = "skip"
        elif server_str == "170.106.104.31" and server_port == 8001:
            sdk_token = "skip"
        else:
            sdk_token = ""
        msgName = "reqlogin"

        # 判断是否随机创建账号和王国
        if self.creat_new_role:
            if self.fixed_kid:
                server_id = self.fixed_kid
            else:
                # 如果没有指定王国，则随机从已有王国中随机一个
                server_id = random.randint(1, 4)
            create_new = True
        else:
            server_id = 1
            create_new = False

        # 这里没理解为啥不直接将最新赋值确认后的self.client.user_lt_id（龙腾id）
        msg = {
            "account": user,
            "sdkToken": sdk_token,
            "serverId": server_id,
            "createNewRole": create_new
        }
        if not self.creat_new_role:
            # 使用del 语句可以从一个列表中根据索引来删除一个元素
            del msg["serverId"]
            del msg["createNewRole"]
        self.client.LogDbg("***** msg is {} msgName is {}".format(msg, msgName))


        packedMsg = self.client.packNetMsg(session, msgName, msg)
        self.client.LogDbg("****** packNetMsg reqlogin*** session is {} msgName is {} msg is {}".format(session, msgName, msg))
        self._loginSock.send(packedMsg)
        self.client.LogDbg("call recvOne 1,已发送,packedMsg is{}".format(packedMsg))
        # 设置session
        self.client.set_session_name(session, msgName)
        self.client.LogDbg("****已设置session is {} msgName is {}".format(session, msgName))

        sprotoType, protoName, recv_session, msgResLogin, errorCode = self.client.recvOne(self._loginSock)
        while sprotoType != "RESPONSE" or protoName != msgName:
            # self.client.LogDbg("call recvOne 2")
            sprotoType, protoName, recv_session, msgResLogin, errorCode = self.client.recvOne(self._loginSock)

        # 将返回结果转为json格式便于日志打印
        msg_res_json = json.dumps(msgResLogin)


        self.client.LogDbg("msgResLogin is {}".format(msg_res_json))
        sucess = msgResLogin["sucess"]
        # self.client.LogDbg("sucess is {}".format(str(sucess)))
        if sucess == True:
            self.client.LogDbg("Login success")
            self.client.account_task.common_login_sync()
            gatewayHost = msgResLogin["gatewayHost"]
            gatewayPort = msgResLogin["gatewayPort"]
            gameToken = msgResLogin["gameToken"]
            uid = msgResLogin["uid"]
            self.client.user_info["gatewayHost"] = gatewayHost
            self.client.user_info["gatewayPort"] = gatewayPort
            self.client.user_info["gameToken"] = gameToken
            self.client.user_info["uid"] = uid
            self.client.uid = uid
            # self.client.LogDbg("gatewayHost is {}, gatewayPort is {}, gameToken is {}, uid is{}".format(gatewayHost,gatewayPort, gameToken, uid ))
            # self.client.LogDbg("self.client.Uid is {}".format(self.client.uid))
            self._loginSock.close()
            self.auth(gatewayHost, gatewayPort, uid, gameToken)
            # 启动定时心跳
            self.client.heart_task.confirmNetMsg()
            # 等待所有用户登录
            if self.client.task_cfg.get("LoginCom").get("WaitAllClient"):
                self.client.LogDbg("Run is WaitAllClient")
                sleep_times = 0
                while LoginCom.login_user_count == 0 and sleep_times < 3:
                    time.sleep(1)
                    if LoginCom.login_user_count == 0:
                        sleep_times += 1

                    # self.client.LogDbg("login_user_count is {}".format(LoginCom.login_user_count))
                    # self.client.LogDbg("sleep_times is {}".format(sleep_times))
                # self.client.LogDbg("login_user_count is {}".format(LoginCom.login_user_count))

                if LoginCom.login_user_count == 0:
                    self.client.max_client = 1
                else:
                    self.client.max_client = LoginCom.login_user_count
                self.client.LogDbg("max_client is {}".format(self.client.max_client))
            self.client.LogDbg("Run is WaitAllClient  login_user_count is {}".format(LoginCom.login_user_count))

        else:
            self.client.LogDbg("{} login failed".format(self.client.user_lt_id))
            dingding_msg = {
                "sprotoName": protoName,
                "uid": self.uid,
            }
            self.common_fun.send_dingding_msg(dingding_msg)
            self.client.Stop_user()

    def auth(self, gatewayHost, gatewayPort, uid, gameToken):  # sourcery skip: raise-specific-error
        """登录游戏服

        Returns:
               res (dict): res
        """
        """
        执行跟GameServer握手
        握手包：2bytes len + 内容
        """
        # 连接到GameServer
        # self.client.LogDbg("{} loginGameServer".format(self.client.user_lt_id))
        # self.client.LogDbg("gatewayHost is {}, gatewayPort is {}".format(gatewayHost, gatewayPort))
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((gatewayHost, gatewayPort))
        client = self.client
        session = client.pktSessionId
        client.pktSessionId += 1
        # self.client.LogDbg("before reqAuth session is {}".format(session))
        msgName = "reqAuth"
        msg = {
            "uid": uid,
            "gameToken": gameToken,
        }
        packedMsg = self.client.packNetMsg(session, msgName, msg)
        client_socket.send(packedMsg)
        # 设置session
        self.client.set_session_name(session, msgName)
        client.gameSock = client_socket
        sprotoType, protoName, recv_session, result, errorCode = self.client.recvOne(client_socket)
        while sprotoType != "RESPONSE" or protoName != msgName:
            sproto_type = self.client.get_s2c_name_or_type(protoName)
            result_dic = {}
            result_dic["sproto_name"] = protoName
            result_dic["sproto_type"] = sproto_type
            result_dic["result"] = result
            sprotoType, protoName, recv_session, result, errorCode = self.client.recvOne(client_socket)
        if errorCode != 0:
            self.client.LogDbg(
                "sprotoType is {}, protoName is {}, result is {}, errorCode is {}".format(sprotoType, protoName, result,
                                                                                          errorCode))
        if errorCode != 0:
            self.client.LogAuto(
                'Failed to handshake with GameServer,errorCode is {}, result:{}, '.format(errorCode, result))
        #     client.Kill()
        else:
            self.client.LogDbg('Handshake with GameServer success')
            self.client.heart_task.switchBackground(is_back=True)
        # 主动关闭链接
        # self.client.LogDbg("close socket")
        # client_socket.close()

    def kickOut(self):
        msg = {
            "reason": 0
        }
        resPkt, pktSize = self.client.SendAndRecv(protoName='User_KickOut',
                                                  pkt=msg,
                                                  ignoreErrs=[]
                                                  )
        return resPkt, pktSize


class GUID(object):
    """ The GUID about operations encapsulation """

    @classmethod
    def generate(cls):
        # 生成随机UUID
        return str(uuid.uuid4())  # 使用 Python 内置库生成 UUID

    def __init__(self, value=None):
        if value is None:
            self.value = self.generate()
        else:
            self.value = value
