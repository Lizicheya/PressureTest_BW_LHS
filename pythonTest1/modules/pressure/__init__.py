#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
压测模块初始化
"""

from .tcp_connection import ConnectionPool, AutoReconnectSocket
from .protocol_codec import ProtocolCodec, MessageBuilder, MessageParser, MsgId
from .message_definition import (
    MessageType, LoginMessage, HeartbeatMessage, AuthMessage,
    GameActionMessage, ChatMessage, ErrorMessage, MessageFactory
)
from .task_manager import (
    TaskManager, TaskConfig, TaskPresets,
    LoginTask, HeartbeatTask, MoveTask, AttackTask, GatherTask, ChatTask
)
from .locust_client import PressureTestClient, PressureTestUser, PressureTestRunner, TestReport
from .config import PressureConfig, load_config, create_default_config

__all__ = [
    # TCP连接管理
    'ConnectionPool',
    'AutoReconnectSocket',
    
    # 协议编解码
    'ProtocolCodec',
    'MessageBuilder',
    'MessageParser',
    'MsgId',
    
    # 消息定义
    'MessageType',
    'LoginMessage',
    'HeartbeatMessage',
    'AuthMessage',
    'GameActionMessage',
    'ChatMessage',
    'ErrorMessage',
    'MessageFactory',
    
    # 任务管理
    'TaskManager',
    'TaskConfig',
    'TaskPresets',
    'LoginTask',
    'HeartbeatTask',
    'MoveTask',
    'AttackTask',
    'GatherTask',
    'ChatTask',
    
    # Locust客户端
    'PressureTestClient',
    'PressureTestUser',
    'PressureTestRunner',
    'TestReport',
    
    # 配置
    'PressureConfig',
    'load_config',
    'create_default_config'
]