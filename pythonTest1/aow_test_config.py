# -*- coding: utf-8 -*-
"""
@file   aow_test_config.py
"""

AOWTestConfig = {
    # 登陆地址配置
    # "LoginHost": ("10.0.0.24", 8001),  # 压测服
    # "LoginHost": ("10.0.0.239", 8001),  # 压测服2
    # "LoginHost": ("10.0.0.142", 8001),  # 内网测试服
    # "LoginHost": ("10.0.0.142", 8001),  # 内网测试服
    # "LoginHost": ("10.0.0.142", 8014),  # 圣姬
    "LoginHost": ("10.0.0.142", 8007),      # 虎生服
    # "LoginHost": ("10.0.0.142", 8007),      # 学强服
    # "LoginHost": ("10.0.0.142", 8008),      # 尤嘉服
    # "LoginHost": ("10.0.0.142", 8003),      # 邵佳亮服
    # "LoginHost": ("10.0.3.19", 10002),  # 刚哥本地服
    # '192.168.10.93', 10002  # 测试服
    # "LoginHost": ("192.168.10.58", 10002),  # 服务端本机
    # "LoginHost": ("10.0.0.142", 8011),  # SDK测试
    # "LoginHost": ("10.0.0.142", 8012),  # 李杰服
    # "LoginHost": ("192.168.10.73", 10002),  # 流生服
    # "LoginHost": ("10.0.0.142", 8006),  # 江麟本地服
    # "LoginHost": ("192.168.10.187", 10002),  # 江麟本地服
    # "LoginHost": ("43.175.230.76", 8001),  # AOW外网
    # "LoginHost": ("170.106.104.31", 8001),  # AOW外网克隆

    # "WebHost": ("10.0.0.24", 9001),  # 压测服Web服务器  "http://10.0.0.24:9001/"
    # "WebHost": ("10.0.0.239", 9001),  # 压测服2Web服务器  "http://10.0.0.239:9001/"
    # "WebHost": ("10.0.0.142", 9001),  # 内网测试服
    # "WebHost": ("10.0.0.142", 9014),  # 圣姬Web服务器  "http://10.0.0.24:9001/"
    "WebHost": ("10.0.0.142", 9007),  # 虎生服Web服务器 "http://10.0.0.142:9009/"
    # "WebHost": ("10.0.0.142", 9007),  # 学强服Web服务器 "http://10.0.0.142:9007/"
    # "WebHost": ("10.0.0.142", 9008),  # 尤嘉服Web服务器 "http://10.0.0.142:9007/"
    # "WebHost": ("10.0.0.142", 9003),  # 邵佳亮服Web服务器 "http://10.0.0.142:9007/"
    # "WebHost": ("10.0.3.19", 9001),  # 刚哥本地Web服务器 "http://10.0.3.19:9001/"
    # "WebHost": ("10.0.0.142", 9011),  # SDK测试 "http://10.0.0.142:9011/"
    # "WebHost": ("10.0.0.142", 9012),  # 李杰服 "http://10.0.0.142:9012/"
    # "WebHost": ("192.168.10.73", 9001),  # 流生服 "http://10.0.0.142:9015/"
    # "WebHost": ("192.168.10.187", 9001),  # 江麟本地服 "http://10.0.0.142:9015/"
    # "WebHost": ("10.0.0.142", 9006),  # 江麟本地服 "http://10.0.0.142:9006/"
    # "WebHost": ("170.106.104.31", 9001),  # AOW外网克隆 "http://10.0.0.142:9015/"

    "phoneIp": "192.168.10.169",                        # 执行的手机IP 127.0.0.1  172.16.12.182
    "phonePort": 6666,                             # 端口
    "luaFileName": "snapshot1716369208.lua",      # 要调用的lua文件名

    # 各任务集配置, key为你的TaskSet名字, value为{}数据，在你的TaskSet中，直接self.cfg即可访问到此数据，不必再繁琐的取
    'createNewRole': False,     # 创建随机/指定王国
    "FixedKid": 1,          # 0默认，
    'TaskCfgs': {
        # region 登陆系统
        'LoginLSTaskSet': {
            'TestSpecUser': True,  # 是否登录指定玩家，如果是将不会创建角色product.txt
            # 'UserIdsFile': 'robots/ycf_test.txt',  # AOW压测服账号
            # 'UserIdsFile': 'robots/nwcs.txt',  # AOW压测服账号
            # 'UserIdsFile': 'robots/ycf_alliance.txt',  # AOW压测服账号
            # 'UserIdsFile': 'robots/ycf_protocol.txt',  # AOW压测服账号
            'UserIdsFile': 'robots/ycf_b.txt',  # AOW压测服账号
            # 'UserIdsFile': 'robots/ycf_all.txt',  # AOW压测服账号
            # 'UserIdsFile': 'robots/ycf_a.txt',  # AOW压测服账号
            # 'UserIdsFile': 'robots/product.txt',  # AOW压测服账号
            # 用户Id文件(在robots目录), 从第二行开始载入, 当TestSpecUser为True时,会将此文件载入到UserIds数组中
            'UserIds': [],  # 如果TestSpecUser为True，所有测试用例将随机或者顺序登陆此项中配置的UserIds进行登陆测试
            'RandomLogin': False,  # 是否随机登陆UserIds中的玩家，只有当TestSpecUser为True的时候有效，默认为False
        },

        # region 协议测试
        'ProtocolTaskSet': {
            'ProtocolModelFile': 'protocol_model-lhs.xlsx',  # 协议测试模板文件  protocol_model-wxq.xlsx  protocol_model.xlsx
            'ProtocolSheetName': '运行',  # 控制协议运行的sheet页
        },
        # endregion
        # 'AccountTaskSet': {
        #     'IsDefault': True,
        #     'UpBuildingInfo': [(100, 15)],  # 要升级的建筑信息 100,15表示城堡升级到15级
        #     'CreateNewAlliance': True,  # 是否创建新的联盟
        #     'CreateAllianceNumber': 1000,  # 创建新联盟的数量
        #     'JoinAllianceId':           # 加入指定王国的联盟ID , 231 , 232
        #                     {'1': [427],
        #                      }
        # },
        # endregion
        'AllianceTaskSet': {
            'CreateNewAlliance': True,  # 是否创建新的联盟
            'CreateAllianceNumber': 1,  # 创建新联盟的数量
            # 'JoinAllianceId':           # 加入指定王国的联盟ID , 231 , 232
            #                 {'1': [226, 230],
            #                  '2': [227, 231],
            #                  '3': [228, 232],
            #                  '4': [229, 233]}
        },
        # endregion
        'LoginCom': {
            'WaitAllClient': False  # 是否等待所有机器人登录
        },
        # endregion
    },

    # 测试客户端信息
    "ClientInfo": {
        "Platform": "Teddy",  # 平台
        "Version": "1.0.0",  # 平台版本
        "DeviceId": "XXXXXX",  # 设备Id, 不在此配置，在测试用例中动态生成
        "Channel": "TestChannel",  # 测试渠道
    },
    "LogLev": "One",  # 日志等级，为 Info 写所有日志，Error 就不行all_log, "One"只写单人日志 1
    "LogUid": 0,  # 当个日志的UId
    "CheckUid": 100005,  # 检测的UID
    "CheckList": ["syncAddSceneObj", "syncUpdateSceneObj", "syncRemoveSceneObj"],  # 检测的UID
    "ProductRole": "BigR",       # 正式线玩家角色 BigR MedR SmallR Common
    "IsReLogin": False,
}