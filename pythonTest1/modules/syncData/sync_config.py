#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''

'''
import json


class pushHandle(object):
    def __init__(self, source, target, config, sproto_name, route_type=None):
        self.client = target
        self.source = source        # 接收的数据的内容result
        self.sourceR = None
        self.target = target        # 这个是SyncData类的可变对象（列表或字典属于可变对象）：self.client.player_all_module_info
        self.targetR = None
        self.config = config        # 对应协议在当前文件中的结构（例如下方syncLoginData的）
        self.sproto_name = sproto_name
        self.routeType = None
        # 要删除的字段key
        self.remove_key = None

        if route_type:
            self.routeType = route_type
        else:
            self.route_type = config.get("routeType")
        
        from .sync_data import SyncData
        
        self.sync_data = SyncData(self)


    def _update(self, default, custom):
        '''更新数据

        >>> recursive_update('a', 'b')
        Traceback (most recent call last):
            ...
        TypeError: Params of recursive_update should be dicts

        >>> recursive_update({'a': [1]}, {'a': [2], 'c': {'d': {'c': 3}}})
        {'a': [2], 'c': {'d': {'c': 3}}}

        >>> recursive_update({'a': {'c': 1, 'd': {}}, 'b': 4}, {'b': 5})
        {'a': {'c': 1, 'd': {}}, 'b': 5}

        >>> recursive_update({'a': {'c': 1, 'd': {}}, 'b': 4}, {'a': 2})
        {'a': 2, 'b': 4}
        '''
        # print("_update default is {}".format(default))
        # print("_update custom is {}".format(custom))
        if not isinstance(default, dict) or not isinstance(custom, dict):
            raise TypeError('Params of recursive_update should be dicts')

        for key in custom:
            if isinstance(custom[key], dict) and isinstance(
                    default.get(key), dict):
                default[key] = self._update(default[key], custom[key])
            else:
                default[key] = custom[key]
        return default

    def _read(self, dict_, xKey):
        """读取数据
        """
        if isinstance(xKey, str):
            xKey = xKey.split("&")
        if isinstance(xKey, list):
            if xKey.__len__() > 1:
                return self._read(dict_[xKey[0]], xKey[1:])
            elif xKey.__len__() == 1:
                try:
                    return dict_[xKey[0]]
                except Exception as err:
                    print(err)
                    # print(99,dict_,xKey)
        else:
            print("xKey解析异常")

    def update_data(self):
        # print("before update_data  self.target  is {}".format(self.target))
        # print("before update_data self.source  is {}".format(self.source))
        
        # 这里在修改self.target类属性时，由于self.target属性实际是由SyncData类的可变对象类属性self.client.player_all_module_info作为参数传入的
        # 因此：self.target属性进行原地修改操作，对应self.client.player_all_module_info也会修改（
        # 登录时调用这里将增加字典元素，后续更新数据时，根据最新数据的key和value更新原本数据中对应key的值
        self.target = self._update(self.target, self.source)
        print("self.target  is {}".format(self.target))
        # print("self.source  is {}".format(self.source))

    def read_data(self, ):
        # print("before read_data  self.target  is {}".format(self.target))
        # print("before read_data self.source  is {}".format(self.source))
        self.source = self.sourceR = self._read(self.source, self.config['source'])
        # self.target = self.targetR = self._read(self.target, self.config['target'])
        self.remove_key = self.config.get("removes_key")
        # print("After read_data  self.target  is {}".format(self.target))
        # print("After read_data self.source  is {}".format(self.source))

    def make_data(self):
        """编辑数据
        """
        pass

    def filter_data(self):
        """筛选数据
        """
        # print("Run in filter_data *** config is {}".format(self.config))
        if self.sproto_name == "syncPlayerInfo" and "item" in self.source:
            self.source.get("")

    def del_data(self):
        """按主键删除数据
        """

        if isinstance(self.source, (str, int)):
            # print(json.dumps(self.source))
            if self.target.get(self.source):
                del self.target[self.source]
        elif isinstance(self.source, dict):
            for key in list(self.target.keys()):
                if key in self.source.keys():
                    del_value_list = self.source.get(key)
                    for del_value in del_value_list:
                        # print("********* in del_data self.source is {}, del_value_list is {}, del_value is {}".format(self.source, del_value_list, del_value))
                        if key in self.target:
                            del self.target[key][del_value]
                    # del self.target[key]
        elif isinstance(self.source, list):
            for key in list(self.target.keys()):
                if key in self.source:
                    del self.target[key]
        else:
            print(f"delData,未知的类型，type:{type(self.source)}，{self.source}")

    def add_data(self):
        factor = 1
        # print("before add_data  self.target  is {}".format(self.target))
        # print("before add_data self.source  is {}".format(self.source))
        for key in list(self.source.keys()):
            if key in self.target.keys():
                self.source[key] += factor * self.target[key]


class pushId(pushHandle):
    def __init__(self, source, target, config, sproto_name):
        super(pushId, self).__init__(source, target, config, sproto_name)

    def make_data(self):
        if self.config.get("indexKey"):
            self.source = {self.source[self.config["indexKey"]]: self.source}
        elif self.config.get("newKey"):
            self.source = {self.config["newKey"]: self.source}
            # print("make_data source is {}".format(self.source))
        else:
            # print("pushId run make_data")
            self.source = {self.source['id']: self.source}

    def del_data(self):
        # print(1,self.source)
        # print(2,self.target)
        if self.config.get("indexKey"):
            if self.target.get(self.source[self.config["indexKey"]]):
                del self.target[self.source[self.config["indexKey"]]]
        elif self.target.get(self.source['id']):
            del self.target[self.source['id']]

    def new_data(self):
        # print("before new_data  self.target  is {}".format(self.target))
        # print("before new_data self.source  is {}".format(self.source))
        new_key = self.config.get("newKey")
        if new_key and new_key not in self.target:
            self.target[new_key] = self.source
        # print("After new_data  self.target  is {}".format(self.target))
        # print("After new_data self.source  is {}".format(self.source))

class pushQueue(pushHandle):
    def __init__(self, source, target, config, sproto_name):
        super(pushQueue, self).__init__(source, target, config, sproto_name)

    def del_data(self):
        for _id in self.source:
            if _id in self.target:
                del self.target[_id]

def route(source, target, config, sproto_name, route_type=None):
    # print(f"调用{config['updateType'].__name__}构建数据")
    logS = logT =None
    try:
        # print("in route config is {} route_type is {} ".format(config, route_type))
        func = config['updateType'](source, target, config, sproto_name, route_type)
        func.filter_data()
        func.read_data()
        logS = json.dumps(func.source)
        logT = json.dumps(func.target)
        if route_type:
            route_type = route_type
        else:
            route_type = config['routeType']
        print("route_type is {}".format(route_type))
        if route_type == 'update':
            func.make_data()
            func.update_data()
        elif route_type == 'del':
            func.del_data()
        elif route_type == 'add':
            func.add_data()
        elif route_type == 'new':
            func.new_data()
        else:
            print("没有找到合适的routeType")
    except Exception as e:
        print(f"===================================> route err {e}:")
        print(f"source is {source}")
        print(f"config is {config}")
        print(f"logS is {logS}")
        print(f"logT is {logT}")
        raise 'push err' from e

push = {
    "syncLoginData": {
        "Comment": "登录初始信息",
        "source": "result", #pkt中捕获的结构，默认data
        "target": "AoiUpdateData", # 玩家data中的结构 暂时未使用
        "updateType": pushHandle, #数据更新方法：dictUpdate
        "routeType": 'update',
        # "newKey": "newSceneObjs",
        # "indexKey": "newSceneObjs",
        "update": True, #是否更新全局用户数据
        "count": False #是否进行相关计数
    },
    "syncAllianceInfo": {
        "Comment": "更新联盟信息",
        "source": "result", #pkt中捕获的结构，默认data
        "target": "AoiUpdateData", #玩家data中的结构  暂时未使用
        "updateType": pushHandle, #数据更新方法：dictUpdate
        "routeType": 'update',
        # "newKey": "newSceneObjs",
        # "indexKey": "newSceneObjs",
        "update": True, #是否更新全局用户数据
        "count": False #是否进行相关计数
    },
    "syncPendingTimes": {
        "Comment": "更新联盟援助",
        "source": "result", #pkt中捕获的结构，默认data
        "target": "AoiUpdateData", #玩家data中的结构  暂时未使用
        "updateType": pushHandle, #数据更新方法：dictUpdate
        "routeType": 'update',
        # "newKey": "newSceneObjs",
        # "indexKey": "newSceneObjs",
        "update": True, #是否更新全局用户数据
        "count": False #是否进行相关计数
    },
    "syncAoiUpdateData": {
        "Comment": "更新城堡周围信息",
        "source": "result", #pkt中捕获的结构，默认data
        "target": "AoiUpdateData", #玩家data中的结构  暂时未使用
        "updateType": pushHandle, #数据更新方法：dictUpdate
        "routeType": 'update',
        # "newKey": "newSceneObjs",
        # "indexKey": "newSceneObjs",
        "update": True, #是否更新全局用户数据
        "count": False #是否进行相关计数
    },
    "syncAddSceneObj": {
        "Comment": "地图场景更新",
        "source": "result", #pkt中捕获的结构，默认data
        "target": "user", #玩家data中的结构
        "updateType": pushHandle, #数据更新方法：dictUpdate
        "routeType": 'update',
        "update": True, #是否更新全局用户数据
        "count": False #是否进行相关计数
    },
    "syncAllianceLoginData": {
        "Comment": "联盟登录信息",
        "source": "result", #pkt中捕获的结构，默认data
        "target": "user", #玩家data中的结构
        "updateType": pushHandle, #数据更新方法：dictUpdate
        "routeType": 'update',
        "update": True, #是否更新全局用户数据
        "count": False #是否进行相关计数
    },
    "syncPlayerInfo": {
        "Comment": "玩家信息",
        "source": "result", #pkt中捕获的结构，默认data
        "target": "user", #玩家data中的结构
        "updateType": pushHandle, #数据更新方法：dictUpdate
        "routeType": 'update',
        "update": True, #是否更新全局用户数据
        "count": False #是否进行相关计数
    },
    "syncPlayerInfo_removes": {
        "Comment": "玩家信息",
        "source": "result", #pkt中捕获的结构，默认data
        "target": "user", #玩家radarEvents数据   "target": "radarEvents"
        "updateType": pushHandle, #数据更新方法：删除
        "routeType": 'del',
        "update": True, #是否更新全局用户数据
        "count": False, #是否进行相关计数
        "removes_key": "radarEvents"     #玩家radarEvents数据
    },
    "PersonalTask_Add":{
        "Comment":"任务信息更新",
        "source":"msg", #pkt中捕获的结构，默认data 为空则进行提取
        "target":"personalTask", #玩家data中的结构
        "updateType":pushHandle, #数据更新方法：dictUpdate
        "routeType":'update',
        "update":True, #是否更新全局用户数据
        "count":False #是否进行相关计数
    },
    "PersonalTask_UpdateTaskGroup":{  #
        "Comment":"任务信息更新",
        "source":"msg", #pkt中捕获的结构，默认data 为空则进行提取
        "target":"personalTask", #玩家data中的结构
        "updateType":pushHandle, #数据更新方法：dictUpdate
        "routeType":'update',
        "update":True, #是否更新全局用户数据
        "count":False #是否进行相关计数
    }
}