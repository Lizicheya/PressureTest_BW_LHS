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
        self.client = Tcp(self.environment)
        self.client.client_id = self.user_index
        self.client.initialize_loggers()
        self.client.LogDbg("user_index is {}".format(self.user_index))
        self.client.login.autoLogin()
        self.client.getLoginInit()
        self.client.protocol_task.ProtocolInit()
        self.ProtocolSendAndRev()

    @tag('SendAndRecvMsg')
    @task(weight=1)
    def ProtocolSendAndRev(self):
        # self.client.protocol_task.SendAndRecvMsg()
        try:
            if self.is_run_proto_test:
                return
            self.client.LogDbg("Run in SendAndRecvMsg")
            self.client.LogDbg("client_id is {}".format(self.client.client_id))
            self.client.protocol_task.SendAndRecvMsg()

        except Exception as e:
            self.client.LogDbg("Exception SendAndRecvMsg e is {}".format(e))
            error_code = self.client.common_fun.get_error_code(e)
            events.request_failure.fire(request_type="SendAndRecvMsg", name='{}'.format("协议测试"),
                                        response_time=int(self.client.handshakeTime * 1000), exception="{}".format(error_code),
                                        response_length=self.client.handshakeSize)
            # self.client.Stop_user("SendAndRecvMsg Exception")
        else:
            events.request_success.fire(request_type="SendAndRecvMsg", name='{}'.format("协议测试"),
                                        response_time=int(self.client.handshakeTime * 1000),
                                        response_length=self.client.handshakeSize)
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
            events.request_failure.fire(request_type="ProtocolTestEnd", name='{}'.format("测试结束"),
                                        response_time=int(self.client.handshakeTime * 1000),
                                        exception="{}".format(error_code),
                                        response_length=self.client.handshakeSize)
        else:
            events.request_success.fire(request_type="ProtocolTestEnd", name='{}'.format("测试结束"),
                                        response_time=int(self.client.handshakeTime * 1000),
                                        response_length=self.client.handshakeSize)

        # while USER_COMPLETE_COUNTER != USER_ID_COUNTER:
        #     self.client.LogDbg("Wait other robot")
        #     self.client.LogDbg("max_client is {}".format(self.client.max_client))
        #     time.sleep(1)
        # self.client.Stop_user("Test End")


if __name__ == "__main__":
    # 单机调试时使用
    import os
    # filename = os.path.basename(sys.argv[0])
    # nowIP = "192.168.10.203"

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
