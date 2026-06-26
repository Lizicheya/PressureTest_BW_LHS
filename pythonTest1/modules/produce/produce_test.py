import sys
import os
import pytest

# 项目路径配置（与原模板保持一致）
import sys
sys.path.append(os.path.abspath(os.path.dirname(__file__)))  # 添加当前目录到路径
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
current_directory = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_directory)
sys.path.append(project_root)
sys.path.append(os.path.join(project_root, 'modules'))
sys.path.append(os.path.join(project_root, 'commonUtils'))

from modules.sprotoClient import Tcp
from localData.errDef import GameErrIds
from produce_task import ProduceTask  # 引入待测试的ProduceTask类

class MockEnvironment:
    """模拟 Locust 的 environment"""
    def __init__(self):
        self.runner = None
        self.stats = None
        self.events = None

@pytest.fixture(scope='class')
def client():
    """测试客户端的 fixture"""
    environment = MockEnvironment()
    client = Tcp(environment)
    client.client_id = 1
    client.initialize_loggers()
    client.login.autoLogin()
    client.getLoginInit()
    client.cheat_task.upAllTech()
    client.cheat_task.add_army_item()
    client.cheat_task.add_hero_item()
    client.cheat_task.addAssets(370005, 90000)
    client.LogDbg("Client initialized and logged in.")
    
    yield client
    
    client.LogDbg("Cleaning up after tests.")
    del client

class TestProduceInterface:
    @pytest.fixture(autouse=True)
    def setup_teardown(self, client):
        """每个测试用例运行前后处理"""
        self.client = client
        self.produce_task = ProduceTask(self.client)
        self.client.LogDbg("Setting up ProduceInterface tests.")
        
        # 测试前清空生产订单（假设建筑ID为默认1611）
        self.client.produce_task.cancelAllOrder(1611)
        
        yield
        
        # 测试后强制清空生产订单
        self.client.produce_task.cancelAllOrder(1611)
        self.client.LogDbg("Tearing down ProduceInterface tests.")

    def test_addProduceOrder_success(self):
        """验证添加生产订单成功"""
        res = self.produce_task.addProduceOrder()
        assert res.get("err") == GameErrIds.SUCCESS, "添加订单失败"

    def test_cancelProduceOrder_success(self):
        """验证取消未开始订单成功"""
        # 添加测试订单
        add_res = self.produce_task.addProduceOrder()
        order_id = add_res.get("orderId")
        
        # 执行取消
        cancel_res = self.produce_task.cancelProduceOrder(1611, order_id)
        assert cancel_res.get("err") == GameErrIds.SUCCESS, "取消订单失败"

    def test_collectProduce_success(self):
        """验证收集生产订单成功"""
        add_res = self.produce_task.addProduceOrder()
        order_id = add_res.get("orderId")
        
        collect_res = self.produce_task.collectProduce(1611, order_id)
        assert collect_res.get("err") == GameErrIds.SUCCESS, "收集订单失败"

    def test_unlockProduceSlot_success(self):
        """验证解锁生产槽位成功"""
        res = self.produce_task.unlockProduceSlot(1611)
        assert res.get("err") == GameErrIds.SUCCESS, "解锁槽位失败"

    def test_produceUpgradeArmy_success(self):
        """验证升级部队生产成功"""
        build_id = 1041
        num = 10
        oldArmyCfgId = 2300111
        res = self.produce_task.produceUpgradeArmy(build_id, oldArmyCfgId, num)  # 示例配置ID
        assert res.get("err") == GameErrIds.SUCCESS, "升级部队失败"

    # def test_cancelAllOrder_success(self):
    #     """验证批量取消订单成功"""
    #     # 添加多个订单（示例添加2个）
    #     add_res1 = self.produce_task.addProduceOrder()
    #     add_res2 = self.produce_task.addProduceOrder()
    #     order_ids = [add_res1.get("orderId"), add_res2.get("orderId")]
        
    #     # 批量取消
    #     cancel_res = self.produce_task.cancelAllOrder(1611)
    #     assert cancel_res.get("err") == GameErrIds.SUCCESS, "批量取消失败"
        
    #     # 验证订单状态（可根据实际需求扩展断言）
    #     for oid in order_ids:
    #         collect_res = self.produce_task.collectProduce(1611, oid)
    #         assert collect_res.get("err") in [GameErrIds.ORDER_NOT_EXIST, GameErrIds.SUCCESS],
    #             f"订单{oid}状态异常: {collect_res}"

    def test_produceOrder_status_ignore(self):
        """验证忽略指定错误码的订单操作"""
        # 模拟一个会导致NUM_NOT_ENOUGH的状态（需配置资源不足）
        # 此处仅演示错误忽略机制，实际参数需根据业务逻辑调整
        with pytest.raises(Exception):
            self.produce_task.addProduceOrder(1611, 2002, 10, 1)