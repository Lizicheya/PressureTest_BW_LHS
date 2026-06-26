#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
   Info:
       - File: comAow.py
'''

# import sys
# import os
# # 获取当前脚本所在的目录
# current_directory = os.path.dirname(os.path.abspath(__file__))
# # 获取当前脚本所在目录的上级再上级目录
# parent_parent_directory = os.path.abspath(os.path.join(current_directory, os.pardir, os.pardir))
# # 相对于上级再上级目录的子目录，这里假设 aow_test_config.py 位于子目录 PRJ_aow 中
# custom_module_path = os.path.join(parent_parent_directory, 'PRJ_aow')
#
# # 如果目录路径不在 sys.path 中，就将它添加进去
# if custom_module_path not in sys.path:
#     sys.path.append(custom_module_path)
#
# # 现在你可以导入你的自定义模块了
# from aow_test_config import AOWTestConfig

# from ../../.aow_test_config import AOWTestConfig
from .com import LoginCom

class LoginComAow(LoginCom):
    """AOW私有登陆类

    Attributes:
        LoginCom: 继承公共登陆类
    """
    def __init__(self, client):
        super(LoginComAow, self).__init__(client)

    def autoLogin(self):
        # self.client.aow_config = AOWTestConfig
        # self.client.client_info = self.client.aow_config['ClientInfo']
        # self.Config = AOWTestConfig
        # self.ClientInfo = self.Config['ClientInfo']
        self.client.LogDbg("启动AOW客户端")
        self.loginServer()

        # self.TryRecv()
        # self.loginGameServer()
        # self.getLoginInit()
        # self.client.getLoginInit()
        # asyncio.run(self.client.module_data.database_query())
