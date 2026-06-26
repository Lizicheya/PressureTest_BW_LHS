#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
TCP连接管理模块
功能：自动重连、连接池管理
"""
import socket
import time
import random
from threading import Lock
from collections import deque
from gevent import sleep


class ConnectionPool:
    """连接池管理类"""
    
    def __init__(self, host, port, max_connections=10, connection_timeout=30):
        self.host = host
        self.port = port
        self.max_connections = max_connections
        self.connection_timeout = connection_timeout
        self.pool = deque()
        self.lock = Lock()
        self.total_connections = 0
    
    def get_connection(self):
        """从连接池获取一个连接"""
        with self.lock:
            while self.pool:
                conn = self.pool.popleft()
                if self._is_connection_alive(conn):
                    return conn
                self.total_connections -= 1
            
            if self.total_connections < self.max_connections:
                conn = self._create_connection()
                if conn:
                    self.total_connections += 1
                    return conn
        
        return None
    
    def return_connection(self, conn):
        """将连接返回连接池"""
        with self.lock:
            if self._is_connection_alive(conn) and len(self.pool) < self.max_connections:
                self.pool.append(conn)
    
    def _create_connection(self):
        """创建新连接"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.connection_timeout)
            sock.connect((self.host, self.port))
            sock.settimeout(None)
            return sock
        except Exception as e:
            print(f"创建连接失败: {e}")
            return None
    
    def _is_connection_alive(self, conn):
        """检查连接是否存活"""
        try:
            conn.send(b'')
            return True
        except:
            try:
                conn.close()
            except:
                pass
            return False
    
    def close_all(self):
        """关闭所有连接"""
        with self.lock:
            while self.pool:
                conn = self.pool.popleft()
                try:
                    conn.close()
                except:
                    pass
            self.total_connections = 0


class AutoReconnectSocket:
    """带自动重连功能的Socket封装"""
    
    RECONNECT_DELAY_MIN = 1  # 最小重连延迟(秒)
    RECONNECT_DELAY_MAX = 30  # 最大重连延迟(秒)
    MAX_RECONNECT_ATTEMPTS = 3  # 最大重连次数
    
    def __init__(self, host, port, connection_pool=None):
        self.host = host
        self.port = port
        self.connection_pool = connection_pool
        self.socket = None
        self.reconnect_delay = self.RECONNECT_DELAY_MIN
        self.is_connected = False
        self.lock = Lock()
    
    def connect(self):
        """建立连接"""
        with self.lock:
            if self.socket:
                try:
                    self.socket.close()
                except:
                    pass
            
            if self.connection_pool:
                self.socket = self.connection_pool.get_connection()
            else:
                self.socket = self._create_socket()
            
            if self.socket:
                self.is_connected = True
                self.reconnect_delay = self.RECONNECT_DELAY_MIN
                return True
            return False
    
    def _create_socket(self):
        """创建socket连接"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect((self.host, self.port))
            return sock
        except Exception as e:
            print(f"连接失败: {e}")
            return None
    
    def send(self, data):
        """发送数据，失败时自动重连"""
        try:
            if not self.is_connected:
                if not self.connect():
                    raise Exception("无法建立连接")
            
            self.socket.sendall(data)
            return True
        except Exception as e:
            print(f"发送失败，尝试重连: {e}")
            self._reconnect()
            raise
    
    def recv(self, bufsize):
        """接收数据，失败时自动重连"""
        try:
            if not self.is_connected:
                if not self.connect():
                    raise Exception("无法建立连接")
            
            return self.socket.recv(bufsize)
        except Exception as e:
            print(f"接收失败，尝试重连: {e}")
            self._reconnect()
            raise
    
    def _reconnect(self):
        """自动重连机制"""
        self.is_connected = False
        attempts = 0
        
        while not self.is_connected and attempts < self.MAX_RECONNECT_ATTEMPTS:
            attempts += 1
            print(f"尝试重连 {attempts}/{self.MAX_RECONNECT_ATTEMPTS}... (延迟 {self.reconnect_delay} 秒)")
            sleep(self.reconnect_delay)
            
            if self.connect():
                print("重连成功")
                return
            
            self.reconnect_delay = min(self.reconnect_delay * 2, self.RECONNECT_DELAY_MAX)
        
        print(f"重连失败，已达到最大重试次数 {self.MAX_RECONNECT_ATTEMPTS}")
    
    def close(self):
        """关闭连接"""
        with self.lock:
            if self.socket:
                try:
                    self.socket.close()
                except:
                    pass
                self.socket = None
                self.is_connected = False
            
            if self.connection_pool and self.socket:
                self.connection_pool.return_connection(self.socket)
    
    def settimeout(self, timeout):
        """设置超时"""
        if self.socket:
            self.socket.settimeout(timeout)