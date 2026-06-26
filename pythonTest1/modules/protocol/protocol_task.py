# -*- coding: utf-8 -*-
from time import sleep, time as nowtime
import time
import re
import random
import string
import json
import openpyxl
from openpyxl import load_workbook
from openpyxl.styles import PatternFill
import copy
import os
import sys
from localData.errDef import GameErrIds
# from modules.alliance.alliance_taskset import AllianceTask
# from modules.city.city_task import CityTask
from modules.cheat.cheat_task import CheatTask
from modules.login.comAow import LoginCom
# from modules.barrier.barrier_task import BarrierTask
from modules.lord.lord_task import LordTask
from modules.pveBattle.championship_task import ChampionshipTask

# from modules.army.army_task import ArmyTask
# from modules.shop.shop_task import ShopTask
# from modules.scene.scene_task import SceneTask
# from modules.task.task_task import TaskTask
# from modules.account.account_task import AccountTask
# from modules.radar.radar_task import RadarTask
# from modules.arena.arena_task import ArenaTask
# from modules.hero.hero_task import HeroTask

# 获取当前文件所在的目录
current_directory = os.path.dirname(os.path.abspath(__file__))
current_path = os.path.dirname(__file__)
ALL_ERR_LIST = GameErrIds.__dict__.values()
ALL_USER_RUN_EXCEL = {}  # 全局变量，记录各个用户对应的excel
EXCEL_DATA = {}
GET_EXCEL_DATA_FINISH = False  # 是否已获取数据


