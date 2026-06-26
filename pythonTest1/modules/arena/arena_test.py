import sys
import os
import pytest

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

@pytest.fixture(scope='class')
def client():
    """测试客户端的 fixture"""
    environment = MockEnvironment()  # 模拟 environment
    client = Tcp(environment)   # 实例化 Tcp 客户端
    client.client_id = 1            # 设置客户端 ID
    client.initialize_loggers()     # 初始化日志记录器
    client.login.autoLogin()        # 自动登录
    client.getLoginInit()           # 获取登录初始化数据
    client.cheat_task.upAllTech()   # 升级科技
    client.cheat_task.add_army_item()  # 添加军队道具
    client.cheat_task.add_hero_item()  # 添加英雄道具
    client.cheat_task.addAssets(370005, 90000)  # 添加资源
    client.LogDbg("Client initialized and logged in.")
    
    yield client  # 返回客户端用于测试
    
    # 清理代码
    client.LogDbg("Cleaning up after tests.")
    del client

class TestArenaInterface:
    @pytest.fixture(autouse=True)
    def setup_teardown(self, client):
        """每个测试用例运行前都会执行"""
        self.client = client  # 将 client fixture 的返回值赋值给 self.client
        print("setup_method is running!")  # 打印调试信息
        if hasattr(self.client, 'LogDbg'):
            self.client.LogDbg("Setting up test case.")
        else:
            print("LogDbg method is not available!")
        
        yield  # 测试用例执行
        
        # 每个测试用例运行后都会执行
        self.client.LogDbg("Tearing down test case.")

    def test_reqArenaOpponents_normal(self):
        """测试正常获取对手列表"""
        target_uid = self.client.arena_task.reqArenaOpponents()
        assert target_uid != -1, "获取对手列表失败"

    def test_reqArenaChanllenge_normal(self):
        """测试正常发起竞技场挑战"""
        target_uid = self.client.arena_task.reqArenaOpponents()
        res_pkt = self.client.arena_task.reqArenaChanllenge(target_uid)
        assert res_pkt.get("err") == GameErrIds.SUCCESS, "发起挑战失败"