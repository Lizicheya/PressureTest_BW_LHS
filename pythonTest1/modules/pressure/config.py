#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
压测配置模块
"""
import json
import os


class PressureConfig:
    """压测配置类"""
    
    def __init__(self):
        # 服务器配置
        self.host = "127.0.0.1"
        self.port = 8001
        
        # 压测配置
        self.users = 100
        self.spawn_rate = 10
        self.run_time = "60s"
        
        # 任务配置预设
        self.task_preset = "normal"  # light, normal, heavy, combat, gather
        
        # 连接配置
        self.connection_timeout = 30
        self.max_connections = 10
        self.reconnect_delay = 1
        
        # 日志配置
        self.log_level = "INFO"
        self.log_file = None
        
        # 报告配置
        self.report_file = "pressure_report.json"
        self.generate_report = True
    
    def load_from_file(self, file_path):
        """从文件加载配置"""
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                config_data = json.load(f)
                self.update(config_data)
    
    def update(self, config_data):
        """更新配置"""
        if 'host' in config_data:
            self.host = config_data['host']
        if 'port' in config_data:
            self.port = config_data['port']
        if 'users' in config_data:
            self.users = config_data['users']
        if 'spawn_rate' in config_data:
            self.spawn_rate = config_data['spawn_rate']
        if 'run_time' in config_data:
            self.run_time = config_data['run_time']
        if 'task_preset' in config_data:
            self.task_preset = config_data['task_preset']
        if 'connection_timeout' in config_data:
            self.connection_timeout = config_data['connection_timeout']
        if 'max_connections' in config_data:
            self.max_connections = config_data['max_connections']
        if 'reconnect_delay' in config_data:
            self.reconnect_delay = config_data['reconnect_delay']
        if 'log_level' in config_data:
            self.log_level = config_data['log_level']
        if 'log_file' in config_data:
            self.log_file = config_data['log_file']
        if 'report_file' in config_data:
            self.report_file = config_data['report_file']
        if 'generate_report' in config_data:
            self.generate_report = config_data['generate_report']
    
    def to_dict(self):
        """转换为字典"""
        return {
            'host': self.host,
            'port': self.port,
            'users': self.users,
            'spawn_rate': self.spawn_rate,
            'run_time': self.run_time,
            'task_preset': self.task_preset,
            'connection_timeout': self.connection_timeout,
            'max_connections': self.max_connections,
            'reconnect_delay': self.reconnect_delay,
            'log_level': self.log_level,
            'log_file': self.log_file,
            'report_file': self.report_file,
            'generate_report': self.generate_report
        }
    
    def save_to_file(self, file_path):
        """保存配置到文件"""
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(self.to_dict(), f, indent=4, ensure_ascii=False)


# 默认配置
DEFAULT_CONFIG = {
    "host": "127.0.0.1",
    "port": 8001,
    "users": 100,
    "spawn_rate": 10,
    "run_time": "60s",
    "task_preset": "normal",
    "connection_timeout": 30,
    "max_connections": 10,
    "reconnect_delay": 1,
    "log_level": "INFO",
    "log_file": None,
    "report_file": "pressure_report.json",
    "generate_report": True
}


def load_config(config_file="pressure_config.json"):
    """加载配置"""
    config = PressureConfig()
    
    if os.path.exists(config_file):
        config.load_from_file(config_file)
    else:
        # 使用默认配置并保存
        config.update(DEFAULT_CONFIG)
        config.save_to_file(config_file)
    
    return config


def create_default_config():
    """创建默认配置文件"""
    config = PressureConfig()
    config.update(DEFAULT_CONFIG)
    config.save_to_file("pressure_config.json")
    return config