class ProtocolTaskSet():
    def __init__(self, client):
        self.client = client
        self.user_id = []  # 龙腾ID，不填则默认使用登录账号
        self.cmd_ids = []  # 协议模块ID
        self.msg_ids = []  # 协议ID,从excel文档根据每个sheet进行获取，对应文档中的"msgId"字段
        self.is_used = []  # 是否运行,从excel文档根据每个sheet进行获取，对应文档中的"isUsed"字段
        self.is_received = []  # 是否接收返回的请求信息,从excel文档根据每个sheet进行获取，对应文档中的"isReceived"字段
        self.msg_pkt = []  # 参数，pkt,从excel文档根据每个sheet进行获取，对应文档中的"参数"字段
        self.msg_expected = []  # 期望值，根据输入的参数，期望返回的结果，对应文档中的"参数"字段 Errs_id
        self.result = []  # 协议接口实际测试结果与期望的是否一致
        self.res_pkt = []  # 协议接口实际返回结果
        self.write_log = []  # 写日志
        self.is_ran = []  # 是否已经运行过，已经运行过，则从下面开始执行
        self.is_re_login = []  # 是否要重新登录(部分作弊命令使用后，需要重登)
        self.sleep_time = []  # 等待时间
        self.res_var = []  # 返回变量
        self.var_dic = {}  # 变量字典
        self.fun_var_json = {}  # 变量函数字典
        self.case_len = 0  # 每个sheet中的用例数
        self.uid = 0  # 保存登录的账号uid
        self.recruit_result = {}  # 招募结果
        self.log_recruit_result = False  # 记录招募结果

        # 读取excel中的运行分页值
        self.control_sheet_name = "运行"  # excel中的运行控制分页
        # self.excel_col_runTaskList = 0           # excel中runTaskList对应的列值
        # self.excel_col_onPreAddItem = 0          # excel中runTaskList对应的列值
        # self.excel_col_onPreCheat = 0            # excel中onPreCheat对应的列值
        # self.excel_col_RunTimes = 0              # excel中onRunTimes对应的列值
        # self.excel_col_funVar = 0                # excel中funVar对应的列值
        self.excel_run_task_begin_row = 3  # excel中运行设置开始的行数

        # 读取excel中的列值，对应的列值(从0开始)
        self.excel_col_user_id = 0  # excel中robotUserId
        self.excel_col_cmd_module = 0  # excel中cmdModule对应的列值
        self.excel_col_msg_id = 0  # excel中msgId对应的列值
        self.excel_col_is_used = 0  # excel中isUsed对应的列值
        self.excel_col_is_received = 0  # excel中isReceived对应的列值
        self.excel_col_pkt = 0  # excel中pkt对应的列值
        # self.excel_col_json_to_switch = 0         # excel中pkt对应的json是否要进行转换,对应的列值，为0，则不转换
        self.excel_col_expect_errs_id = 0  # excel中期望返回的错误码ID "Errs_id" 对应的列值
        # self.excel_col_write_log = 0              # excel中写日志对应的列值
        self.excel_col_is_ran = 0  # excel中是否已运行对应的列值
        self.excel_col_is_re_login = 0  # excel中是否要重新登录对应的列值
        self.excel_col_sleep_time = 0  # excel中等待时间对应的列值
        self.excel_col_res_var = 0  # excel中取返回值
        self.excel_col_write_log = 0  # excel中写日志

        # 将结果写入excel，对应excel中的列值(从0开始)
        self.excel_col_actual_errs_id = 0  # excel中实际返回的错误码ID "实际返回错误码" 对应的列值
        self.excel_col_result = 0  # excel中测试结果是否通过，对应的列值
        self.excel_col_res = 0  # excel中接口测试返回结果，对应的列值
        self.excel_begin_row = 2  # excel中写入结果的开始行

        # 新增属性
        self.run_case_sheet_list = []  # 运行的协议列表
        self.run_times = 0  # 运行次数
        self.add_item_list = []  # 作弊增加物品
        self.cheat_list = []  # 作弊命令列表
        self.file_name = None  # 生成的excel名称

        # projectPath = Path(__file__).absolute().parent.parent
        # auto_log_directory = projectPath / "logs"
        # auto_log_file_path = os.path.join(auto_log_directory, f"auto_log_{int(time.time())}.log")
        # self.client.LogDbg("auto_log_file_path  is {}".format(auto_log_file_path ))
        # print("auto_log_file_path is {}".format(auto_log_file_path))
        # self.log_auto = Logger(filename=auto_log_file_path, level="debug", clientName=self.uid).logger
        # print(self.client.log_dbg is self.log_auto)
        # self.log_auto.info("1111111111")
        self.login = LoginCom(self)

    def ProtocolInit(self):
        # 获取相关的配置
        # protocol_model_file = self.cfg.get("ProtocolModelFile")
        # 设置uid
        self.uid = self.client.uid
        global ALL_USER_RUN_EXCEL
        self.client.LogDbg("ALL_USER_RUN_EXCEL is {}".format(ALL_USER_RUN_EXCEL))
        if ALL_USER_RUN_EXCEL.get(str(self.client.client_id)):
            self.client.LogDbg("ALL_USER_RUN_EXCEL.get(str(self.client.client_id)) is {}".format(
                ALL_USER_RUN_EXCEL.get(str(self.client.client_id))))
            self.copy_excel(ALL_USER_RUN_EXCEL.get(str(self.client.client_id)))
        else:
            self.copy_excel(self.client.task_cfg.get("ProtocolTaskSet").get("ProtocolModelFile"))
        self.control_sheet_name = self.client.task_cfg.get("ProtocolTaskSet").get("ProtocolSheetName")
        # self.client.LogDbg("self.control_sheet_name is {}".format(self.control_sheet_name))
        self.get_control_value(self.control_sheet_name)
        # self.KillTeddy("Test")
        cheat_task = self.client.cheat_task

        # 前置作弊命令
        for cheat_cmd_str in self.cheat_list:
            cheat_cmd = cheat_cmd_str.split(",", 1)
            self.client.LogDbg("cheat_cmd is {} len is {}".format(cheat_cmd, len(cheat_cmd)))
            if len(cheat_cmd) == 2:
                cheat_command = cheat_cmd[0]
                cheat_cmd_param = cheat_cmd[1]
                self.client.LogDbg("protocol send_cheat_command")
                cheat_task.send_cheat_command(command=cheat_command, param=cheat_cmd_param)
            else:
                self.client.LogDbg("protocol send_command")
                cheat_command = cheat_cmd[0]
                cheat_task.send_command(cheat_command)

        # 前置添加物品
        for add_item in self.add_item_list:
            item_id = int(add_item.split(",")[0])
            item_account = int(add_item.split(",")[1])
            cheat_common_task = self.client.cheat_task
            cheat_common_task.addItems(item_id=item_id, item_account=item_account)

    # endregion

    def copy_excel(self, template_excel_path):
        """
        复制excel
        :param template_excel_path:
        """
        # 获取当前脚本所在目录
        script_directory = os.path.dirname(os.path.abspath(__file__))
        absolute_path = os.path.join(script_directory, template_excel_path)
        # self.client.LogDbg("absolute_path is {}".format(absolute_path))

        name_time = time.strftime('%Y-%m-%d_%H-%M-%S')
        self.file_name = str(self.uid) + "_" + name_time + '.xlsx'
        new_excel_path = current_path + "/" + self.file_name

        if os.path.exists(absolute_path):
            source_workbook = openpyxl.load_workbook(absolute_path)
            # self.client.LogDbg("source_workbook is {}".format(source_workbook))
        else:
            self.client.LogDbg("File not found")

        destination_workbook = openpyxl.Workbook()

        # 复制每个工作表
        for sheet_name in source_workbook.sheetnames:
            # 通过指定工作表的名称来选择要操作的工作表
            source_sheet = source_workbook[sheet_name]
            new_sheet = destination_workbook.create_sheet(title=sheet_name)

            # 复制工作表数据
            # iter_rows()：该方法用于遍历工作表中的行，它返回一个生成器对象，每次迭代时返回一行的单元格对象
            for row in source_sheet.iter_rows(min_row=1, max_row=source_sheet.max_row, min_col=1,
                                              max_col=source_sheet.max_column):
                # 从 row 这个单元格对象的集合中提取每个单元格的值，并将这些值存储在一个新的列表 new_row 中
                # cell 是 row 中的每个单元格对象，cell.value 则是获取该单元格中的实际数据
                new_row = [cell.value for cell in row]
                # 将 new_row 这个列表作为新的一行添加到 new_sheet 工作表中
                new_sheet.append(new_row)

        # 删除默认创建的空白 sheet(因为新建工作表对象时会默认创建Sheet分页)
        destination_workbook.remove(destination_workbook['Sheet'])

        # 保存新的 Excel 文件
        destination_workbook.save(new_excel_path)

    def get_column_index(self, sheet, column_name):
        """
        获取列的索引
        """
        column_index = None
        for row in sheet.iter_rows(min_row=1, max_row=1, min_col=1):
            for cell in row:
                if cell.value == column_name:
                    column_index = cell.column
                    break
            if column_index is not None:
                break
        return column_index

    def get_control_value(self, sheet_name):
        """
        获取控制值
        """
        file_name = "/" + self.file_name
        workbook = openpyxl.load_workbook(current_path + file_name, read_only=False)
        control_sheet = workbook[sheet_name]

        run_task_list_col = self.get_column_index(control_sheet, "runTaskList")
        run_times_col = self.get_column_index(control_sheet, "RunTimes")
        # 运行页标识可用的函数变量
        fun_var_col = self.get_column_index(control_sheet, "funVar")

        run_task_list_str = control_sheet.cell(row=self.excel_run_task_begin_row, column=run_task_list_col).value
        self.run_times = control_sheet.cell(row=self.excel_run_task_begin_row, column=run_times_col).value

        if fun_var_col:
            fun_var_value = control_sheet.cell(row=self.excel_run_task_begin_row, column=fun_var_col).value
            if fun_var_value and isinstance(fun_var_value, str):
                try:
                    self.fun_var_json = json.loads(fun_var_value)
                    self.client.LogDbg("运行页标识可用的函数变量:fun_var_json is {}".format(self.fun_var_json))
                except json.decoder.JSONDecodeError as e:
                    # 处理解析错误
                    self.client.LogDbg(f"Error decoding JSON: {e}")
            else:
                # 处理 fun_var_value 为空或不是字符串的情况
                self.client.LogDbg("fun_var_value is empty or not a string.")
            # if fun_var_value:
            #     self.fun_var_json = json.loads(fun_var_value)
            #     self.client.LogDbg("fun_var_json is {}".format(self.fun_var_json))

        # 将运行页指定的运行分页名称填入运行任务列表
        self.run_case_sheet_list = run_task_list_str.split(";")
        self.client.LogDbg("run_times is {}".format(self.run_times))
        # self.client.LogDbg("run_case_sheet_list is {}".format(self.run_case_sheet_list))
        # self.client.LogDbg("add_item_list is {}".format(self.add_item_list))
        # self.client.LogDbg("cheat_list is {}".format(self.cheat_list))

    def get_value_from_excel(self, sheet_name):
        """
        传入excel的sheet_name，sheet_name的值对应的就是协议模块的值
        :param sheet_name: 协议模块值
        """
        global EXCEL_DATA
        global GET_EXCEL_DATA_FINISH
        self.client.LogDbg("Run in get_value_from_excel sheet_name is {}".format(sheet_name))
        begin_time = nowtime()
        if self.client.client_id == 1:
            user_id = []
            cmd_ids = []
            msg_ids = []
            is_used = []
            is_received = []
            is_ran = []
            is_re_login = []
            msg_pkt = []
            msg_expected = []
            sleep_time = []
            res_var = []
            write_log = []

            file_name = "/" + self.file_name
            # self.client.LogDbg("file_name is {}".format(file_name))
            workbook = load_workbook(current_path + file_name, read_only=True, data_only=True)
            protocol_sheet = workbook[sheet_name]
            # self.client.LogDbg("protocol_sheet is {}".format(protocol_sheet))

            self.excel_col_user_id = self.get_column_index(protocol_sheet, "robotUserId")
            self.excel_col_cmd_module = self.get_column_index(protocol_sheet, "cmdModule")
            self.excel_col_msg_id = self.get_column_index(protocol_sheet, "msgId")
            self.excel_col_is_used = self.get_column_index(protocol_sheet, "isUsed")
            self.excel_col_is_received = self.get_column_index(protocol_sheet, "isReceived")
            self.excel_col_pkt = self.get_column_index(protocol_sheet, "pkt")
            self.excel_col_expect_errs_id = self.get_column_index(protocol_sheet, "expectErrId")

            self.excel_col_actual_errs_id = self.get_column_index(protocol_sheet, "returnErrId")
            self.excel_col_result = self.get_column_index(protocol_sheet, "isPass")
            self.excel_col_res = self.get_column_index(protocol_sheet, "returnResult")

            self.excel_col_is_ran = self.get_column_index(protocol_sheet, "isRan")
            self.excel_col_is_re_login = self.get_column_index(protocol_sheet, "isReLogin")
            self.excel_col_sleep_time = self.get_column_index(protocol_sheet, "sleepTime")
            self.excel_col_res_var = self.get_column_index(protocol_sheet, "resVar")
            self.excel_col_write_log = self.get_column_index(protocol_sheet, "writeLog")

            EXCEL_DATA["excel_col_actual_errs_id"] = self.get_column_index(protocol_sheet, "returnErrId")
            EXCEL_DATA["excel_col_result"] = self.get_column_index(protocol_sheet, "isPass")
            EXCEL_DATA["excel_col_res"] = self.get_column_index(protocol_sheet, "returnResult")
            EXCEL_DATA["excel_col_is_ran"] = self.get_column_index(protocol_sheet, "isRan")

            # self.client.LogDbg("self.excel_col_msg_id is {}".format(self.excel_col_msg_id))
            # self.client.LogDbg("self.excel_col_is_used is {}".format(self.excel_col_is_used))
            # self.client.LogDbg("excel_begin_row is {}".format(self.excel_begin_row+1))
            # self.client.LogDbg("protocol_sheet.max_row is {}".format(protocol_sheet.max_row + 1))

            # self.client.LogDbg("protocol_sheet.max_row 111 is {}".format(protocol_sheet.max_row + 1))
            for row in range(self.excel_begin_row + 1, protocol_sheet.max_row + 1):
                if protocol_sheet.cell(row=row, column=self.excel_col_cmd_module).value:
                    cmd_ids.append(protocol_sheet.cell(row=row, column=self.excel_col_cmd_module).value)
                else:
                    cmd_ids.append(sheet_name)
                self.client.LogDbg("cmd_ids is {}".format(cmd_ids))
                user_id.append(protocol_sheet.cell(row=row, column=self.excel_col_user_id).value)
                msg_ids.append(protocol_sheet.cell(row=row, column=self.excel_col_msg_id).value)
                # self.client.LogDbg(
                #     "self.msg_ids is {}".format(protocol_sheet.cell(row=row, column=self.excel_col_msg_id).value))
                # self.client.LogDbg("self.excel_col_is_used is {}".format(
                #     protocol_sheet.cell(row=row, column=self.excel_col_is_used).value))
                if protocol_sheet.cell(row=row, column=self.excel_col_is_used).value:
                    is_used.append(1)
                else:
                    is_used.append(0)
                # self.client.LogDbg("self.excel_col_is_received is {}".format(self.excel_col_is_received))
                if protocol_sheet.cell(row=row, column=self.excel_col_is_received).value == 0:
                    is_received.append(int(protocol_sheet.cell(row=row, column=self.excel_col_is_received).value))
                else:
                    is_received.append(1)
                # self.client.LogDbg("self.excel_col_is_received is {}".format(
                #     protocol_sheet.cell(row=row, column=self.excel_col_is_received).value))
                self.client.LogDbg(
                    "self.excel_col_pkt is {}".format(protocol_sheet.cell(row=row, column=self.excel_col_pkt).value))
                
                self.client.LogDbg("这里是转换协议内容前{}".format(cmd_ids))
                
                pkt_json = json.loads(protocol_sheet.cell(row=row, column=self.excel_col_pkt).value.encode("utf-8"))
                
                self.client.LogDbg("这里是转换协议内容后 {}".format(pkt_json))
                
                is_ran.append(protocol_sheet.cell(row=row, column=self.excel_col_is_ran).value)
                is_re_login.append(protocol_sheet.cell(row=row, column=self.excel_col_is_re_login).value)
                # self.client.LogDbg("self.sleep_time is {}".format(self.excel_col_sleep_time))
                sleep_time_cell = protocol_sheet.cell(row=row, column=self.excel_col_sleep_time)
                sleep_time_cell_value = sleep_time_cell.value if sleep_time_cell.value is not None else 0
                # self.client.LogDbg("sleep_time_cell_value is {}".format(sleep_time_cell_value))
                sleep_time.append(sleep_time_cell_value)

                res_var_cell = protocol_sheet.cell(row=row, column=self.excel_col_res_var)
                res_var_cell_value = res_var_cell.value.encode("utf-8") if res_var_cell.value is not None else ""
                # self.client.LogDbg("res_var_cell_value is {}".format(res_var_cell_value))
                if res_var_cell_value:
                    res_var_json = json.loads(res_var_cell_value.encode("utf-8"))
                else:
                    res_var_json = {}
                res_var.append(res_var_json)
                msg_pkt.append(pkt_json)
                expect_errs_cell = protocol_sheet.cell(row=row, column=self.excel_col_expect_errs_id)
                expect_errs_cell_value = expect_errs_cell.value if expect_errs_cell.value is not None else 0
                self.client.LogDbg("expect_errs_cell_value.cell is {}".format(expect_errs_cell_value))
                msg_expected.append(expect_errs_cell_value)

                column_exists = self.excel_col_write_log <= protocol_sheet.max_column
                # write_log_cell = protocol_sheet.cell(row=row, column=self.excel_col_write_log)
                if column_exists:
                    write_log_cell = protocol_sheet.cell(row=row, column=self.excel_col_write_log)
                    write_log_cell_value = write_log_cell.value if write_log_cell.value is not None else 0
                    # self.client.LogDbg("write_log_cell_value.cell is {}".format(write_log_cell_value))
                    write_log.append(write_log_cell_value)
                else:
                    self.client.LogDbg("Column {} does not exist. Defaulting to 0.".format(self.excel_col_write_log))
                    write_log.append(0)
            self.client.LogDbg("msg id is {}, msg_pkt is {}, msg_expected is {}".format(msg_ids, msg_pkt, msg_expected))
            EXCEL_DATA["user_id"] = user_id
            EXCEL_DATA["cmd_ids"] = cmd_ids
            EXCEL_DATA["msg_ids"] = msg_ids
            EXCEL_DATA["is_used"] = is_used
            EXCEL_DATA["is_received"] = is_received
            EXCEL_DATA["msg_pkt"] = msg_pkt
            EXCEL_DATA["msg_expected"] = msg_expected
            EXCEL_DATA["is_ran"] = is_ran
            EXCEL_DATA["is_re_login"] = is_re_login
            EXCEL_DATA["sleep_time"] = sleep_time
            EXCEL_DATA["res_var"] = res_var
            EXCEL_DATA["write_log"] = write_log
            GET_EXCEL_DATA_FINISH = True
        else:
            while not GET_EXCEL_DATA_FINISH:
                self.client.LogDbg("Wait to get excel data")
                sleep(1)

        self.user_id = EXCEL_DATA.get("user_id")
        self.cmd_ids = EXCEL_DATA.get("cmd_ids")
        self.msg_ids = EXCEL_DATA.get("msg_ids")
        self.is_used = EXCEL_DATA.get("is_used")
        self.is_received = EXCEL_DATA.get("is_received")
        self.msg_pkt = EXCEL_DATA.get("msg_pkt")
        self.msg_expected = EXCEL_DATA.get("msg_expected")
        self.is_ran = EXCEL_DATA.get("is_ran")
        self.is_re_login = EXCEL_DATA.get("is_re_login")
        self.sleep_time = EXCEL_DATA.get("sleep_time")
        self.res_var = EXCEL_DATA.get("res_var")
        self.write_log = EXCEL_DATA.get("write_log")
        self.case_len = len(self.msg_ids)
        used_time = nowtime() - begin_time
        # self.client.LogDbg("used_time is {}".format(used_time))

        # 初始化一些值
        self.excel_col_actual_errs_id = EXCEL_DATA.get("excel_col_actual_errs_id")
        self.excel_col_result = EXCEL_DATA.get("excel_col_result")
        self.excel_col_res = EXCEL_DATA.get("excel_col_res")
        self.excel_col_is_ran = EXCEL_DATA.get("excel_col_is_ran")

    def write_result_to_excel(self, sheet_name, res_errs_id_list, result_list, success_res_list, is_ran_list):
        """
        将结果写入到excel
        :param sheet_name: 本次测试的协议
        :param res_errs_id_list: 返回的错误码
        :param result_list: 返回的结果 成功success 失败failed
        :param success_res_list: 接口请求的返回值
        :param is_ran_list: 重写是否运行
        """
        global ALL_USER_RUN_EXCEL
        file_name = "/" + self.file_name
        file_path = current_path + file_name
        workbook = load_workbook(file_path)  # 打开工作簿
        new_worksheet = workbook[sheet_name]  # 获取工作簿中的表格
        self.client.LogDbg(
            "self.excel_begin_row is {} len(result_list) + 2 is {}".format(self.excel_begin_row, len(result_list) + 2))

        red_fill = PatternFill(start_color='FFFF0000', end_color='FFFF0000', fill_type='solid')

        if result_list:
            for i in range(self.excel_begin_row, len(result_list) + self.excel_begin_row):
                # 有内容则写入，没内容则不写
                column_id = i + 1
                if result_list[i - self.excel_begin_row]:
                    new_worksheet.cell(row=column_id, column=self.excel_col_actual_errs_id,
                                       value=res_errs_id_list[i - self.excel_begin_row])

                    new_worksheet.cell(row=column_id, column=self.excel_col_result,
                                       value=result_list[i - self.excel_begin_row])
                    if result_list[i - self.excel_begin_row] == "failed":
                        new_worksheet.cell(row=column_id, column=self.excel_col_result).fill = red_fill
                    new_worksheet.cell(row=column_id, column=self.excel_col_res,
                                       value=success_res_list[i - self.excel_begin_row])
                    new_worksheet.cell(row=column_id, column=self.excel_col_is_ran,
                                       value=is_ran_list[i - self.excel_begin_row])

        workbook.save(file_path)
        self.client.LogDbg("current_path is {}".format(current_path))
        ALL_USER_RUN_EXCEL[str(self.client.client_id)] = file_path
        # self.client.LogDbg("ALL_USER_RUN_EXCEL is {}".format(ALL_USER_RUN_EXCEL))

    # region 发送并接收
    def SendAndRecvMsg(self):
        lord_task = self.client.lord_task
        run_times = self.run_times
        client_user_id = ""
        is_re_login = 0
        out_for_begin_time = nowtime()
        # 循环执行要运行的分页
        for run_case_sheet in self.run_case_sheet_list:
            success_res_list = []
            result_list = []
            res_err_list = []
            write_log_list = []  # 保存要写的日志信息
            is_ran_result = []
            sheet_name = run_case_sheet
            # self.client.LogDbg("This sheet_name is {}".format(sheet_name))
            # 获取运行页内的所有信息
            self.get_value_from_excel(sheet_name)
            self.client.LogDbg("分页中的用例数:self.case_len is {}".format(self.case_len))
            while run_times != 0:
                self.client.LogDbg("运行次数为:Now run_times is {}".format(run_times))
                # 获取运行可能会用到的函数
                self.get_fun_var(self.fun_var_json)
                for i in range(0, self.case_len):
                    # 获取龙腾id
                    user_id = self.user_id[i]
                    if self.cmd_ids[i] != "if":
                        # 协议模块id
                        cmd_id = str(self.cmd_ids[i])
                    else:
                        cmd_id = self.cmd_ids[i]
                    # region pkt传参数调试
                    self.client.LogDbg("参数:pkt_json is {}".format(self.msg_pkt[i]))
                    # 创建对象的深拷贝：复制一个包含嵌套结构（如列表、字典等）的对象，并且希望修改新对象时不会影响原始对象时
                    pkt_temp_dic = copy.deepcopy(self.msg_pkt[i])
                    pkt_temp = str(pkt_temp_dic)
                    pk_org_str = pkt_temp
                    # self.client.LogDbg("***run_times is {} i is {}".format(run_times, i))
                    if "${" in pkt_temp:
                        # 从字符串中提取所有匹配指定模式的子串
                        var_list = re.findall(r"\${(.+?)}", pkt_temp)
                        self.client.LogDbg("var_list is {}".format(var_list))
                        pkt_org = pkt_temp_dic
                        for var_str in var_list:
                            # var_value = res_key_dic.get(var_str)
                            self.client.LogDbg("self.var_dic *** is {}".format(self.var_dic))
                            self.client.LogDbg("var_str *** is {}".format(var_str))
                            var_value = self.var_dic.get(str(var_str))
                            self.client.LogDbg("var_value *** is {} type is {}".format(var_value, type(var_value)))
                            replace_str = "${" + var_str + "}"
                            pkt_org = self.client.common_fun.update_dic_key_by_key(replace_str, pkt_org, var_value)
                            self.client.LogDbg("pkt_org 2 is {}".format(pkt_org))
                            pkt_org = self.client.common_fun.update_dic_by_value(replace_str, pkt_org, var_value)
                        pkt = pkt_org
                        self.client.LogDbg("After modify pkt is {} type is {}".format(pkt_org, type(pkt_org)))
                    else:
                        pkt = self.msg_pkt[i]
                    # self.client.LogDbg("msg_ids is {}".format(self.msg_ids[i]))
                    if self.msg_ids[i] not in [">", "<", "=", ">=", "<=", "!="]:
                        msg_id = str(int(self.msg_ids[i]))
                    else:
                        msg_id = self.msg_ids[i]
                    # 获取该条用例是否运行变量
                    is_used = self.is_used[i]
                    is_received = self.is_received[i]
                    expected = self.msg_expected[i]
                    is_ran = self.is_ran[i]
                    is_re_login = self.is_re_login[i]
                    sleep_time = self.sleep_time[i]
                    res_value = self.res_var[i]
                    write_log = self.write_log[i]
                    if not is_ran:
                        # 如果user_id有值，则需要切换账号运行指定账号（也就是excel中的robotUserId字段的值）
                        if user_id and user_id != self.client.user:
                            self.client.LogDbg("user_id is {}".format(user_id))
                            client_user_id = user_id
                            break
                        else:
                            if is_used:
                                # 判断是否有关键字if
                                if cmd_id != "if":
                                    if is_received:
                                        self.client.LogDbg("SendAndRecv 协议名称:{}协议id:{}".format(cmd_id, msg_id))
                                        if "." in cmd_id:
                                            module_str = cmd_id.split(".")[0]
                                            if "cheat" in module_str:
                                                # 拿到对应作弊方法名
                                                cmd_str = cmd_id.split(".")[1]
                                                self.client.LogDbg("作弊方法:{}".format(cmd_str))
                                                # 拿到作弊模块类
                                                cheat_task = self.client.cheat_task
                                                # 直接根据作弊方法名和请求数据发送作弊指令，获取返回中的json
                                                cheat_res = cheat_task.curl_cheat(cmd_str, pkt)
                                                # 根据请求的返回内容判断是否操作成功
                                                if cheat_res.get("msg") == "success":
                                                    error_code = 0
                                                else:
                                                    error_code = 1
                                                rec_result = cheat_res
                                            elif "Task" in module_str:
                                                class_name, method_name = cmd_id.split(".")

                                                self.client.LogDbg(
                                                    "class_name is {}, method_name is {}".format(class_name,
                                                                                                 method_name))
                                                module_task_dic = {
                                                    # "AllianceTask": AllianceTask(self.client),
                                                    # "CityTask": CityTask(self.client),
                                                    "CheatTask": CheatTask(self.client),
                                                    # "BarrierTask": BarrierTask(self.client),
                                                    "LordTask": LordTask(self.client),
                                                    "ChampionshipTask":ChampionshipTask(self.client)
                                                    # "ArmyTask": ArmyTask(self.client),
                                                    # "ShopTask": ShopTask(self.client),
                                                    # "SceneTask": SceneTask(self.client),
                                                    # "TaskTask": TaskTask(self.client),
                                                    # "AccountTask": AccountTask(self.client),
                                                    # "RadarTask": RadarTask(self.client),
                                                    # "ArenaTask": ArenaTask(self.client),
                                                    # "HeroTask": HeroTask(self.client),
                                                }
                                                module_task = module_task_dic.get(module_str)
                                                # 动态调用类的方法。getattr 的第一个参数是对象，第二个参数是要获取的属性或方法名（字符串形式）
                                                # 需要确保目标方法是类方法
                                                method = getattr(module_task, method_name)
                                                self.client.LogDbg("pkt is {}")
                                                args = [value for key, value in pkt.items()]
                                                kwargs = pkt
                                                self.client.LogDbg("args is {}, kwargs is {}".format(args, kwargs))
                                                # sprotoClient文件中，找到该对象self.common_fun定义，转到common文件，找到dynamic_call方法

                                                rec_result = self.client.common_fun.dynamic_call(method, pkt)
                                                error_code = 0
                                                self.client.LogDbg("module_str is {}".format(module_str))
                                        
                                        # 暴力改名写法，已在对应模块重写
                                        # elif cmd_id == "rename":
                                        #     proto_name = cmd_id
                                        #     self.client.LogDbg(
                                        #         "协议名proto_name is {} 内容pkt is {}".format(proto_name, pkt))
                                        #     # sproto_type, proto_name, rec_session, rec_result, error_code = self.client.SendAndRecv(
                                        #     #     protoName=proto_name,
                                        #     #     msg=pkt,
                                        #     #     ignoreErrs=ALL_ERR_LIST)
                                        #     # sprotoClient文件中的SendAndRecv方法直接发送协议名和协议内容
                                        #     rename_id = self.client.rename_id
                                        #     pkt = {
                                        #             "items2use" : {},
                                        #             "name" : str(rename_id)
                                        #           }
                                        #     res_pkt, sproto_info = self.client.SendAndRecv(
                                        #         protoName=proto_name,
                                        #         msg=pkt,
                                        #         ignoreErrs=ALL_ERR_LIST)
                                        #     sproto_name = sproto_info.get("sproto_name")
                                        #     rec_result = res_pkt.get("result")
                                        #     error_code = res_pkt.get("err")
                                        #     self.client.LogDbg(
                                        #         "{}:{}result is {}, error_code is {}".format(sproto_name, pkt,
                                        #                                                      rec_result, error_code))
                                        else:
                                            proto_name = cmd_id
                                            self.client.LogDbg(
                                                "协议名proto_name is {} 内容pkt is {}".format(proto_name, pkt))
                                            # sproto_type, proto_name, rec_session, rec_result, error_code = self.client.SendAndRecv(
                                            #     protoName=proto_name,
                                            #     msg=pkt,
                                            #     ignoreErrs=ALL_ERR_LIST)
                                            # sprotoClient文件中的SendAndRecv方法直接发送协议名和协议内容
                                            res_pkt, sproto_info = self.client.SendAndRecv(
                                                protoName=proto_name,
                                                msg=pkt,
                                                ignoreErrs=ALL_ERR_LIST)
                                            sproto_name = sproto_info.get("sproto_name")
                                            rec_result = res_pkt.get("result")
                                            error_code = res_pkt.get("err")
                                            self.client.LogDbg(
                                                "{}:{}result is {}, error_code is {}".format(sproto_name, pkt,
                                                                                             rec_result, error_code))
                                        res_err_int = int(error_code)
                                        # 返回值获取调试
                                        if error_code == 0:
                                            success_res = str(rec_result)
                                            if res_value:
                                                self.client.LogDbg(
                                                    "run_times is {} i is {}, res_value is {} self.var_dic is {} ".format(
                                                        run_times, i,
                                                        res_value, self.var_dic))
                                                self.get_respond_value_from_json_path(rec_result, res_value)
                                            self.client.LogDbg(
                                                "run times is {} *** self.var_dic is {} i is {}".format(run_times,
                                                                                                        self.var_dic,
                                                                                                        i))
                                        else:
                                            # # 返回值不是0，先杀掉 调试
                                            # self.KillTeddy("Test")
                                            success_res = str(rec_result)

                                        if expected:
                                            expected = int(expected)
                                        else:
                                            expected = 0
                                        if res_err_int == expected:
                                            result = "success"
                                        else:
                                            result = "failed"
                                            # self.client.LogDbg("{} the type is {}".format(expected, type(expected)))
                                            # self.client.LogDbg("{} the resPkt['err'] is {}".format(res_err_int, type(res_err_int)))
                                        # self.client.LogDbg("write_log is *********{}".format(write_log))
                                        if write_log:
                                            self.client.LogDbg("rec_result is {}".format(rec_result))
                                            self.log_recruit_result = True
                                            if proto_name in ["recruitOne", "recruitMultiple"]:
                                                log_key = "cfgId"
                                                log_value = "num"
                                                self.extract_recruit_data(rec_result, log_key, log_value)
                                                self.client.LogDbg("After {} recruit item info is {}".format(cmd_id,
                                                                                                             self.recruit_result))
                                            elif proto_name in ["fateWheelDrawOne", "fateWheelDrawMutil"]:
                                                log_key = "cfgId"
                                                log_value = "num"
                                                self.extract_fateWheelDraw_data(rec_result, log_key, log_value)
                                                self.client.LogDbg("After {} recruit item info is {}".format(cmd_id,
                                                                                                             self.recruit_result))

                                        success_res_list.append(success_res)
                                        result_list.append(result)
                                        # if write_log:
                                        #     self.LogDbg("write_log is {}".format(write_log))
                                        #     write_log_list.append(write_log)
                                        #     self.LogDbg("write_log_list is {}".format(write_log_list))
                                        res_err_list.append(res_err_int)
                                    else:
                                        proto_name = cmd_id
                                        self.client.LogDbg("proto_name is {} pkt is {}".format(proto_name, pkt))
                                        self.client.Send(
                                            protoName=proto_name,
                                            msg=pkt,
                                        )
                                        # 没接收的时候，补充返回结果为空
                                        success_res_list.append("not receive")
                                        result_list.append("success")
                                        res_err_list.append("not receive")
                                    # after_compare_result = compare_data_task.check_mem_redis(table_type=2)
                                    # self.LogDbg("after test after_compare_result is {}".format(after_compare_result))
                                else:
                                    # 控制语句
                                    self.client.LogDbg(
                                        "cmd_id is {} msg_id is {}, pkt is {}".format(cmd_id, msg_id, pkt))
                                    pkt_key = pkt.keys()[0]
                                    pkt_compare_value = pkt.values()[0]
                                    # if pkt_key:
                                    self.client.LogDbg(
                                        "pkt_key is {} pkt_value is {}".format(pkt_key, pkt_compare_value))
                                    if pkt_key:
                                        pkt_temp = str(pkt_key)
                                        if "${" in pkt_temp:
                                            var_list = re.findall(r"\${(.+?)}", pkt_temp)
                                            # var_list = re.findall(r"\${(.+?)}", pkt_key)
                                            self.client.LogDbg("var_list is {}".format(var_list))
                                            key_str = var_list[0]
                                            pkt_value = self.var_dic.get(str(key_str))
                                            self.client.LogDbg("pkt_value *** is {}".format(pkt_value))
                                        else:
                                            pkt_value = pkt_key
                                    else:
                                        pkt_value = pkt_key
                                        # pkt_key = ""
                                    if msg_id == ">":
                                        compare_result = pkt_value > pkt_compare_value
                                    elif msg_id == "<":
                                        compare_result = pkt_value < pkt_compare_value
                                    elif msg_id == "=":
                                        compare_result = pkt_value == pkt_compare_value
                                    elif msg_id == ">=":
                                        compare_result = pkt_value >= pkt_compare_value
                                    elif msg_id == "<=":
                                        compare_result = pkt_value <= pkt_compare_value
                                    elif msg_id == "!=":
                                        compare_result = pkt_value != pkt_compare_value
                                    else:
                                        compare_result = False
                                    self.client.LogDbg(
                                        "msg_id is {} compare_result is {} pkt_value is {}, pkt_compare_value is {}".format(
                                            msg_id, compare_result, pkt_value, pkt_compare_value))
                                    result_dic = {}
                                    result_dic["result"] = compare_result
                                    result_dic["expression"] = str(pkt_key) + msg_id + str(pkt_compare_value)
                                    # result_dic[key_str] = pkt_value
                                    self.client.LogDbg("result_dic is {}".format(result_dic))
                                    success_res_list.append(str(result_dic))
                                    result_list.append("success")
                                    res_err_list.append(compare_result)
                                    if compare_result:
                                        self.is_used[i + 1] = 0

                            else:
                                success_res_list.append("not run")
                                result_list.append("success")
                                res_err_list.append("not run")
                                # 增加比较结果的写入

                            # 不管是否调用、是否返回，遍历过则isRan为1
                            is_ran_result.append("1")
                            # 是否有等待时间
                            if sleep_time:
                                sleep(sleep_time)
                                self.client.LogDbg("Sleep {} seconds".format(sleep_time))
                            # 当行用例运行结束后，判断是否需要重新登录
                            if is_re_login:
                                break

                    else:
                        self.client.LogDbg("This col is run, pass")
                        res_err_list.append("")
                        result_list.append("")
                        success_res_list.append("")
                        is_ran_result.append("")
                run_times -= 1
            self.client.LogDbg("In for success_res_list is {}".format(success_res_list))
            self.client.LogDbg("In for result_list is {}".format(result_list))
            self.client.LogDbg("In for res_err_list is {}".format(res_err_list))
            if sheet_name:
                self.client.LogDbg("write_result_to_excel")
                self.write_result_to_excel(sheet_name, res_err_list, result_list, success_res_list, is_ran_result)
            run_times = self.run_times
            # 从for循环中跳出来,如果user_id存在，则进行切换账号
            if client_user_id:
                self.client.LogDbg("Switch account begin, now the uid is {}".format(self.client.uid))
                lord_task.switch_account(client_user_id)

            # 从for循环中跳出来,当行用例运行结束后，判断是否需要重新登录
            if is_re_login:
                self.client.LogDbg("Re Login, now the uid is {}".format(self.client.uid))
                lord_task.re_login()
        out_for_time = nowtime() - out_for_begin_time
        self.client.LogDbg("out_for_time is {}".format(out_for_time))
        self.client.LogAuto("Recruit item info is {}".format(self.recruit_result))

    # region 发送并接收
    # def ProtocolTestEnd(self):
    #     self.KillTeddy(reason="Protocol Task Run End")

    def get_respond_value_from_json_path(self, respond_value, json_path_dic):
        """
        通过json表达式获取返回值
        :return:
        """
        self.client.LogDbg("respond_value is {}, json_path_dic is {}".format(respond_value, json_path_dic))

        def parse_json_path(json_path_str):
            json_path_list = []
            if json_path_str:
                if "." in json_path_str:
                    json_list = json_path_str.split(".")
                    return json_list
                else:
                    json_path_list.append(json_path_str)
            return json_path_list

        def get_res_value(res_value, json_list):
            json_value = None
            if json_list:
                for key in json_list:
                    # self.LogDbg("key is {}".format(key))
                    # self.LogDbg("str key is {}".format(str(key)))
                    value_temp = res_value.get(str(key))
                    # self.LogDbg("respond_value is {}".format(respond_value))
                    # self.LogDbg("value_temp is {}".format(value_temp))
                    if value_temp:
                        # self.LogDbg("value_temp1 is {}".format(value_temp))
                        if key == json_list[-1]:
                            json_value = value_temp
                        else:
                            res_value = value_temp
                    else:
                        json_value = None
            else:
                json_value = None
            return json_value

        # json_list_res = parse_json(json_path)
        # self.LogDbg("json_list_res is {}".format(json_list_res))

        # self.LogDbg("json_value is {}".format(json_value))
        value_dic = {}
        for json_key, json_path in json_path_dic.items():
            self.client.LogDbg("json_path is {}".format(json_path))
            json_list_res = parse_json_path(json_path)
            self.client.LogDbg("json_list_res is {}".format(json_list_res))
            value = get_res_value(respond_value, json_list_res)
            # value_dic[json_key] = value
            self.var_dic[json_key] = value
        self.client.LogDbg("value_dic is {}".format(self.var_dic))
        return value_dic

    def get_fun_var(self, fun_var_json):
        """
        获取函数的值：randint randomChar randomChoice
        :param fun_var_json:
        """
        for fun_var_key, fun_value in fun_var_json.items():
            fun_type_list = fun_value.split(".")
            # self.client.LogDbg("fun_var_key is {}, fun_value is {}".format(fun_var_key, fun_value))
            if fun_type_list[1] == "randint":
                param_str_org = fun_type_list[-1]
                param_str = param_str_org.strip("()")
                # self.client.LogDbg("param_str is {}".format(param_str))
                # param_list = re.findall(r"\d+\.?\d*", param_str)
                param_list = param_str.split(",")
                # self.client.LogDbg("param_list is {}".format(param_list))
                param_min = int(param_list[0])
                param_max = int(param_list[1])
                # self.client.LogDbg("param_min is {} param_max is {}".format(param_min, param_max))
                random_value = random.randint(param_min, param_max)
                self.var_dic[fun_var_key] = random_value
                self.client.LogDbg("Call random.randint, random_value is {}".format(random_value))
            elif fun_type_list[1] == "randomChar":
                random_value = 0
                param_str = fun_type_list[-1]
                param_list = re.findall(r"\d+\.?\d*", param_str)
                if len(param_list) == 1:
                    param_num = int(param_list[0])
                    random_value = ''.join(random.sample(string.ascii_letters + string.digits, param_num))
                elif len(param_list) == 2:
                    param_min = int(param_list[0])
                    param_max = int(param_list[1])
                    random_num = random.randint(param_min, param_max)
                    random_value = ''.join(random.sample(string.ascii_letters + string.digits, random_num))
                # self.var_dic[fun_var_key] = unicode(random_value, "utf-8")
                # self.var_dic[fun_var_key] = str(random_value, "utf-8")
                self.var_dic[fun_var_key] = random_value
                self.client.LogDbg("Call random.randomChar random_value is {}".format(random_value))
            elif fun_type_list[1] == "randomChoiceInt":
                param_str = fun_type_list[-1]
                param_list = re.findall(r"\d+\.?\d*", param_str)
                self.client.LogDbg("param_list is {}".format(param_list))
                random_value = int(random.choice(param_list))
                self.var_dic[fun_var_key] = random_value
                self.client.LogDbg("Call random.randomChoiceInt random_value is {} type is {}".format(random_value,
                                                                                                      type(
                                                                                                          random_value)))
            elif fun_type_list[1] == "randomChoiceChar":
                param_str = fun_type_list[-1]
                param_list = re.findall(r"\d+\.?\d*", param_str)
                self.client.LogDbg("param_list is {}".format(param_list))
                random_value = random.choice(param_list)
                self.var_dic[fun_var_key] = random_value
                self.client.LogDbg(
                    "Call random.randomChoiceChar random_value is {} type is {}".format(random_value,
                                                                                        type(random_value)))
            elif fun_type_list[1] == "uid":
                lord_info_uid = self.client.uid
                self.var_dic[fun_var_key] = lord_info_uid
                self.client.LogDbg("Call lord_uid is {} type is {}".format(lord_info_uid, type(lord_info_uid)))

        self.client.LogDbg("self.var_dic is {}".format(self.var_dic))

    def extract_recruit_data(self, json_data, log_key, log_value):
        """
        将抽奖结果根据key和value进行分解
        @param json_data:
        @param log_key:
        @param log_value:
        """
        self.client.LogDbg("json_data is {}".format(json_data))
        ress = json_data.get('ress', [])

        for item in ress:
            if item.get("originalCfgId"):
                cfg_id = item.get("originalCfgId")
                num = 1
            else:
                cfg_id = item.get(log_key)

                num = item.get(log_value)
            # is_exchange = item.get("isExchange", False)
            # if is_exchange:
            #     #  修改为62303 将302303
            #     replacement_prefix = 6
            #     last_four_digits = cfg_id % 10000
            #     # 构建新数字，将前两位替换为63
            #     cfg_id = replacement_prefix * 10000 + last_four_digits
            #     num = 1

            if cfg_id is not None and num is not None:
                str_cfg_id = str(cfg_id)

                if str_cfg_id in self.recruit_result:
                    # 如果 cfg_id 已存在，更新 num
                    self.recruit_result[str_cfg_id] += num
                else:
                    # 如果 cfg_id 不存在，添加新项
                    self.recruit_result[str_cfg_id] = num

    def extract_fateWheelDraw_data(self, json_data, log_key, log_value):
        """
        将转盘结果根据key和value进行分解
        @param json_data:
        @param log_key:
        @param log_value:
        """
        self.client.LogDbg("json_data is {}".format(json_data))
        ress = json_data.get('ress', [])

        for item in ress:
            cfg_id = item.get(log_key)
            num = item.get(log_value)
            is_exchange = item.get("isExchange", False)
            if is_exchange:
                # 将302303 修改为62303
                replacement_prefix = 6
                last_four_digits = cfg_id % 10000
                # 构建新数字，将前两位替换为63
                cfg_id = replacement_prefix * 10000 + last_four_digits
                num = 1
            if cfg_id is not None and num is not None:
                str_cfg_id = str(cfg_id)

                if str_cfg_id in self.recruit_result:
                    # 如果 cfg_id 已存在，更新 num
                    self.recruit_result[str_cfg_id] += num
                else:
                    # 如果 cfg_id 不存在，添加新项
                    self.recruit_result[str_cfg_id] = num



