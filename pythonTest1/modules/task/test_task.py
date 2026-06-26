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

class TestTaskInterface(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """类级别的初始化，整个测试类只运行一次"""
        cls.environment = MockEnvironment()  # 模拟 environment
        cls.client = Tcp(cls.environment)   # 实例化 Tcp 客户端
        cls.client.client_id = 1            # 设置客户端 ID
        cls.client.initialize_loggers()     # 初始化日志记录器
        cls.client.login.autoLogin()        # 自动登录
        cls.client.getLoginInit()           # 获取登录初始化数据
        cls.client.LogDbg("Client initialized and logged in.")

        # 前置条件：添加测试任务数据（假设任务 ID 1001 是有效的）        

    def setUp(self):
        """测试用例级别的初始化"""
        self.task = self.client.task_task

    def test_award_task_normal(self):
        """测试正常领取任务奖励（任务ID有效且可领取）"""

        task_id = 1001  # 假设任务ID为1001

        # 获取任务状态
        task_status = self.client.sync_data.get_task_status(task_id)

        if task_status == 2:  # 假设状态2表示可领取
            # 如果任务可领取，预期返回 SUCCESS
            res_pkt = self.task.awardTask(task_id)
            self.assertEqual(res_pkt.get("err"), GameErrIds.SUCCESS, "可领取任务未返回 SUCCESS")
        else:
            # 如果任务不可领取，预期返回非 SUCCESS
            res_pkt = self.task.awardTask(task_id)
            self.assertNotEqual(res_pkt.get("err"), GameErrIds.SUCCESS, "不可领取任务返回了 SUCCESS")


    def test_award_task_invalid_id(self):
        """测试无效任务ID（任务不存在）"""
        res_pkt = self.task.awardTask(9999)
        self.assertEqual(res_pkt.get("err"), GameErrIds.TASK_NOT_EXIT, "无效任务ID未返回错误")

    def test_award_milestone_normal(self):
        """测试正常领取里程碑奖励（任务ID有效）"""
        res_pkt = self.task.awardMileStone(8002)  # 假设 8002 是有效的里程碑ID
        self.assertEqual(res_pkt.get("err"), GameErrIds.SUCCESS, "领取里程碑奖励失败")

    # def test_award_milestone_building_check(self):
    #     """测试里程碑任务的建筑等级检查（任务ID=8001）"""
    #     res_pkt = self.task.awardMileStone(8001)
    #     self.assertEqual(res_pkt.get("err"), GameErrIds.BUILDING_NOT_EXIST, "建筑等级检查未触发错误")

    def test_award_alliance_cycle_task_daily(self):
        """测试领取联盟每日任务奖励"""
        res_pkt = self.task.awardAllianceCycleTask(2001, cycleType=1)
        self.assertEqual(res_pkt.get("err"), GameErrIds.SUCCESS, "领取联盟每日任务失败")

    def test_award_alliance_cycle_task_invalid_type(self):
        """测试无效的联盟任务类型（如 cycleType=3）"""
        res_pkt = self.task.awardAllianceCycleTask(2001, cycleType=3)
        self.assertEqual(res_pkt.get("err"), GameErrIds.TASK_NOT_EXIT, "无效任务类型未返回错误")

    @classmethod
    def tearDownClass(cls):
        """类级别的清理"""
        cls.client.LogDbg("Cleaning up after tests.")
        del cls.client

if __name__ == "__main__":
    unittest.main()