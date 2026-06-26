import sys
import os
import unittest

# 将项目根目录添加到 sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
# 获取当前文件所在的目录
current_directory = os.path.dirname(os.path.abspath(__file__))

# 添加项目根目录到 sys.path
project_root = os.path.dirname(current_directory)
sys.path.append(project_root)
sys.path.append(os.path.join(project_root, 'modules'))
sys.path.append(os.path.join(project_root, 'commonUtils'))

from modules.sprotoClient import Tcp
from localData.errDef import GameErrIds

class MockEnvironment:
    """模拟 Locust 的 environment"""
    def __init__(self):
        self.runner = None  # 模拟 runner
        self.stats = None    # 模拟 stats
        self.events = None  # 模拟 events

class TestArenaInterface(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """类级别的初始化，整个测试类只运行一次"""
        cls.environment = MockEnvironment()  # 模拟 environment
        cls.client = Tcp(cls.environment)   # 实例化 Tcp 客户端
        cls.client.client_id = 1            # 设置客户端 ID
        cls.client.initialize_loggers()     # 初始化日志记录器
        cls.client.login.autoLogin()        # 自动登录
        cls.client.getLoginInit()           # 获取登录初始化数据
        cls.client.cheat_task.upAllTech()   # 升级科技
        cls.client.cheat_task.add_army_item()  # 添加军队道具
        cls.client.cheat_task.add_hero_item()  # 添加英雄道具
        cls.client.cheat_task.addAssets(370005, 90000)  # 添加资源
        cls.client.LogDbg("Client initialized and logged in.")

    def setUp(self):
        """测试用例级别的初始化，每个测试用例运行前都会执行"""
        print("setUp method is running!")  # 打印调试信息
        if hasattr(self.client, 'LogDbg'):
            self.client.LogDbg("Setting up test case.")
        else:
            print("LogDbg method is not available!")

    def tearDown(self):
        """测试用例级别的清理，每个测试用例运行后都会执行"""
        self.client.LogDbg("Tearing down test case.")

    def test_reqArenaOpponents_normal(self):
        """测试正常获取对手列表"""
        target_uid = self.client.arena_task.reqArenaOpponents()
        self.assertNotEqual(target_uid, -1, "获取对手列表失败")

    def test_reqArenaChanllenge_normal(self):
        """测试正常发起竞技场挑战"""
        target_uid = self.client.arena_task.reqArenaOpponents()
        res_pkt = self.client.arena_task.reqArenaChanllenge(target_uid)
        self.assertEqual(res_pkt.get("err"), GameErrIds.SUCCESS, "发起挑战失败")

    @classmethod
    def tearDownClass(cls):
        """类级别的清理，整个测试类运行结束后执行"""
        cls.client.LogDbg("Cleaning up after tests.")
        del cls.client

if __name__ == "__main__":
    unittest.main()