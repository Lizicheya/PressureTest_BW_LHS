import sys
import os
import pytest

# 项目路径配置（与原模板保持一致）
sys.path.append(os.path.abspath(os.path.dirname(__file__)))  # 添加当前目录到路径
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
current_directory = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_directory)
sys.path.append(project_root)
sys.path.append(os.path.join(project_root, 'modules'))
sys.path.append(os.path.join(project_root, 'commonUtils'))

from modules.sprotoClient import Tcp
from localData.errDef import GameErrIds
from alliance_transport_taskset import AllianceTransportTask  # 引入待测试的AllianceTransportTask类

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
    # 根据需要初始化联盟押镖相关的数据
    client.LogDbg("Client initialized and logged in.")
    
    yield client
    
    client.LogDbg("Cleaning up after tests.")
    del client

class TestAllianceTransportInterface:
    @pytest.fixture(autouse=True)
    def setup_teardown(self, client):
        """每个测试用例运行前后处理"""
        self.client = client
        self.alliance_transport_task = AllianceTransportTask(self.client)
        self.client.LogDbg("Setting up AllianceTransportInterface tests.")
        
        # 测试前可以进行必要的初始化操作，例如确保没有未完成的订单
        # 根据具体需求添加初始化逻辑
        
        yield
        
        # 测试后进行清理操作，例如取消所有未完成的订单
        # 根据具体需求添加清理逻辑
        self.client.LogDbg("Tearing down AllianceTransportInterface tests.")

    def test_reqTrainSimpleInfo_success(self):
        """验证请求押镖简略信息成功"""
        res = self.alliance_transport_task.reqTrainSimpleInfo(status=1)
        assert res.get("err") == GameErrIds.SUCCESS, "请求押镖简略信息失败"

    def test_reqTrainDetail_success(self):
        """验证请求列车详细信息成功"""
        # 先请求简略信息以获取一个有效的 trainId
        simple_info = self.alliance_transport_task.reqTrainSimpleInfo(status=1)
        train_id = simple_info.get("info")[0].get("trainId") if simple_info.get("info") else None
        
        if not train_id:
            pytest.skip("未找到有效的列车ID，无法进行列车详细信息请求")
        
        res = self.alliance_transport_task.reqTrainDetail(train_id=train_id)
        assert res.get("err") == GameErrIds.SUCCESS, "请求列车详细信息失败"

    def test_appointConductor_success(self):
        """验证任命车长成功"""
        # 先请求简略信息以获取一个有效的 trainId
        simple_info = self.alliance_transport_task.reqTrainSimpleInfo(status=1)
        train_id = simple_info.get("info")[0].get("trainId") if simple_info.get("info") else None
        
        if not train_id:
            pytest.skip("未找到有效的列车ID，无法进行任命车长请求")
        
        # 假设有一个有效的 uid，可以根据实际情况调整
        uid = 12345  # 替换为有效的玩家ID
        
        res = self.alliance_transport_task.appointConductor(train_id=train_id, uid=uid)
        assert res.get("err") == GameErrIds.SUCCESS, "任命车长失败"

    def test_appointGuard_success(self):
        """验证任命护卫成功"""
        # 先请求简略信息以获取一个有效的 trainId
        simple_info = self.alliance_transport_task.reqTrainSimpleInfo(status=1)
        train_id = simple_info.get("info")[0].get("trainId") if simple_info.get("info") else None
        
        if not train_id:
            pytest.skip("未找到有效的列车ID，无法进行任命护卫请求")
        
        # 假设有一个有效的 uid，可以根据实际情况调整
        uid = 12346  # 替换为有效的玩家ID
        
        res = self.alliance_transport_task.appointGuard(train_id=train_id, uid=uid)
        assert res.get("err") == GameErrIds.SUCCESS, "任命护卫失败"

    def test_bookTrip_success(self):
        """验证报名搭乘成功"""
        # 先请求简略信息以获取一个有效的 trainId
        simple_info = self.alliance_transport_task.reqTrainSimpleInfo(status=1)
        train_id = simple_info.get("info")[0].get("trainId") if simple_info.get("info") else None
        
        if not train_id:
            pytest.skip("未找到有效的列车ID，无法进行报名搭乘请求")
        
        # 假设有一个有效的车厢索引
        index = 1  # 替换为有效的车厢索引
        
        res = self.alliance_transport_task.bookTrip(train_id=train_id, index=index)
        assert res.get("err") == GameErrIds.SUCCESS, "报名搭乘失败"

    def test_reqBookingInfo_success(self):
        """验证请求报名列表成功"""
        # 先请求简略信息以获取一个有效的 trainId
        simple_info = self.alliance_transport_task.reqTrainSimpleInfo(status=1)
        train_id = simple_info.get("info")[0].get("trainId") if simple_info.get("info") else None
        
        if not train_id:
            pytest.skip("未找到有效的列车ID，无法进行请求报名列表请求")
        
        res = self.alliance_transport_task.reqBookingInfo(train_id=train_id)
        assert res.get("err") == GameErrIds.SUCCESS, "请求报名列表失败"

    def test_departure_success(self):
        """验证立即发车成功"""
        # 先请求简略信息以获取一个有效的 trainId
        simple_info = self.alliance_transport_task.reqTrainSimpleInfo(status=1)
        train_id = simple_info.get("info")[0].get("trainId") if simple_info.get("info") else None
        
        if not train_id:
            pytest.skip("未找到有效的列车ID，无法进行立即发车请求")
        
        res = self.alliance_transport_task.departure(train_id=train_id)
        assert res.get("err") == GameErrIds.SUCCESS, "立即发车失败"

    def test_refreshTrainQuality_success(self):
        """验证刷新列车品质成功"""
        # 先请求简略信息以获取一个有效的 trainId
        simple_info = self.alliance_transport_task.reqTrainSimpleInfo(status=1)
        train_id = simple_info.get("info")[0].get("trainId") if simple_info.get("info") else None
        
        if not train_id:
            pytest.skip("未找到有效的列车ID，无法进行刷新列车品质请求")
        
        res = self.alliance_transport_task.refreshTrainQuality(train_id=train_id)
        assert res.get("err") == GameErrIds.SUCCESS, "刷新列车品质失败"

    def test_reqPillageTrainsInfo_success(self):
        """验证请求抢夺列表成功"""
        res = self.alliance_transport_task.reqPillageTrainsInfo()
        assert res.get("err") == GameErrIds.SUCCESS, "请求抢夺列表失败"

    def test_reqTrainPillageDetail_success(self):
        """验证请求列车掠夺详细信息成功"""
        # 先请求抢夺列表以获取一个有效的 trainId 和 aid
        pillage_trains = self.alliance_transport_task.reqPillageTrainsInfo()
        if not pillage_trains.get("info"):
            pytest.skip("未找到有效的抢夺列车信息，无法进行列车掠夺详细信息请求")
        
        train_id = pillage_trains.get("info")[0].get("trainId")  # 示例获取第一个列车的ID
        aid = 12345  # 替换为有效的联盟ID
        
        res = self.alliance_transport_task.reqTrainPillageDetail(train_id=train_id, aid=aid)
        assert res.get("err") == GameErrIds.SUCCESS, "请求列车掠夺详细信息失败"

    def test_pillageTrain_success(self):
        """验证发起掠夺成功"""
        # 先请求抢夺列表以获取一个有效的 trainId 和 aid
        pillage_trains = self.alliance_transport_task.reqPillageTrainsInfo()
        if not pillage_trains.get("info"):
            pytest.skip("未找到有效的抢夺列车信息，无法进行发起掠夺请求")
        
        train_id = pillage_trains.get("info")[0].get("trainId")  # 示例获取第一个列车的ID
        aid = 12345  # 替换为有效的联盟ID
        
        res = self.alliance_transport_task.pillageTrain(train_id=train_id, aid=aid)
        assert res.get("err") == GameErrIds.SUCCESS, "发起掠夺失败"

    def test_reqPlayerPillageRecord_success(self):
        """验证请求掠夺记录成功"""
        res = self.alliance_transport_task.reqPlayerPillageRecord()
        assert res.get("err") == GameErrIds.SUCCESS, "请求掠夺记录失败"

    def test_reqRefreshPillageTrains_success(self):
        """验证刷新掠夺列车列表成功"""
        res = self.alliance_transport_task.reqRefreshPillageTrains()
        assert res.get("err") == GameErrIds.SUCCESS, "刷新掠夺列车列表失败"

    def test_ignore_specific_error(self):
        """验证忽略指定错误码的操作"""
        # 模拟一个会导致特定错误的状态（需要根据实际业务逻辑调整）
        # 此处仅演示错误忽略机制，实际参数需根据业务逻辑调整
        with pytest.raises(Exception):
            # 示例：尝试任命一个不存在的车长
            self.alliance_transport_task.appointConductor(train_id=99999, uid=88888)