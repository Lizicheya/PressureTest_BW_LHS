#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
压测任务管理模块
支持多种任务权重配置
"""
import random
import time
from abc import ABC, abstractmethod


class Task(ABC):
    """任务基类"""
    
    def __init__(self, name, weight=1):
        self.name = name
        self.weight = weight
        self.execution_count = 0
        self.total_time = 0
        self.failure_count = 0
    
    @abstractmethod
    def execute(self, client):
        """执行任务"""
        pass
    
    def record_execution(self, duration, success=True):
        """记录执行结果"""
        self.execution_count += 1
        self.total_time += duration
        if not success:
            self.failure_count += 1
    
    def get_stats(self):
        """获取任务统计信息"""
        avg_time = self.total_time / self.execution_count if self.execution_count > 0 else 0
        success_rate = ((self.execution_count - self.failure_count) / self.execution_count * 100 
                        if self.execution_count > 0 else 0)
        return {
            "name": self.name,
            "weight": self.weight,
            "execution_count": self.execution_count,
            "total_time": self.total_time,
            "avg_time": avg_time,
            "failure_count": self.failure_count,
            "success_rate": success_rate
        }


class LoginTask(Task):
    """登录任务"""
    
    def __init__(self, weight=1):
        super().__init__("login", weight)
    
    def execute(self, client):
        """执行登录任务"""
        try:
            client.login()
            return True
        except Exception as e:
            print(f"登录任务失败: {e}")
            return False


class HeartbeatTask(Task):
    """心跳任务"""
    
    def __init__(self, weight=5):
        super().__init__("heartbeat", weight)
    
    def execute(self, client):
        """执行心跳任务"""
        try:
            client.send_heartbeat()
            return True
        except Exception as e:
            print(f"心跳任务失败: {e}")
            return False


class MoveTask(Task):
    """移动任务"""
    
    def __init__(self, weight=3):
        super().__init__("move", weight)
    
    def execute(self, client):
        """执行移动任务"""
        try:
            x = random.randint(0, 1000)
            y = random.randint(0, 1000)
            client.move_to(x, y)
            return True
        except Exception as e:
            print(f"移动任务失败: {e}")
            return False


class AttackTask(Task):
    """攻击任务"""
    
    def __init__(self, weight=2):
        super().__init__("attack", weight)
    
    def execute(self, client):
        """执行攻击任务"""
        try:
            target_id = random.randint(1, 1000)
            client.attack(target_id)
            return True
        except Exception as e:
            print(f"攻击任务失败: {e}")
            return False


class GatherTask(Task):
    """采集任务"""
    
    def __init__(self, weight=2):
        super().__init__("gather", weight)
    
    def execute(self, client):
        """执行采集任务"""
        try:
            resource_id = random.randint(1, 10)
            amount = random.randint(100, 1000)
            client.gather(resource_id, amount)
            return True
        except Exception as e:
            print(f"采集任务失败: {e}")
            return False


class ChatTask(Task):
    """聊天任务"""
    
    def __init__(self, weight=1):
        super().__init__("chat", weight)
    
    def execute(self, client):
        """执行聊天任务"""
        try:
            content = f"Hello from robot {client.client_id} at {int(time.time())}"
            client.send_chat("world", content)
            return True
        except Exception as e:
            print(f"聊天任务失败: {e}")
            return False


class TaskManager:
    """任务管理器"""
    
    def __init__(self):
        self.tasks = []
        self.total_weight = 0
    
    def add_task(self, task):
        """添加任务"""
        self.tasks.append(task)
        self.total_weight += task.weight
    
    def remove_task(self, task_name):
        """移除任务"""
        for i, task in enumerate(self.tasks):
            if task.name == task_name:
                self.total_weight -= task.weight
                del self.tasks[i]
                return True
        return False
    
    def select_task(self):
        """根据权重随机选择任务"""
        if not self.tasks or self.total_weight == 0:
            return None
        
        random_value = random.randint(1, self.total_weight)
        current = 0
        
        for task in self.tasks:
            current += task.weight
            if random_value <= current:
                return task
        
        return self.tasks[-1]
    
    def execute_random_task(self, client):
        """执行随机任务"""
        task = self.select_task()
        if task:
            start_time = time.time()
            success = task.execute(client)
            duration = time.time() - start_time
            task.record_execution(duration, success)
            return task.name, success, duration
        return None, False, 0
    
    def get_all_stats(self):
        """获取所有任务统计信息"""
        return [task.get_stats() for task in self.tasks]
    
    def reset_stats(self):
        """重置统计信息"""
        for task in self.tasks:
            task.execution_count = 0
            task.total_time = 0
            task.failure_count = 0


class TaskConfig:
    """任务配置类"""
    
    def __init__(self):
        self.task_weights = {
            "login": 1,
            "heartbeat": 5,
            "move": 3,
            "attack": 2,
            "gather": 2,
            "chat": 1
        }
    
    def load_config(self, config):
        """从配置字典加载任务权重"""
        if "task_weights" in config:
            self.task_weights.update(config["task_weights"])
    
    def create_task_manager(self):
        """根据配置创建任务管理器"""
        manager = TaskManager()
        
        if self.task_weights.get("login", 0) > 0:
            manager.add_task(LoginTask(self.task_weights["login"]))
        if self.task_weights.get("heartbeat", 0) > 0:
            manager.add_task(HeartbeatTask(self.task_weights["heartbeat"]))
        if self.task_weights.get("move", 0) > 0:
            manager.add_task(MoveTask(self.task_weights["move"]))
        if self.task_weights.get("attack", 0) > 0:
            manager.add_task(AttackTask(self.task_weights["attack"]))
        if self.task_weights.get("gather", 0) > 0:
            manager.add_task(GatherTask(self.task_weights["gather"]))
        if self.task_weights.get("chat", 0) > 0:
            manager.add_task(ChatTask(self.task_weights["chat"]))
        
        return manager


# 预设任务配置模板
class TaskPresets:
    """任务预设配置"""
    
    @staticmethod
    def get_light_load():
        """轻负载配置"""
        return {
            "task_weights": {
                "login": 1,
                "heartbeat": 10,
                "move": 2,
                "attack": 1,
                "gather": 1,
                "chat": 1
            }
        }
    
    @staticmethod
    def get_normal_load():
        """正常负载配置"""
        return {
            "task_weights": {
                "login": 1,
                "heartbeat": 5,
                "move": 3,
                "attack": 2,
                "gather": 2,
                "chat": 1
            }
        }
    
    @staticmethod
    def get_heavy_load():
        """高负载配置"""
        return {
            "task_weights": {
                "login": 2,
                "heartbeat": 3,
                "move": 5,
                "attack": 4,
                "gather": 4,
                "chat": 2
            }
        }
    
    @staticmethod
    def get_combat_focused():
        """战斗聚焦配置"""
        return {
            "task_weights": {
                "login": 1,
                "heartbeat": 3,
                "move": 2,
                "attack": 10,
                "gather": 1,
                "chat": 1
            }
        }
    
    @staticmethod
    def get_gather_focused():
        """采集聚焦配置"""
        return {
            "task_weights": {
                "login": 1,
                "heartbeat": 3,
                "move": 3,
                "attack": 1,
                "gather": 10,
                "chat": 1
            }
        }