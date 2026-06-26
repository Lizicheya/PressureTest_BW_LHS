#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
演示：回包数据存储 + 驱动后续协议请求参数
完整链路：登录 → 获取英雄列表(sync_data) → 招募 → 用回包/缓存数据升级英雄
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main():
    # print("=" * 60)
    print("回包数据驱动后续请求 —— 完整演示")
    # print("=" * 60)

    from modules.pressure.locust_client import PressureTestClient

    client = PressureTestClient(host='10.0.0.142', port=8007, client_id=1)

    # ==================== 步骤1: 登录 ====================
    # print("\n" + "-" * 40)
    # print("步骤1: 登录")
    # print("-" * 40)
    login_success = client.login()
    if not login_success:
        print("   -> 登录失败，退出")
        client.close()
        return
    print("   -> 登录成功, uid={}".format(client.uid))

    # ==================== 步骤2: 获取英雄列表（来源：sync_data） ====================
    print("\n" + "-" * 40)
    print("步骤2: 从 sync_data 获取英雄列表（登录同步下发的回包数据）")
    print("-" * 40)
    hero_list = client.get_hero_list()
    if not hero_list:
        print("   -> 英雄列表为空，无法继续")
        client.close()
        return

    # 从缓存中取出第一个英雄的 key（key 即 heroCfgId），后面升级时用
    first_hero_cfg_id = list(hero_list.keys())[0]
    print("   -> 缓存 first_hero_cfg_id={} 用于后续升级协议".format(first_hero_cfg_id))

    # ==================== 步骤3: 英雄招募 ====================
    print("\n" + "-" * 40)
    print("步骤3: 英雄招募 (recruitOne id=1)")
    # print("     回包结果会自动存入 client.cached_data['last_recruit']")
    # print("-" * 40)
    success, res_pkt = client.recruit_one(recruit_id=1)
    if not success:
        print("   -> 招募失败，退出")
        client.close()
        return

    # ---- 演示：从回包中提取数据 ----
    err_code = res_pkt.get("err") if res_pkt else -1
    result_data = res_pkt.get("result", {}) if res_pkt else {}
    ress = result_data.get("ress", [])

    print("\n  [数据提取演示]")
    print("  回包 err: {}".format(err_code))
    print("  回包 result: {}".format(result_data))
    if ress:
        print("  回包奖励列表: {}".format(ress))
        for item in ress:
            print("    -> 物品 cfgId={}, 数量={}".format(item.get("cfgId"), item.get("num")))

    # ==================== 步骤4: 使用缓存数据升级英雄 ====================
    print("\n" + "-" * 40)
    print("步骤4: 升级英雄星级 (upgradeHeroStarLv)")
    print("     参数 hero_cfg_id 来源: 步骤2 缓存中的 first_hero_cfg_id")
    print("     参数来源也可以是: 步骤3 回包中的某个字段")
    print("-" * 40)
    success, res_pkt = client.upgrade_hero_star(hero_cfg_id=first_hero_cfg_id)
    if success:
        print("   -> 升级成功")
    else:
        print("   -> 升级失败（可能条件不满足）")

    # ==================== 总结 ====================
    print("\n" + "=" * 60)
    print("缓存数据总览")
    print("=" * 60)
    print("cached_data['hero_list']:  {} 个英雄".format(
        len(client.cached_data.get("hero_list", {}))))
    print("cached_data['last_recruit']: {}".format(
        "已存储" if client.cached_data.get("last_recruit") else "空"))
    print("cached_data['last_upgrade']: {}".format(
        "已存储" if client.cached_data.get("last_upgrade") else "空"))

    # print("\n[核心机制]")
    # print("─" * 40)
    # print("| 来源                  | 存储位置                       | 后续协议如何使用          |")
    # print("|─" * 20 + "|")
    # print("| 登录同步下发(syncData) | client.sync_data.hero         | get_hero_list() 读取      |")
    # print("| 协议A回包(recruitOne)  | client.cached_data.last_recruit | upgrade_hero_star() 读取  |")
    # print("| 协议B回包(upgrade)     | client.cached_data.last_upgrade | 下一个协议可继续读取      |")
    # print("─" * 40)

    client.close()
    print("\n" + "=" * 60)


if __name__ == '__main__':
    main()