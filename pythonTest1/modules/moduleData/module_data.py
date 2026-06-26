#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   com.py
'''
import time
import asyncio
import motor.motor_asyncio
import pymongo
import threading


# class ModuleData():
#     def __init__(self, client):
#         self.client = client
#         # self.client.db_client = motor.motor_asyncio.AsyncIOMotorClient("mongodb://root:root@10.0.0.24:27017")
#         self.client.db_client = pymongo.MongoClient("mongodb://root:root@10.0.0.24:27017?maxPoolSize=100")
#         self.client.db_user = self.client.db_client["user"]
#         # 使用 threading.Lock 来限制并发查询的数量
#         self.db_lock = threading.Lock()

class ModuleData():
    # 使用类属性共享数据库连接
    db_client = None
    db_lock = threading.Lock()

    def __init__(self, client):
        self.client = client
        # 在第一个机器人初始化时创建数据库连接
        if not ModuleData.db_client:
            ModuleData.db_client = pymongo.MongoClient("mongodb://root:root@10.0.0.24:27017?maxPoolSize=100")
            print("Run in ModuleData.db_client ")

        self.client.db_user = ModuleData.db_client["user"]

    def search_module_data(self, db_table="shop"):
        self.client.LogDbg("Run in module_data search_module_data")
        begin_time = time.time()
        module_data = {}

        # 在这里获取锁，以确保不超过并发数
        self.client.LogDbg("Run in search_module_data, uid is {}, db_table is {}".format(self.client.uid, db_table))
        with self.db_lock:
            search_begin_time = time.time()
            collection_module = self.client.db_user[db_table]
            module_result = collection_module.find_one({"_id": self.client.uid})
            search_time = time.time() - search_begin_time
            self.client.LogDbg("search_time is {}".format(search_time))

        if module_result:
            module_data = module_result.get("data")

            if module_data:
                self.client.LogDbg(module_data)
            else:
                self.client.LogDbg("No data found in db_table {}".format(db_table))
        else:
            self.client.LogDbg("No data found in db_table {}".format(db_table))

        end_time = time.time()
        wait_time = end_time - begin_time
        self.client.LogDbg("wait_time is {} search table is {}".format(wait_time, db_table))
        return module_data


