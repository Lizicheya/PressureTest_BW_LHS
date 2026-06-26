import sys
import os
import pytest

# 项目路径配置（与原模板保持一致）
sys.path.append(os.path.abspath(os.path.dirname(__file__)))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
current_directory = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_directory)
sys.path.append(project_root)
sys.path.append(os.path.join(project_root, 'modules'))
sys.path.append(os.path.join(project_root, 'commonUtils'))

from modules.sprotoClient import Tcp
from localData.errDef import GameErrIds
from hero_task import HeroTask  # 引入待测试的HeroTask类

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
    # 使用作弊任务初始化英雄相关资源
    # client.cheat_task.add_hero_item()  # 添加英雄物品
    # client.cheat_task.add_assets(370005, 90000)  # 添加通用资源
    client.LogDbg("Client initialized and logged in.")
    
    yield client
    
    client.LogDbg("Cleaning up after tests.")
    del client

class TestHeroInterface:
    @pytest.fixture(autouse=True)
    def setup_teardown(self, client):
        """每个测试用例运行前后处理"""
        self.client = client
        self.hero_task = HeroTask(self.client)
        self.client.LogDbg("Setting up HeroInterface tests.")
        
        # 测试前重置英雄相关状态（假设存在对应的作弊接口）
        # self.client.cheat_task.reset_hero_states()
        
        yield
        
        # 测试后强制恢复英雄初始状态
        # self.client.cheat_task.reset_hero_states()
        self.client.LogDbg("Tearing down HeroInterface tests.")

    def test_upgradeHeroSkill_success(self):
        """验证英雄技能升级成功"""
        res = self.hero_task.upgradeHeroSkill(heroCfgId=1, slotId=1)
        assert res.get("err") == GameErrIds.SUCCESS, "技能升级失败"

    def test_upgradeHeroStarLv_success(self):
        """验证英雄升星成功"""
        res = self.hero_task.upgradeHeroStarLv(heroCfgId=1)
        assert res.get("err") == GameErrIds.SUCCESS, "英雄升星失败"

    def test_getHeroBackgroundReward_success(self):
        """验证获取背景奖励成功"""
        res = self.hero_task.getHeroBackgroundReward(heroCfgId=1, id=1)
        assert res.get("err") == GameErrIds.SUCCESS
        assert len(res.get("ress", [])) > 0, "奖励列表为空"

    # def test_resetHeroLv_success(self):
    #     """验证重置英雄等级成功"""
    #     res = self.hero_task.resetHeroLv(heroCfgId=1)
    #     assert res.get("err") == GameErrIds.SUCCESS

    # def test_beginHeroLevelResonance_success(self):
    #     """验证开始共鸣成功"""
    #     res = self.hero_task.beginHeroLevelResonance(heroCfgId=1, id=1)
    #     assert res.get("err") == GameErrIds.SUCCESS

    # def test_changeTemplateResonance_success(self):
    #     """验证调整共鸣模板成功"""
    #     hero_ids = {1: 1001, 2: 1002}  # 模板槽位1→英雄1001，槽位2→英雄1002
    #     res = self.hero_task.changeTemplateResonance(hero_ids)
    #     assert res.get("err") == GameErrIds.SUCCESS

    # def test_invalid_request_failure(self):
    #     """验证无效请求触发错误码"""
    #     with pytest.raises(GameErrIds.NUM_NOT_ENOUGH):
    #         self.hero_task.upgradeHeroSkill(heroCfgId=0, slotId=0)

    # def test_upgradeHeroExclusiveEquipLv_success(self):
    #     """验证专武升级成功"""
    #     res = self.hero_task.upgradeHeroExclusiveEquipLv(heroCfgId=1)
    #     assert res.get("err") == GameErrIds.SUCCESS

    # def test_unlockHeroLevelResonance_success(self):
    #     """验证解锁共鸣槽位成功"""
    #     res = self.hero_task.unlockHeroLevelResonance(id=1)
    #     assert res.get("err") == GameErrIds.SUCCESS

    # def test_endHeroLevelResonance_success(self):
    #     """验证结束共鸣成功"""
    #     res = self.hero_task.endHeroLevelResonance(id=1)
    #     assert res.get("err") == GameErrIds.SUCCESS

    # def test_resetHeroLevelResonanceCd_success(self):
    #     """验证重置共鸣CD成功"""
    #     res = self.hero_task.resetHeroLevelResonanceCd(id=1)
    #     assert res.get("err") == GameErrIds.SUCCESS

    # def test_upgradeHeroLv_success(self):
    #     """验证英雄等级升级成功"""
    #     res = self.hero_task.upgradeHeroLv(heroCfgId=1)
    #     assert res.get("err") == GameErrIds.SUCCESS