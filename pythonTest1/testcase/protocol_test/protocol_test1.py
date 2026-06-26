#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
   Info:
       - File: PRJ_aow/testcase/aotuRobot/auto_robot.py
       - Author: Hong anHui
'''

import sys
import os
import time

# FastHttpUser 是 Locust 中用于性能测试的一个类，继承自 User 类，并且支持通过 C 语言库（如 geventhttpclient）进行 HTTP 请求
from locust.contrib.fasthttp import FastHttpUser
from locust import task, between, tag, events, User, HttpUser
from gevent import monkey, spawn
import urllib3

# 将项目根目录添加到 sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

monkey.patch_all()
# # 禁用安全请求警告
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
from modules.client.sprotoClient import Tcp
import threading
import gc

from commonUtils.commonLogger import CommonLogger
from modules.cheat.cheat_task import CheatTask

# 定义全局计数器和锁
USER_ID_COUNTER = 0
USER_ID_COUNTER_LOCK = threading.Lock()

USER_COMPLETE_COUNTER = 0
USER_COMPLETE_COUNTER_LOCK = threading.Lock()

class ProtocolTest(FastHttpUser):
    """
    """
    host = 'http://127.0.0.1'
    wait_time = between(0.05, 0.1)

    def __init__(self, *args, **kwargs):
        super(ProtocolTest, self).__init__(*args, **kwargs)
        self.client = None
        self.user_index = 0

        self.is_run_proto_test = False    # 是否完成接口测试
        self.is_proto_end = False         # 接口测试结束

        global USER_ID_COUNTER
        with USER_ID_COUNTER_LOCK:
            USER_ID_COUNTER += 1
            self.user_index = USER_ID_COUNTER

        # 启用垃圾回收
        # gc.enable()
        # # 追踪对象的引用
        # gc.set_debug(gc.DEBUG_LEAK)

    def on_start(self):
        # environment 属性在 Locust 的用户类中是一个重要的上下文对象，它提供了对整个测试环境的访问
        # environment 属性是每个 Locust 用户类（包括 FastHttpUser 和 HttpUser）的一个实例变量。
        # 它存储了与当前运行的 Locust 测试相关的全局信息和配置（全局共享）。以下是 environment 属性的一些常见用途：
        # 事件钩子：可以通过 environment.events 注册自定义事件处理程序。
        # 统计信息：可以访问测试期间生成的统计数据。
        # 用户数据共享：可以在不同的用户实例之间共享数据。
        # 停止条件：可以控制测试的停止条件。
        self.client = Tcp(self.environment)
        # 客户端用户id
        self.client.client_id = self.user_index
        # 初始化日志记录器（logger），从sprotoClient文件的tcp类使用initialize_loggers方法
        self.client.initialize_loggers()
        # 输出调试信息到指定的日志目标（如文件或控制台）
        self.client.LogDbg("user_index is {}".format(self.user_index))
        # 从comAow文件的login类使用autoLogin方法进行登录登录服
        self.client.login.autoLogin()
        # 用于初始化登录相关的配置或状态，从sprotoClient文件的tcp类使用getLoginInit方法初始化玩家各模块信息
        self.client.getLoginInit()
        # 从sprotoClient文件定义的protocol_task去对应文件拿protocol_task中的ProtocolTaskSet（协议任务集，也就是excel的内容）
        self.client.protocol_task.ProtocolInit()
        self.ProtocolSendAndRev()
        
    '''
    下面的回调成功或失败的方法，需要重写，
    原因：在 Locust 2.19 中,events.request_success 和 events.request_failure 的使用方式发生了变化，
    这是由于 Locust 从 1.x 升级到 2.x 后对事件系统进行了重构。
    旧版本中通过 events.request_success.fire() 或 events.request_failure.fire() 直接触发事件的方式在新版本中已被弃用或移除，
    取而代之的是通过 request 上下文管理器来自动处理请求的成功与失败事件
    '''

    @tag('SendAndRecvMsg')
    @task(weight=1)
    def ProtocolSendAndRev(self):
        # self.client.protocol_task.SendAndRecvMsg()
        try:
            # 判断接口测试是否结束
            if self.is_run_proto_test:
                return
            self.client.LogDbg("Run in SendAndRecvMsg")
            self.client.LogDbg("client_id is {}".format(self.client.client_id))
            self.client.protocol_task.SendAndRecvMsg()

        except Exception as e:
            self.client.LogDbg("Exception SendAndRecvMsg e is {}".format(e))
            error_code = self.client.common_fun.get_error_code(e)
            if error_code:  # 发生异常
                events.request.fire(
                    request_type="SendAndRecvMsg", 
                    name="协议测试",
                    response_time=int(self.client.handshakeTime * 1000), 
                    response_length=self.client.handshakeSize,
                    exception=Exception("{}".format(error_code))
                )
        else:
            events.request.fire(
            request_type="SendAndRecvMsg", 
            name="协议测试",
            response_time=int(self.client.handshakeTime * 1000), 
            response_length=self.client.handshakeSize,
            exception=None
        )
        self.client.LogDbg("After ProtocolSendAndRev")
        self.is_run_proto_test = True
        self.ProtocolTestEnd()

    @tag('ProtocolTestEnd')
    @task(weight=1)
    def ProtocolTestEnd(self):
        if self.is_proto_end:
            return
        global USER_COMPLETE_COUNTER
        with USER_COMPLETE_COUNTER_LOCK:
            USER_COMPLETE_COUNTER += 1
        self.is_proto_end = True
        try:
            self.client.LogDbg("Run in ProtocolTestEnd")
            self.client.LogDbg("USER_COMPLETE_COUNTER is {}".format(USER_COMPLETE_COUNTER))
        except Exception as e:
            self.client.LogDbg("Exception SendAndRecvMsg e is {}".format(e))
            error_code = self.client.common_fun.get_error_code(e)
            if error_code:  # 发生异常
                events.request.fire(
                    request_type="SendAndRecvMsg", 
                    name="协议测试",
                    response_time=int(self.client.handshakeTime * 1000), 
                    response_length=self.client.handshakeSize,
                    exception=Exception("{}".format(error_code))
                )
        else:
            events.request.fire(
            request_type="SendAndRecvMsg", 
            name="协议测试",
            response_time=int(self.client.handshakeTime * 1000), 
            response_length=self.client.handshakeSize,
            exception=None
        )

        # while USER_COMPLETE_COUNTER != USER_ID_COUNTER:
        #     self.client.LogDbg("Wait other robot")
        #     self.client.LogDbg("max_client is {}".format(self.client.max_client))
        #     time.sleep(1)
        # self.client.Stop_user("Test End")
        
        """
        AI给的兼容 Locust 1.x 和 2.x解决方案
        """
# import time
# from locust import events

# # 原有代码修改为兼容版本
# try:
#     # Locust 2.x 版本使用统一的 events.request.fire()
#     if error_code:  # 发生异常
#         events.request.fire(
#             request_type="SendAndRecvMsg", 
#             name="协议测试",
#             response_time=int(self.client.handshakeTime * 1000), 
#             response_length=self.client.handshakeSize,
#             exception=Exception("{}".format(error_code))
#         )
#     else:  # 成功
#         events.request.fire(
#             request_type="SendAndRecvMsg", 
#             name="协议测试",
#             response_time=int(self.client.handshakeTime * 1000), 
#             response_length=self.client.handshakeSize,
#             exception=None
#         )
# except:
#     # Locust 1.x 版本回退到旧 API
#     if error_code:  # 发生异常
#         events.request_failure.fire(
#             request_type="SendAndRecvMsg", 
#             name="协议测试",
#             response_time=int(self.client.handshakeTime * 1000), 
#             exception="{}".format(error_code),
#             response_length=self.client.handshakeSize
#         )
#     else:  # 成功
#         events.request_success.fire(
#             request_type="SendAndRecvMsg", 
#             name="协议测试",
#             response_time=int(self.client.handshakeTime * 1000), 
#             response_length=self.client.handshakeSize
#         )

        


if __name__ == "__main__":
    # 单机调试时使用
    import os
    # filename = os.path.basename(sys.argv[0])
    # nowIP = "192.168.10.203"

    # 李虎生本地网络ip
    # nowIP = "192.168.37.102"

    nowIP = "127.0.1.1"
    # 获取当前脚本的绝对路径
    script_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
    filename = os.path.join(script_dir, os.path.basename(sys.argv[0]))
    # 单主模式
    cmd = f'locust  -f {filename} --web-port 8089 --web-host {nowIP}'
    print(cmd)
    # cmd = 'locust3  -f {} --web-port {} --web-host {} --tag login'.format(filename,
    #                                                          8090, nowIP)
    # #主从模式
    # #运行主机
    # cmd = 'locust3 --master -f {} --web-port {} --web-host {}'.format(filename,
    #                                                          8089, nowIP)
    # #在从机运行 此命令
    # cmd =  'locust3 -f {} --worker --master-host {} --master-bind-port 5557'.format(filename, nowIP)
    os.system(cmd)
