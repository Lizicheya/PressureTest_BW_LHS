# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import random


class AllianceMgr(object):
    _alliances = {}
    _alliances_kid = {}

    @classmethod
    def AddNewAlliance(cls, aid, uid):
        cls._alliances[aid] = uid

    @classmethod
    def RemoveAlliance(cls, aid):
        if aid in cls._alliances:
            del cls._alliances[aid]

    @classmethod
    def UpdateAlliance(cls, aid, oldUid, newUid):
        cls._alliances[aid] = newUid

    @classmethod
    def RandomChoiceAlliance(cls):
        if len(cls._alliances) == 0:
            return 0
        alliances_list = list(cls._alliances.keys())  # 转换为列表
        return random.choice(alliances_list)

    @classmethod
    def GetAlliance(cls):
        return cls._alliances

    # 新增存放aid 和 kid 关系
    @classmethod
    def AddAlliance(cls, aid, kid):
        cls._alliances_kid[aid] = kid
        print ("after add the alliances_kid is {}".format(cls._alliances_kid))

    @classmethod
    def RandomChoiceAllianceByKid(cls, kid):
        aid_list = []
        if len(cls._alliances_kid) == 0:
            return 0
        for k, v in cls._alliances_kid.items():
            if v == kid:
                aid_list.append(k)
        return random.choice(aid_list)

#
# if __name__ == '__main__':
#     AllianceMgr().AddNewAlliance(1, 1)
