#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   com.py
'''
import re
import inspect
import os.path as op
import random
import requests
import json
from time import time
from dingtalkchatbot.chatbot import DingtalkChatbot


dingding_token = "ddbc9d1cd8891b3850005353819c2301b9dd9ab5b9e4e4aa82e356add825d7a4"

class CommonFun():
    def __init__(self, client):
        self.client = client

    def get_error_code(self, exception):
        exception_str = str(exception)
        match = re.search(r'err\[(\d+)\]', exception_str)
        self.client.LogDbg("match is {}".format(match))
        if match:
            error_code = match.group()
        else:
            error_code = exception_str
        return error_code

    def update_dic_by_value(self, target_value, data, replacement):
        """
        递归地在字典、列表和元组中替换指定值为新值。

        参数：
        - data: 要处理的字典、列表或元组。
        - target_value: 要替换的目标值。
        - replacement: 新的值。

        返回值：
        - 更新后的字典、列表或元组。
        """
        self.client.LogDbg("target_value is {} data is {},replacement is {} ".format(target_value, data, replacement))
        if isinstance(data, dict):
            for key, value in data.items():
                if value == target_value:
                    data[key] = replacement
                elif isinstance(value, (dict, list, tuple)):
                    self.update_dic_by_value(target_value, value, replacement)
        elif isinstance(data, (list, tuple)):
            for i, item in enumerate(data):
                if item == target_value:
                    if isinstance(data, list):
                        data[i] = replacement
                    else:
                        data = data[:i] + (replacement,) + data[i + 1:]
                elif isinstance(item, (dict, list, tuple)):
                    self.update_dic_by_value(target_value, item, replacement)
        self.client.LogDbg("data is {} type is {}".format(data, type(data)))
        return data

    def update_dic_key_by_key(self, modify_key, dict_data, new_key="test"):
        """
            根据key和字典，修改key的值
            :param modify_key: 需要修改的key
            :param dict_data:修改的字典
            :param new_key:修改后的值
            :return:返回新的字典
            """
        for keys, values in dict_data.items():
            if keys == modify_key:
                dict_data[new_key] = dict_data.pop(keys)
                # dict_data[keys] = new_key
            else:
                if isinstance(values, dict):
                    for val_key, val_value in values.items():
                        # if val_value == modify_key:
                        #     update_dic_by_value(modify_key, values, new_key)
                        if val_key == modify_key:
                            self.update_dic_by_value(modify_key, values, new_key)
                        else:
                            if isinstance(val_value, dict):
                                self.update_dic_by_value(modify_key, values, new_key)

                elif isinstance(values, (list, tuple)):
                    for i in values:
                        if isinstance(i, dict):
                            for i_key, i_val in i.items():
                                # if i_val == modify_value:
                                if isinstance(i_val, dict):
                                    self.update_dic_by_value(modify_key, i_val, new_key)
                                else:
                                    self.get_from_value(modify_key, i_val, new_key)

        # print ("new dict_data is {}".format(dict_data))
        return dict_data

    def get_from_value(self, modify_value, val_list_tuple, new_value="test"):
        # 循环获取values的值
        if isinstance(val_list_tuple, (list, tuple)):
            for values in val_list_tuple:
                # 判断循环出的value的值是否为列表或者元祖
                if isinstance(values, (list, tuple)):
                    # 如果为列表或者元祖则循环获取列表或者元祖中的值
                    for i in values:
                        # 判断需要修改的值是否在循环出的值中,且i为字典
                        if isinstance(i, dict):
                            # 调用修改函数，将key的值修改为'Test'
                            self.update_dic_by_value(modify_value, i, new_value)
                        else:
                            # 否则调用获取value函数
                            self.get_value(modify_value, i)
                elif isinstance(values, dict):
                    self.update_dic_by_value(modify_value, values, new_value)

    def get_value(self, org_key, tt):
        # 循环获取values的值
        for values in tt.values():
            # 判断循环出的value的值是否为列表或者元祖
            if isinstance(values, (list, tuple)):
                # 如果为列表或者元祖则循环获取列表或者元祖中的值
                for i in values:
                    # 判断需要修改的值是否在循环出的值中,且i为字典
                    if org_key in i and isinstance(i, dict):
                        # 调用修改函数，将key的值修改为'Test'
                        self.update_dic_by_key(org_key, i)
                    else:
                        # 否则调用获取value函数
                        self.get_value(org_key, i)
            elif isinstance(values, dict):
                if org_key in values:
                    self.update_dic_by_key(org_key, values)
                else:
                    self.get_value(org_key, values)

    def update_dic_by_key(self, key, dict_data, modify_value="Test"):
        """
        根据key和字典，修改key的值
        :param key: 需要修改的key
        :param dict_data:修改的字典
        :param modify_value:需要修改的值
        :return:返回新的字典
        """
        # 判断需要修改的key是否在初始字典中，在则修改
        if key in dict_data:
            # 将key为'gg'的值修改成'Test'
            dict_data[key] = modify_value
            print(dict_data)
            # 循环字典获取到所有的key值和value值
            for keys, values in dict_data.items():
                # 判断valus值是否为列表或者元祖
                if isinstance(values, (list, tuple)):
                    # 循环获取列表中的值
                    for i in values:
                        # 判断需要修改的值是否在上一个循环出的结果中，在则修改
                        if key in i and isinstance(i, dict):
                            # 调用自身修改函数，将key的值修改成'Test'
                            self.update_dic_by_key(key, i)
                        else:
                            # 否者则调用获取value函数
                            self.get_value(key, i)
                elif isinstance(values, dict):
                    if key in values:
                        self.update_dic_by_key(key, values)
                    else:
                        for keys, values in values.items():
                            if isinstance(values, dict):
                                self.update_dic_by_key(key, values)
        else:
            # 循环获取原始字典的values值
            for keys, values in dict_data.items():
                # 判断values值是否是列表或者元祖
                if isinstance(values, (list, tuple)):
                    # 如果是列表或者元祖则循环获取里面的元素值
                    for i in values:
                        # 判断需要修改的key是否在元素中
                        if key in i:
                            # 调用修改函数修改key的值
                            self.update_dic_by_key(key, i)
                        else:
                            # 否则调用获取values的值函数
                            self.get_value(key, i)
                # 判断values值是否为字典
                elif isinstance(values, dict):
                    # 判断需要修改的key是否在values中
                    if key in values:
                        # 调用修改函数修改key的值
                        self.update_dic_by_key(key, values)
                    else:
                        # 获取values值的函数
                        self.get_value(key, values)
        return dict_data

    def dynamic_call(self, func, params):
        # 获取函数的参数签名
        signature = inspect.signature(func)

        # 从参数签名中提取参数名
        param_names = [param.name for param in signature.parameters.values()]

        # 选择符合条件的参数
        selected_params = {key: value for key, value in params.items() if key in param_names}

        # 动态调用函数，传递选定的参数
        result = func(**selected_params)

        return result

    def check_key_existence(self, my_dict, target_key):
        """
        判断字典是否包含某个key
        @param my_dict:
        @param target_key:
        @return:
        """
        # # 使用 in 运算符检查目标键是否在字典中
        # # self.client.LogDbg("In check_key_existence my_dict is {}, target_key is {}".format(my_dict, target_key))
        # if target_key in my_dict:
        #     return True
        # else:
        #     # 遍历字典的值，如果值是字典类型，则递归调用函数在下一层级的字典中继续检查
        #     for value in my_dict.values():
        #         if isinstance(value, dict):
        #             if self.check_key_existence(value, target_key):
        #                 return True
        # return False
        """
            判断字典是否包含某个key，并且该key的值非空
            @param my_dict:
            @param target_key:
            @return:
            """
        if target_key in my_dict:
            value = my_dict[target_key]
            if value:  # 检查值是否非空
                return True
        for sub_dict in my_dict.values():
            if isinstance(sub_dict, dict):
                if self.check_key_existence(sub_dict, target_key):
                    return True
        return False

    def RandomChar(self, min_num, max_num):
        Seed = "1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
        sa = []
        length = random.randint(min_num, max_num)  # 使用 random.randint() 生成随机整数
        for _ in range(length):
            sa.append(random.choice(Seed))
        random_char = ''.join(sa)
        return random_char

    def send_dingding_msg(self, result='success'):
        """
        钉钉推送相关
        :param result: 测试结果，默认为'success'
        """
        from dingtalkchatbot.chatbot import DingtalkChatbot
        ding_url = 'https://oapi.dingtalk.com/robot/send?access_token=' + dingding_token
        ding_talk = DingtalkChatbot(ding_url)
        job_name = "服务端报错"
        pos_result = ding_talk.send_text(msg="{}:\n{}".format(job_name, result))
        # print("pos_result is {}".format(pos_result))


class AutoGenFile():
    LineType_Code = 1
    LineType_Comment = 2
    LineType_MultiLineComment = 3

    def __init__(self, filePath):
        self._filePath = filePath
        self._file = None

    @property
    def filePath(self):
        return self._filePath

    @property
    def file(self):
        if self._file is None:
            self._file = open(self._filePath, 'w', encoding='utf-8')
            self._WriteHeader()
        return self._file

    def WriteLine(self, line, lineType=LineType_Code, indent=0):
        f = self.file
        indentCnt = self._BuildIndent(indent)
        if lineType == self.LineType_Code:
            f.write(f'{indentCnt}{line}\n')
        elif lineType == self.LineType_Comment:
            f.write(f'{indentCnt}# {line}\n')
        else:
            lines = [f'{indentCnt}{cnt}' for cnt in line.split('\n')]
            lines.insert(0, f'{indentCnt}"""')
            lines.append(f'{indentCnt}"""')
            f.write('\n'.join(lines) + '\n')

    def WriteCode(self, code, indent=0):
        self.WriteLine(code, self.LineType_Code, indent)

    def WriteComment(self, comment, indent=0):
        self.WriteLine(comment, self.LineType_Comment, indent)

    def WriteMultiLineComment(self, comment, indent=0):
        self.WriteLine(comment, self.LineType_MultiLineComment, indent)

    def WriteEmptyLines(self, lines=1):
        for _ in range(lines):
            self.WriteLine('', self.LineType_Code, indent=0)

    def Done(self):
        self.file.close()
        self._file = None

    @staticmethod
    def _BuildIndent(indent):
        return '    ' * indent

    def _WriteHeader(self):
        self.WriteComment("-*- coding: utf-8 -*-")
        self.WriteMultiLineComment(f"@file   {op.basename(self._filePath)}\n@brief  Auto generated by dev_tools.\n        "
                                   "Changes to this file may cause incorrect behavior and "
                                   "will be lost if the code is regenerated.")
        self.WriteEmptyLines(lines=2)

    __Dummy = None

class LuaDefCollector():
    def __init__(self, defFile):
        self._commentsMatchRe = re.compile(r'\s*--(-*)\s*([^[^\s]+)\s*')
        self.defMatchRe = re.compile(r'\s*([a-zA-Z0-9_]*)\s*=\s*("?)([0-9a-zA-Z_]+)("?),\s*(--\s*(.*))?')
        self.defFile = defFile

    def Collect(self, clsName, toPath, fileComment='', needLineSep=True):
        if not op.exists(self.defFile):
            print(f'LuaDef文件[{self.defFile}]不存在, 跳过收集')
            return

        with open(self.defFile, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        comments = []
        pyFile = AutoGenFile(toPath)
        pyFile.WriteCode(f'class {clsName}(object):')
        if fileComment:
            pyFile.WriteMultiLineComment(fileComment, indent=1)

        for line in lines:
            m = self._commentsMatchRe.match(line)
            if m:
                comment = m.group(2)
                if comment != '[[' and comment != ']]':
                    comments.append(comment)
                continue

            m = self.defMatchRe.match(line)
            if m:
                groups = m.groups()
                sameLineComment = ''
                if len(groups) == 6:
                    sameLineComment = groups[5]
                msgKey = groups[0]
                msgVal = groups[2]

                if comments:
                    pyFile.WriteEmptyLines()
                    if needLineSep:
                        pyFile.WriteComment('------------------------', indent=1)
                    for comment in comments:
                        pyFile.WriteComment(comment, indent=1)
                    del comments[:]

                code = f'{msgKey} = {groups[1]}{msgVal}{groups[3]}'
                if sameLineComment:
                    code += f'  # {sameLineComment}'

                pyFile.WriteCode(code, indent=1)

        pyFile.Done()

__BASE_DIR = op.dirname(op.abspath(__file__))
__PROJ_DIR = op.dirname((op.dirname(__BASE_DIR)))

print("__BASE_DIR is {}".format(__BASE_DIR))
print("__PROJ_DIR is {}".format(__PROJ_DIR))
# 需要扫描的目录列表
__SCAN_DIRS = [
    op.join(__PROJ_DIR, 'scCommon', 'lua', 'enum'),
]

print("__SCAN_DIRS is {}".format(__SCAN_DIRS))


def Main():
    begTime = time()
    # region 消息Id/错误Id/NotifyID 收集、转化
    print('转化lua --> python...')
    for d in __SCAN_DIRS:
        bname = op.basename(d)
        print(f'  转化 {d} 项目...')

        com_dir_name = op.join(__BASE_DIR, 'localData')
        com_lua_path = d

        print("com_dir_name is {}".format(com_dir_name))
        luaErrIdFile = op.join(com_lua_path, 'ErrorEnum.lua')
        toErrIdFile = op.join(__PROJ_DIR, 'localData', 'errDef.py')
        errIdCollector = LuaDefCollector(defFile=luaErrIdFile)
        errIdCollector.Collect(clsName='GameErrIds', toPath=toErrIdFile, fileComment='游戏错误Id定义, 从lua文件中转化')

    # endregion
    print(f'完成, 用时(ms): {(time() - begTime) * 1000}')


if __name__ == '__main__':
    Main()
    # send_dingding_msg()