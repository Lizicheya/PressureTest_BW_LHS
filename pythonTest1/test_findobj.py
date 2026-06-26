#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
演示：回包数据存储 + 驱动后续协议请求参数
完整链路：登录 → 搜索怪物  → 用回包/缓存数据出征打怪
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

    # ==================== 步骤2: 搜索怪物 ====================
    print("\n" + "-" * 40)
    print("步骤2: 搜索怪物(并将对应id存入缓存)")
    print("-" * 40)
    find_monster_pkt = client.findMonster(monsterlv=1)
    if not find_monster_pkt:
        print("   -> 怪物空，无法继续")
        client.close()
        return

    # ---- 演示：从回包中提取数据 ----
    if find_monster_pkt:
        monster_scene_id = find_monster_pkt.get("objs")[0].get("id")
        monster_configId = find_monster_pkt.get("objs")[0].get("configId")
        
        # 这里是异常的int类型数据，因为解码数据时double和int类型异常
        monster_x = find_monster_pkt.get("objs")[0].get("x")
        monster_y = find_monster_pkt.get("objs")[0].get("y")
        print("接收到转码后的数据monster_x = ", monster_x)
        print("接收到转码后的数据monster_y = ", monster_y)
        
        # 这里调用转换二进制数据处理该情况，使坐标正常
        # Pos_x = PressureTestClient.Posx_y(client, posdata=monster_x)
        # Pos_y = PressureTestClient.Posx_y(client, posdata=monster_y)
        
        err = find_monster_pkt.get("err")

    # # ==================== 步骤4: 使用回包数据打怪 ====================
    print("\n" + "-" * 40)
    print("步骤4: 使用回包数据打怪 (addtroop_monster)")
    success, troopId = client.addtroop_monster(monster_scene_id=monster_scene_id, Pos_x=monster_x, Pos_y=monster_y)
    if success:
        print("   -> 出征成功  troopId=", troopId)
    else:
        print("   -> 出征失败（可能条件不满足）")

    # ==================== 总结 ====================
    print("\n" + "=" * 60)
    print("结束")
    print("=" * 60)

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