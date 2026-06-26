#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
'''

# here put the import lib
import logging
from lockfile import FileLock


def singleton(cls):
  instances = {}
  def _singleton(*args,**kwargs):
    if cls not in instances:
      instances[cls] = cls(*args,**kwargs)
    return instances[cls]
  return _singleton

# @singleton
class CommonLogger(object):
    level_relations = {
        'debug': logging.DEBUG,
        'info': logging.INFO,
        'warning': logging.WARNING,
        'error': logging.ERROR,
        'crit': logging.CRITICAL
    }  # 日志级别关系映射

    def __init__(self, filename, level='info', when='D',backCount=200,
                 fmt='%(asctime)s - %(pathname)s[line:%(lineno)d] - %(levelname)s: %(message)s', clientName='None'):
        self.logger = logging.getLogger(filename)
        self.logger.setFmt = self.setFmt  # 声明可调用
        # fmt = f'{clientName}|%(asctime)s|%(funcName)s[%(lineno)d]|%(levelname)s: %(message)s\n'
        # fmt = f'%(asctime)s|%(funcName)s[%(lineno)d]|%(levelname)s: %(message)s\n'
        fmt = f'%(asctime)s|%(levelname)s: %(message)s'
        datefmt = '%H:%M:%S'
        format_str = logging.Formatter(fmt=fmt, datefmt=datefmt)  # 设置日志格式
        self.logger.setLevel(self.level_relations.get(level))  # 设置日志级别

        # sh = logging.StreamHandler()  # 往屏幕上输出
        # sh.setFormatter(format_str)  # 设置屏幕上显示的格式
        # self.logger.addHandler(sh)  # 把对象加到logger里

        # 写日志文件
        from logging import handlers
        max_log_size = 100 * 1024 * 1024  # 100m
        self.lock_file = filename + '.lock'  # 文件锁的路径
        # 添加文件锁
        self.file_lock = FileLock(self.lock_file)

        # th = handlers.TimedRotatingFileHandler(filename=filename, maxBytes=max_log_size, when=when, backupCount=backCount,
        #                                        encoding='utf-8')  # 往文件里写入#指定间隔时间自动生成文件的处理器
        th = handlers.RotatingFileHandler(filename=filename, maxBytes=max_log_size,
                                          backupCount=backCount, encoding='utf-8')  # 往文件里写入#指定间隔时间自动生成文件的处理器
        th.setFormatter(format_str)  # 设置文件里写入的格式
        self.logger.addHandler(th)
        # 实例化TimedRotatingFileHandler
        # interval是时间间隔，backupCount是备份文件的个数，如果超过这个个数，就会自动删除，when是间隔的时间单位，单位有以下几种：
        # S 秒
        # M 分
        # H 小时、
        # D 天、
        # W 每星期（interval==0时代表星期一）
        # midnight 每天凌晨

    def setFmt(self, clientName):
        fmt = f'{clientName}|%(asctime)s|%(funcName)s[%(lineno)d]|%(levelname)s: %(message)s'
        datefmt = '%H:%M:%S'
        format_str = logging.Formatter(fmt=fmt, datefmt=datefmt)  # 设置日志格式

        with self.file_lock:
            sh = logging.StreamHandler()  # 往屏幕上输出
            sh.setFormatter(format_str)  # 设置屏幕上显示的格式
            return sh
        # sh = logging.StreamHandler()  # 往屏幕上输出
        # sh.setFormatter(format_str)  # 设置屏幕上显示的格式
        # return sh
