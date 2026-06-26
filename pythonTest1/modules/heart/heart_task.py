# -*- coding: utf-8 -*-
import time
import gevent
STEP_COMPLETE_USERS = 0
WAIT_CHANGE_SERVER_TIME = False
CHANGE_SERVER_COMPLETE = False
CHANGE_TIME = 0
CHANGE_TIME_DICT = {}

TOTAL_USERS = 0     # 机器人数量
CHANGE_SERVER_TIME = 0  # 切换时间
CHANGE_INTERVAL = 60    # 十分钟切换一次



class HeartBeat():
    """在线心跳检测"""
    def __init__(self, client):
        self.client = client
        self.tick = 0

        self.heart_time = 0         # 发送心跳时间

        self.change_time_round = 0  # 修改时间的轮次
        self.set_background = False  # 设置切换后台
        self.set_background_time = 0    # 切换后台时间

    # region 请求心跳
    def OnHeartBeat(self):
        self.client.LogDbg("=====OnHeartBeat=====")
        """请求心跳"""
        # self.SendHeartBeat()
        # self.LogDbg("Receive HeartBeat data, pkt:{}".format(resPkt))
        return 1
    # endregion

    # region 内部方法
    # def SendHeartBeat(self):
    #     """请求心跳"""
    #     # self.client.LogDbg("~~~~~~~~~~Run in SendHeartBeat")
    #     msg = {}
    #     self.client.Send(protoName="heartBeat", msg=msg)
    #     self.TimerSendHeart()

    def confirmNetMsg(self):
        """
        服务器包确认
        @return:
        """
        # msg = {}
        # self.client.Send(protoName="confirmNetMsg", msg=msg)
        self.TimerSendHeart()

    def get_heart_time(self):
        msg = {}
        res_pkt, sproto_info = self.client.SendAndRecv(protoName="heartBeat", msg=msg)
        self.client.LogDbg("get_heart_time is {}".format(res_pkt))
        server_time = res_pkt.get("result").get("time")
        return server_time

    def heartBeat(self, send=False):
        """
        心跳
        @return:
        """
        time.sleep(1)
        if not self.heart_time:
            self.heart_time = time.time()
            msg = {}
            self.client.SendAndRecv(protoName="heartBeat", msg=msg)
            self.heart_time = time.time()
        if send:
            self.client.SendAndRecv(protoName="heartBeat", msg=msg)
            self.heart_time = time.time()
        else:
            if time.time() - self.heart_time >= 10:
                msg = {}
                self.client.SendAndRecv(protoName="heartBeat", msg=msg)
                self.heart_time = time.time()

    def WaitConfirmNetMsg(self, sleep_time=1):
        """
        服务器包确认
        @return:
        """
        time.sleep(sleep_time)
        self.client.LogDbg("sleep_time is {}".format(sleep_time))
        msg = {}
        heart_beat = self.client.SendAndRecv(protoName="confirmNetMsg", msg=msg)
        now_time = heart_beat.get("result").get("time")
        self.client.LogDbg("now_time is {}".format(now_time))

    def TimerSendHeart(self):
        # self.client.LogDbg("TimerSendHeart**********") confirmNetMsg
        gevent.spawn_later(10, self.confirmNetMsg)

    def switchBackground(self, is_back=True):
        """
        切换后台
        @return:
        """
        msg = {
            "isBackground": is_back
        }
        self.client.SendAndRecv(protoName="switchBackground", msg=msg)

    # def change_server_time_multiple(self, change_time=3600):
    def change_server_time_bak(self, change_time=3600):
        """
        修改服务器时间【切换到后台，避免掉线】
        @param change_time: 服务器时间
        """
        self.client.LogDbg("Run in change_server_time")
        self.change_time_round += 1
        global WAIT_CHANGE_SERVER_TIME
        global CHANGE_SERVER_COMPLETE
        global STEP_COMPLETE_USERS
        global CHANGE_TIME
        global TOTAL_USERS
        global CHANGE_TIME_DICT
        # CHANGE_TIME_DICT[self.change_time_round] = {"WAIT_CHANGE_SERVER_TIME"}
        # self.client.LogDbg("WAIT_CHANGE_SERVER_TIME is {}".format(WAIT_CHANGE_SERVER_TIME))
        # if not WAIT_CHANGE_SERVER_TIME:
        if not CHANGE_TIME_DICT.get(self.change_time_round):
            # WAIT_CHANGE_SERVER_TIME = True
            CHANGE_TIME_DICT[self.change_time_round] = {"WAIT_CHANGE_SERVER_TIME": True}
            # 没有机器人设置WAIT_CHANGE_SERVER_TIME

            self.switchBackground(is_back=True)
            self.add_global_complete_user()
            CHANGE_TIME_DICT[self.change_time_round].update({"STEP_COMPLETE_USERS": STEP_COMPLETE_USERS})
            CHANGE_TIME = change_time
            self.client.LogAuto("CHANGE_TIME_DICT is {}".format(CHANGE_TIME_DICT))
        else:
            # 其他机器人已经执行了WAIT_CHANGE_SERVER_TIME
            self.switchBackground(is_back=True)
            time.sleep(3)
            self.add_global_complete_user()
            CHANGE_TIME_DICT[self.change_time_round].update({"STEP_COMPLETE_USERS": STEP_COMPLETE_USERS})

        if self.client.client_id == 1:
            # CHANGE_TIME_DICT[self.change_time_round] = {"CHANGE_SERVER_COMPLETE": CHANGE_SERVER_COMPLETE,
            #                                             "WAIT_CHANGE_SERVER_TIME": WAIT_CHANGE_SERVER_TIME}
            while CHANGE_TIME_DICT.get(self.change_time_round).get("STEP_COMPLETE_USERS") != TOTAL_USERS:  # self.client.max_client
                self.client.LogAuto("STEP_COMPLETE_USERS is {}, TOTAL_USERS is {}".format(STEP_COMPLETE_USERS, TOTAL_USERS))
                self.heartBeat()
            self.client.LogAuto(
                "STEP_COMPLETE_USERS is {}, TOTAL_USERS is {}".format(STEP_COMPLETE_USERS, TOTAL_USERS))

            # while not CHANGE_SERVER_COMPLETE:
            #     self.heartBeat()
            #     self.client.LogAuto(
            #         "STEP_COMPLETE_USERS is {}, TOTAL_USERS is {}".format(STEP_COMPLETE_USERS, TOTAL_USERS))

            self.client.cheat_task.changeServerTime(change_time)
            time.sleep(5)
            self.switchBackground(is_back=False)
            STEP_COMPLETE_USERS = 0
            # CHANGE_SERVER_COMPLETE = True
            # WAIT_CHANGE_SERVER_TIME = False
            CHANGE_TIME_DICT[self.change_time_round].update({"CHANGE_SERVER_COMPLETE": True,
                                                             "WAIT_CHANGE_SERVER_TIME": True})

            # CHANGE_TIME_DICT[self.change_time_round] = {"CHANGE_SERVER_COMPLETE": CHANGE_SERVER_COMPLETE,
            #                                             "WAIT_CHANGE_SERVER_TIME": WAIT_CHANGE_SERVER_TIME}
            # self.client.LogAuto("STEP_COMPLETE_USERS is {}, changeServerTime {}".format(STEP_COMPLETE_USERS, change_time))
            if self.change_time_round - 2 in CHANGE_TIME_DICT:
                del CHANGE_TIME_DICT[self.change_time_round - 2]
            self.client.LogAuto("CHANGE_TIME_DICT is {}".format(CHANGE_TIME_DICT))

        else:
            while not CHANGE_TIME_DICT[self.change_time_round].get("CHANGE_SERVER_COMPLETE"):
                self.heartBeat()
                self.client.LogAuto("STEP_COMPLETE_USERS is {}".format(CHANGE_TIME_DICT[self.change_time_round].get("STEP_COMPLETE_USERS")))
                self.client.LogAuto("CHANGE_TIME_DICT is {}".format(CHANGE_TIME_DICT))
            self.switchBackground(is_back=True)

        # if not WAIT_CHANGE_SERVER_TIME or self.client.client_id == 1:
        #     WAIT_CHANGE_SERVER_TIME = True
        #     self.client.LogAuto("change_server_time, {}".format(change_time))
        #     self.switchBackground(is_back=True)
        #     self.add_global_complete_user()
        #     while STEP_COMPLETE_USERS != self.client.max_client:
        #         self.WaitConfirmNetMsg()
        #     self.client.cheat_task.changeServerTime(change_time)
        #     time.sleep(30)
        #     self.switchBackground(is_back=False)
        #     CHANGE_SERVER_COMPLETE = True
        #     WAIT_CHANGE_SERVER_TIME = False
        #     STEP_COMPLETE_USERS = 0
        # else:
        #     # 如果有人先执行到了change_server_time，则直接进入等待
        #     self.switchBackground(is_back=True)
        #     self.add_global_complete_user()
        #     while not CHANGE_SERVER_COMPLETE:
        #         self.WaitConfirmNetMsg()
        #     self.switchBackground(is_back=False)
        self.client.sync_data.get_server_time()

    def change_server_time(self, change_time=3600):
        """
        修改服务器时间【切换到后台，避免掉线】 5分钟后切换
        @param change_time: 服务器时间
        """
        global TOTAL_USERS
        global CHANGE_SERVER_TIME
        global CHANGE_INTERVAL
        if TOTAL_USERS > 1:
            if not CHANGE_SERVER_TIME:
                CHANGE_SERVER_TIME = time.time()
            else:
                now_time = time.time()
                if now_time - CHANGE_SERVER_TIME > CHANGE_INTERVAL:
                    self.client.cheat_task.changeServerTime(change_time)
                    CHANGE_SERVER_TIME = now_time
                    self.client.LogAuto("CHANGE_SERVER_TIME is {}".format(change_time))
                else:
                    wait_time = now_time - CHANGE_SERVER_TIME
                    self.client.LogAuto("Wait CHANGE_INTERVAL is {}".format(wait_time))
        else:
            self.client.cheat_task.changeServerTime(change_time)
            time.sleep(5)

    def add_global_complete_user(self):
        """
        控制场内机器人完成数量
        """
        global STEP_COMPLETE_USERS
        STEP_COMPLETE_USERS += 1
        self.client.LogAuto("Run in add_global_complete_user, STEP_COMPLETE_USERS is {}".format(STEP_COMPLETE_USERS))

    # def wait_change_server_time(self):
    #     global WAIT_CHANGE_SERVER_TIME
    #     global STEP_COMPLETE_USERS
    #     if WAIT_CHANGE_SERVER_TIME:
    #         if self.client.client_id == 1:
    #             self.change_server_time()

    def wait_switch_back_ground(self):
        global WAIT_CHANGE_SERVER_TIME
        global CHANGE_TIME_DICT
        self.client.LogAuto("CHANGE_TIME_DICT is {}".format(CHANGE_TIME_DICT))
        if CHANGE_TIME_DICT.get(self.change_time_round + 1):
            self.change_server_time()
        # if WAIT_CHANGE_SERVER_TIME:
        #     self.change_server_time()
            # if self.client.client_id != 1:
            #     self.client.LogDbg("WAIT_CHANGE_SERVER_TIME is {}, STEP_COMPLETE_USERS is {}".format(WAIT_CHANGE_SERVER_TIME, STEP_COMPLETE_USERS))
            #     self.switchBackground(is_back=True)
            #     self.add_global_complete_user()
            #     # 如果有人先执行到了change_server_time，则直接进入等待
            #     while not CHANGE_SERVER_COMPLETE:
            #         self.WaitConfirmNetMsg()
            #     self.switchBackground(is_back=False)

    def set_total_users(self, user_num):
        global TOTAL_USERS
        TOTAL_USERS = user_num
        self.client.LogDbg("TOTAL_USERS is {}".format(TOTAL_USERS))







