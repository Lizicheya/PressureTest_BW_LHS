#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
   Info:
       - File: PRJ_aow/modules/radar/radar_def.py
'''

RadarType = {
    "CHALLENGE": 1,             # 挑战事件
    "KILL_MONSTER": 2,          # 普通打怪事件
    "DIALOGUE_TASK": 3,         # 交互类型事件
    "SPELL_TASK": 4,            # 成就事件
    "CONNECT_TASK": 5,          # 拼接事件
}

ChallengeRefreshEventList = [10101, 10201, 10301, 10401, 10501, 10601, 10701, 10801, 10901, 11001]
CommonRefreshEventList = []
SPELL_TASK_KILL_MONSTER = [400101, 400105, 400202, 400205, 400303, 400305, 400403, 400404, 400405, 400501, 400503, 400505, 400603, 400605, 400702, 400703, 400704, 400801, 400802, 400804, 400805, 400904, 401002, 401003, 401004, 401105, 401202, 401205, 401303, 401305, 401403, 401404, 401405, 401501, 401503, 401505, 401603, 401605, 401702, 401703, 401704, 401801, 401802, 401804, 401805, 401904, 402002, 402003, 402004]
for i in range(21, 26):  # 第1位从2到5
    for k in range(1, 11):  # 第3位和第4位从01到10
        for l in range(1, 4):  # 第5位从01到03
            num = str(i) + str(k).zfill(2) + str(l).zfill(2)
            if int(num) <= 251003:
                CommonRefreshEventList.append(int(num))
TalkRefreshEventList = []
for i in range(31, 36):  # 第1位从2到5
    for k in range(1, 11):  # 第3位和第4位从01到10
        for l in range(1, 4):  # 第5位从01到03
            num = str(i) + str(k).zfill(2) + str(l).zfill(2)
            if int(num) <= 351003:
                TalkRefreshEventList.append(int(num))

AchievementRefreshEvenList = []
for i in range(40, 41):  # 第1位从2到5
    for k in range(1, 21):  # 第3位和第4位从01到10
        for l in range(1, 6):  # 第5位从01到03
            num = str(i) + str(k).zfill(2) + str(l).zfill(2)
            if int(num) <= 402005:
                AchievementRefreshEvenList.append(int(num))
# print("AchievementRefreshEvenList is {}".format(AchievementRefreshEvenList))

ConnectRefreshEvenList = []
for i in range(50, 56):  # 第1位从2到5
    for k in range(1, 11):  # 第3位和第4位从01到10
        for l in range(1, 4):  # 第5位从01到03
            num = str(i) + str(k).zfill(2) + str(l).zfill(2)
            if int(num) <= 551003:
                ConnectRefreshEvenList.append(int(num))
# print("ConnectRefreshEvenList is {}".format(ConnectRefreshEvenList))
RadarTypeDict = {
    "CHALLENGE": ChallengeRefreshEventList,  # 挑战事件
    "KILL_MONSTER": CommonRefreshEventList,  # 普通打怪事件
    "DIALOGUE_TASK": TalkRefreshEventList,           # 交互事件
    "SPELL_TASK": AchievementRefreshEvenList,         # 成就任务
    "CONNECT_TASK": ConnectRefreshEvenList,      # 拼接任务
}





ChallengeEvenList = [10101, 10102, 10103, 10201, 10202, 10203, 10301, 10302, 10303, 10401, 10402, 10403, 10501, 10502, 10503, 10601, 10602, 10603, 10701, 10702, 10703, 10801, 10802, 10803, 10901, 10902, 10903, 11001, 11002, 11003]
