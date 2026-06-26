#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
消息定义模块
包含登录、心跳、游戏操作等示例消息定义
"""
import time
import json


class MessageType:
    """消息类型枚举"""
    LOGIN = 1001
    LOGIN_RESP = 1002
    HEARTBEAT = 1003
    HEARTBEAT_RESP = 1004
    AUTH = 1005
    AUTH_RESP = 1006
    
    # 游戏操作消息
    GAME_ACTION = 2001
    GAME_ACTION_RESP = 2002
    MOVE_TO = 2003
    ATTACK = 2004
    GATHER = 2005
    BUILD = 2006
    UPGRADE = 2007
    
    # 社交消息
    CHAT = 3001
    CHAT_RESP = 3002
    JOIN_ALLIANCE = 3003
    LEAVE_ALLIANCE = 3004
    
    # 错误消息
    ERROR = 9999


class LoginMessage:
    """登录消息"""
    
    @staticmethod
    def create_request(user_id, password, server_id=1):
        """创建登录请求"""
        return {
            "userId": user_id,
            "password": password,
            "serverId": server_id,
            "timestamp": int(time.time()),
            "clientVersion": "1.0.0"
        }
    
    @staticmethod
    def parse_response(data):
        """解析登录响应"""
        return LoginResponse(data)


class LoginResponse:
    """登录响应"""
    
    def __init__(self, data):
        self.success = data.get("success", False)
        self.uid = data.get("uid")
        self.token = data.get("token")
        self.gatewayHost = data.get("gatewayHost")
        self.gatewayPort = data.get("gatewayPort")
        self.errorCode = data.get("errorCode", 0)
        self.errorMsg = data.get("errorMsg", "")


class HeartbeatMessage:
    """心跳消息"""
    
    @staticmethod
    def create_request():
        """创建心跳请求"""
        return {
            "timestamp": int(time.time())
        }
    
    @staticmethod
    def parse_response(data):
        """解析心跳响应"""
        return HeartbeatResponse(data)


class HeartbeatResponse:
    """心跳响应"""
    
    def __init__(self, data):
        self.timestamp = data.get("timestamp", 0)
        self.serverTime = data.get("serverTime", 0)
        self.ping = data.get("ping", 0)


class AuthMessage:
    """认证消息"""
    
    @staticmethod
    def create_request(uid, token):
        """创建认证请求"""
        return {
            "uid": uid,
            "token": token,
            "timestamp": int(time.time())
        }
    
    @staticmethod
    def parse_response(data):
        """解析认证响应"""
        return AuthResponse(data)


class AuthResponse:
    """认证响应"""
    
    def __init__(self, data):
        self.success = data.get("success", False)
        self.uid = data.get("uid")
        self.errorCode = data.get("errorCode", 0)
        self.errorMsg = data.get("errorMsg", "")


class GameActionMessage:
    """游戏操作消息"""
    
    @staticmethod
    def create_move_to(x, y):
        """创建移动消息"""
        return {
            "actionType": "move",
            "x": x,
            "y": y,
            "timestamp": int(time.time())
        }
    
    @staticmethod
    def create_attack(target_id):
        """创建攻击消息"""
        return {
            "actionType": "attack",
            "targetId": target_id,
            "timestamp": int(time.time())
        }
    
    @staticmethod
    def create_gather(resource_id, amount):
        """创建采集消息"""
        return {
            "actionType": "gather",
            "resourceId": resource_id,
            "amount": amount,
            "timestamp": int(time.time())
        }
    
    @staticmethod
    def create_build(building_type, x, y):
        """创建建造消息"""
        return {
            "actionType": "build",
            "buildingType": building_type,
            "x": x,
            "y": y,
            "timestamp": int(time.time())
        }
    
    @staticmethod
    def create_upgrade(building_id):
        """创建升级消息"""
        return {
            "actionType": "upgrade",
            "buildingId": building_id,
            "timestamp": int(time.time())
        }


class ChatMessage:
    """聊天消息"""
    
    @staticmethod
    def create_private_chat(target_uid, content):
        """创建私聊消息"""
        return {
            "channel": "private",
            "targetUid": target_uid,
            "content": content,
            "timestamp": int(time.time())
        }
    
    @staticmethod
    def create_world_chat(content):
        """创建世界频道消息"""
        return {
            "channel": "world",
            "content": content,
            "timestamp": int(time.time())
        }
    
    @staticmethod
    def create_alliance_chat(content):
        """创建联盟频道消息"""
        return {
            "channel": "alliance",
            "content": content,
            "timestamp": int(time.time())
        }


class ErrorMessage:
    """错误消息"""
    
    @staticmethod
    def create(error_code, error_msg):
        """创建错误消息"""
        return {
            "errorCode": error_code,
            "errorMsg": error_msg,
            "timestamp": int(time.time())
        }


class MessageFactory:
    """消息工厂"""
    
    @classmethod
    def create(cls, msg_type, **kwargs):
        """根据消息类型创建消息"""
        if msg_type == MessageType.LOGIN:
            return LoginMessage.create_request(**kwargs)
        elif msg_type == MessageType.HEARTBEAT:
            return HeartbeatMessage.create_request()
        elif msg_type == MessageType.AUTH:
            return AuthMessage.create_request(**kwargs)
        elif msg_type == MessageType.GAME_ACTION:
            action_type = kwargs.get("actionType")
            if action_type == "move":
                return GameActionMessage.create_move_to(kwargs.get("x"), kwargs.get("y"))
            elif action_type == "attack":
                return GameActionMessage.create_attack(kwargs.get("targetId"))
            elif action_type == "gather":
                return GameActionMessage.create_gather(kwargs.get("resourceId"), kwargs.get("amount"))
            elif action_type == "build":
                return GameActionMessage.create_build(kwargs.get("buildingType"), kwargs.get("x"), kwargs.get("y"))
            elif action_type == "upgrade":
                return GameActionMessage.create_upgrade(kwargs.get("buildingId"))
        elif msg_type == MessageType.CHAT:
            channel = kwargs.get("channel", "world")
            if channel == "private":
                return ChatMessage.create_private_chat(kwargs.get("targetUid"), kwargs.get("content"))
            elif channel == "alliance":
                return ChatMessage.create_alliance_chat(kwargs.get("content"))
            else:
                return ChatMessage.create_world_chat(kwargs.get("content"))
        
        raise ValueError(f"未知消息类型: {msg_type}")
    
    @classmethod
    def parse(cls, msg_type, data):
        """根据消息类型解析响应"""
        if msg_type == MessageType.LOGIN_RESP:
            return LoginResponse(data)
        elif msg_type == MessageType.HEARTBEAT_RESP:
            return HeartbeatResponse(data)
        elif msg_type == MessageType.AUTH_RESP:
            return AuthResponse(data)
        return data


# 消息名称映射
MESSAGE_NAME_MAP = {
    MessageType.LOGIN: "Login",
    MessageType.LOGIN_RESP: "LoginResponse",
    MessageType.HEARTBEAT: "Heartbeat",
    MessageType.HEARTBEAT_RESP: "HeartbeatResponse",
    MessageType.AUTH: "Auth",
    MessageType.AUTH_RESP: "AuthResponse",
    MessageType.GAME_ACTION: "GameAction",
    MessageType.GAME_ACTION_RESP: "GameActionResponse",
    MessageType.CHAT: "Chat",
    MessageType.CHAT_RESP: "ChatResponse",
    MessageType.ERROR: "Error"
}


def get_message_name(msg_type):
    """获取消息类型名称"""
    return MESSAGE_NAME_MAP.get(msg_type, f"Unknown({msg_type})")