#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
协议编解码模块
支持自定义消息格式：长度(2字节) + 消息ID(2字节) + 消息体(N字节)
"""
import struct
import json


class ProtocolCodec:
    """协议编解码器"""
    
    # 消息头结构：长度(2字节) + 消息ID(2字节)
    HEADER_SIZE = 4
    LENGTH_FIELD_SIZE = 2
    MSG_ID_FIELD_SIZE = 2
    
    def __init__(self, endian='>'):
        """
        初始化编解码器
        :param endian: 字节序，'>'表示大端，'<'表示小端
        """
        self.endian = endian
    
    def encode(self, msg_id, body):
        """
        编码消息
        :param msg_id: 消息ID
        :param body: 消息体（字典或字符串）
        :return: 完整的二进制消息
        """
        # 如果消息体是字典，转换为JSON字符串
        if isinstance(body, dict):
            body_data = json.dumps(body).encode('utf-8')
        elif isinstance(body, str):
            body_data = body.encode('utf-8')
        else:
            body_data = bytes(body)
        
        # 计算总长度（消息头 + 消息体）
        body_length = len(body_data)
        total_length = self.HEADER_SIZE + body_length
        
        # 打包消息头：长度 + 消息ID
        header = struct.pack(f'{self.endian}HH', total_length, msg_id)
        
        return header + body_data
    
    def decode_header(self, data):
        """
        解码消息头
        :param data: 包含消息头的数据
        :return: (总长度, 消息ID)
        """
        if len(data) < self.HEADER_SIZE:
            raise ValueError("数据不足，无法解码消息头")
        
        total_length, msg_id = struct.unpack(f'{self.endian}HH', data[:self.HEADER_SIZE])
        return total_length, msg_id
    
    def decode_body(self, data):
        """
        解码消息体
        :param data: 消息体数据
        :return: 解码后的消息体（字典或原始字节）
        """
        try:
            return json.loads(data.decode('utf-8'))
        except (json.JSONDecodeError, UnicodeDecodeError):
            return data
    
    def decode(self, data):
        """
        完整解码消息
        :param data: 完整的消息数据
        :return: (消息ID, 消息体)
        """
        if len(data) < self.HEADER_SIZE:
            raise ValueError("数据不足，无法解码消息")
        
        total_length, msg_id = self.decode_header(data)
        
        if len(data) < total_length:
            raise ValueError(f"数据不完整，期望 {total_length} 字节，实际 {len(data)} 字节")
        
        body_data = data[self.HEADER_SIZE:total_length]
        body = self.decode_body(body_data)
        
        return msg_id, body
    
    def pack(self, msg_id, body):
        """别名方法，与encode相同"""
        return self.encode(msg_id, body)
    
    def unpack(self, data):
        """别名方法，与decode相同"""
        return self.decode(data)


class MessageBuilder:
    """消息构建器"""
    
    def __init__(self, codec=None):
        self.codec = codec or ProtocolCodec()
    
    def build_login(self, user_id, password, server_id=1):
        """构建登录消息"""
        body = {
            "userId": user_id,
            "password": password,
            "serverId": server_id,
            "timestamp": int(time.time())
        }
        return self.codec.encode(1001, body)
    
    def build_heartbeat(self):
        """构建心跳消息"""
        body = {
            "timestamp": int(time.time())
        }
        return self.codec.encode(1002, body)
    
    def build_game_action(self, action_type, data):
        """构建游戏操作消息"""
        body = {
            "actionType": action_type,
            "data": data,
            "timestamp": int(time.time())
        }
        return self.codec.encode(2001, body)
    
    def build_chat(self, channel, content):
        """构建聊天消息"""
        body = {
            "channel": channel,
            "content": content,
            "timestamp": int(time.time())
        }
        return self.codec.encode(3001, body)


import time


class MessageParser:
    """消息解析器"""
    
    def __init__(self, codec=None):
        self.codec = codec or ProtocolCodec()
        self.buffer = b''
    
    def feed(self, data):
        """
        feed数据到缓冲区
        :param data: 新接收到的数据
        :return: 解析出的完整消息列表
        """
        self.buffer += data
        messages = []
        
        while len(self.buffer) >= self.codec.HEADER_SIZE:
            try:
                total_length, msg_id = self.codec.decode_header(self.buffer)
                
                if len(self.buffer) >= total_length:
                    msg_data = self.buffer[:total_length]
                    self.buffer = self.buffer[total_length:]
                    
                    _, body = self.codec.decode(msg_data)
                    messages.append((msg_id, body))
                else:
                    break
            except Exception as e:
                print(f"消息解析错误: {e}")
                self.buffer = b''
                break
        
        return messages


# 消息ID定义
class MsgId:
    LOGIN = 1001
    LOGIN_RESP = 1002
    HEARTBEAT = 1003
    HEARTBEAT_RESP = 1004
    GAME_ACTION = 2001
    GAME_ACTION_RESP = 2002
    CHAT = 3001
    CHAT_RESP = 3002
    ERROR = 9999