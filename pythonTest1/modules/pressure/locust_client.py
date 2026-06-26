#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Locust压测客户端 - 使用项目原有登录流程
"""
import time
import os
import sys
import struct
from localData.errDef import GameErrIds

# 添加项目根目录到 sys.path
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if project_root not in sys.path:
    sys.path.append(project_root)

from locust import User, task, events, between
from locust.env import Environment


class PressureTestClient:
    """压测客户端 - 使用项目原有逻辑"""
    
    def __init__(self, host, port, client_id):
        self.host = host
        self.port = port
        self.client_id = client_id
        self.is_logged_in = False
        self.uid = None
        
        # 初始化项目原有客户端
        from modules.client.sprotoClient import Tcp
        self.tcp_client = Tcp(None)
        self.tcp_client.client_id = client_id
        
        # 初始化日志对象
        self._init_logger()
        
        # ---- 回包数据缓存：用于跨协议的参数传递 ----
        self.cached_data = {
            "hero_list": {},       # 英雄列表
            "last_recruit": None,  # 最近一次招募的回包
            "last_upgrade": None,  # 最近一次升级的回包
            "find_list": None,  # 搜索怪物结果
        }
    
    def _init_logger(self):
        """初始化日志对象"""
        import logging
        logger = logging.getLogger(f"client_{self.client_id}")
        logger.setLevel(logging.INFO)
        
        # 创建文件处理器
        handler = logging.FileHandler(f"logs/client_{self.client_id}.log", encoding='utf-8')
        handler.setLevel(logging.INFO)
        
        # 创建格式化器
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        
        # 添加处理器
        logger.addHandler(handler)
        
        # 设置到客户端
        self.tcp_client.log_dbg = logger
        self.tcp_client.log_msg = logger
        self.tcp_client.log_auto = logger
        self.tcp_client.log_robot = logger
        
    def login(self):
        """使用项目原有登录流程"""
        print(f"[Client {self.client_id}] 开始登录...")
        
        try:
            # 使用项目原有的登录流程
            from modules.login.com import LoginCom
            login_com = LoginCom(self.tcp_client)
            
            # 后续在这里补充登录账号的文件，然后从文件中读取对应账号进行登录
            
            login_com.loginServer()
            
            if self.tcp_client.uid:
                self.uid = self.tcp_client.uid
                self.is_logged_in = True
                print(f"[Client {self.client_id}] 登录成功, uid={self.uid}")
                
                # ---- 登录后初始化同步数据 ----
                # 服务端在 switchBackground 后会推送 syncLoginData，
                # 需要手动接收并初始化 sync_data
                self._recv_sync_data()
                
                return True
            else:
                print(f"[Client {self.client_id}] 登录失败: uid为空")
                return False
                
        except Exception as e:
            print(f"[Client {self.client_id}] 登录异常: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def _recv_sync_data(self):
        """登录后接收服务端推送的同步数据（syncLoginData 等）"""
        import time as _time
        
        try:
            # 设置短超时，从 socket 接收推送消息
            old_timeout = self.tcp_client.gameSock.gettimeout()
            self.tcp_client.gameSock.settimeout(1.0)
            
            # 循环接收推送消息，直到没有更多数据
            recv_count = 0
            max_recv = 20
            while recv_count < max_recv:
                try:
                    # recvOne 内部会调用 handle_push_message 处理推送数据
                    # 包括 syncLoginData → update_sync_module_data → 更新 player_all_module_info
                    sproto_type, sproto_name, _, result, error_code = self.tcp_client.recvOne()
                    recv_count += 1
                    print(f"  [sync] 收到推送 #{recv_count}: type={sproto_type}, name={sproto_name}")
                except Exception as e:
                    # 超时或没有更多数据，退出循环
                    break
            
            # 恢复超时设置
            self.tcp_client.gameSock.settimeout(old_timeout)
            
            # ---- 初始化本地数据结构：从 player_all_module_info 复制到具体字段 ----
            self.tcp_client.sync_data.init_lord_info()
            self.tcp_client.sync_data.get_module_login_info()
            
            print(f"  [sync] 同步数据初始化完成，收到 {recv_count} 条推送")
            
        except Exception as e:
            print(f"  [sync] 接收同步数据异常: {e}")
            import traceback
            traceback.print_exc()
    
    def send_heartbeat(self):
        """发送心跳"""
        if not self.is_logged_in:
            return False
            
        try:
            self.tcp_client.heart_task.heartBeat()
            return True
        except Exception as e:
            print(f"[Client {self.client_id}] 心跳异常: {e}")
            return False
    
    def recruit_one(self, recruit_id=1):
        """英雄招募 - 调用hero_task.py中的recruitOne方法
        返回: (success: bool, response: dict or None)
        同时回包数据会被存入 self.cached_data["last_recruit"]
        """
        if not self.is_logged_in:
            return False, None
            
        try:
            from modules.hero.hero_task import HeroTask
            hero_task = HeroTask(self.tcp_client)
            res_pkt = hero_task.recruitOne(id=recruit_id)
            
            # ---- 将回包存入缓存，供后续协议使用 ----
            self.cached_data["last_recruit"] = res_pkt
            
            print(f"[Client {self.client_id}] 英雄招募成功, result={res_pkt}")
            
            # 展示从回包中提取数据的方式
            if res_pkt:
                err = res_pkt.get("err")
                result_data = res_pkt.get("result", {})
                # 例如：回包中的资源奖励列表
                ress = result_data.get("ress", [])
                if ress:
                    print(f"  -> 从回包中提取: err={err}, 奖励={ress}")
            
            return True, res_pkt
        except Exception as e:
            print(f"[Client {self.client_id}] 英雄招募异常: {e}")
            import traceback
            traceback.print_exc()
            return False, None
    
    def get_hero_list(self):
        """从 sync_data 中获取英雄列表（登录后同步下发的数据）
        存入 self.cached_data["hero_list"] 缓存
        
        注意：sync_data.hero 的 key 即为 heroCfgId，value 为英雄详细信息
        """
        try:
            sync_hero = self.tcp_client.sync_data.hero
            self.cached_data["hero_list"] = sync_hero
            print(f"[Client {self.client_id}] 获取英雄列表: 共 {len(sync_hero)} 个英雄")
            for hero_cfg_id, info in list(sync_hero.items())[:3]:
                print(f"  -> heroCfgId={hero_cfg_id}, lv={info.get('lv')}, star={info.get('star')}")
            return sync_hero
        except Exception as e:
            print(f"[Client {self.client_id}] 获取英雄列表异常: {e}")
            return {}
    
    def upgrade_hero_star(self, hero_cfg_id=None):
        """升级英雄星级 - 参数来源演示:
        1. 如果传入了 hero_cfg_id，直接使用
        2. 否则从缓存中取第一个英雄的 cfgId（来源：sync_data 回包）
        3. 也可以从上次招募回包中提取（来源：recruitOne 回包）
        
        返回: (success: bool, response: dict or None)
        """
        if not self.is_logged_in:
            return False, None
        
        try:
            # ---- 参数来源优先级演示 ----
            if hero_cfg_id is None:
                # 尝试从缓存的英雄列表中取第一个英雄的 key（key 即 heroCfgId）
                hero_list = self.cached_data.get("hero_list", {})
                if hero_list:
                    first_hero_key = list(hero_list.keys())[0]
                    hero_cfg_id = first_hero_key
                    print(f"  -> 使用 sync_data 中的英雄 heroCfgId={hero_cfg_id}")
                else:
                    print(f"  -> 英雄列表为空，无法获取 heroCfgId")
                    return False, None
            
            from modules.hero.hero_task import HeroTask
            hero_task = HeroTask(self.tcp_client)
            res_pkt = hero_task.upgradeHeroStarLv(heroCfgId=hero_cfg_id)
            
            # ---- 将回包存入缓存 ----
            self.cached_data["last_upgrade"] = res_pkt
            
            print(f"[Client {self.client_id}] 英雄升级成功, cfgId={hero_cfg_id}, result={res_pkt}")
            return True, res_pkt
        except Exception as e:
            print(f"[Client {self.client_id}] 英雄升级异常: {e}")
            import traceback
            traceback.print_exc()
            return False, None
        
    def findMonster(self, monsterlv=1):
        """搜索 - scene_task.py中的findSceneObjMonster方法
        返回: (success: bool, response: dict or None)
        同时回包数据会被存入 self.cached_data["find_list"]
        """
        if not self.is_logged_in:
            return False, None
            
        try:
            # from modules.hero.hero_task import HeroTask
            from modules.scene.scene_task import SceneTask
            find_task = SceneTask(self.tcp_client)
            res_pkt = find_task.findSceneObjMonster2(monster_lv=monsterlv)
            
            # ---- 将回包存入缓存，供后续协议使用 ----
            self.cached_data["find_list"] = res_pkt
            
            print(f"[Client {self.client_id}] 怪物搜索成功, result={res_pkt}")
            
            # 展示从回包中提取数据的方式
            if res_pkt:
                monster_scene_id = res_pkt.get("objs")[0].get("id")
                monster_configId = res_pkt.get("objs")[0].get("configId")
                print("怪物场景id  monster_scene_id数据类型", type(monster_scene_id))
                
                # 这里是异常的int类型数据，因为解码数据时double和int类型异常
                monster_x = res_pkt.get("objs")[0].get("x")
                monster_y = res_pkt.get("objs")[0].get("y")
                print("monster_x坐标数据类型", type(monster_x))
                print("monster_y坐标数据类型", type(monster_y))
                
                # 这里调用转换二进制数据处理该情况，使坐标正常
                # Pos_x = self.Posx_y(monster_x)
                # Pos_y = self.Posx_y(monster_y)
                
                err = res_pkt.get("err")

                if monster_scene_id:
                    # print(f"  -> 从回包中提取: err={err}, 怪物场景id={monster_scene_id}, 怪物配置id={monster_configId}, 真实怪物坐标={Pos_x, Pos_y}")
                    print(f"  -> 从回包中提取: err={err}, 怪物场景id={monster_scene_id}, 怪物配置id={monster_configId}, 回包的怪物坐标={monster_x, monster_y}")
            return res_pkt
        except Exception as e:
            print(f"[Client {self.client_id}] 怪物搜索异常: {e}")
            import traceback
            traceback.print_exc()
            return False, None
    
    def addtroop_monster(self, monster_scene_id, Pos_x, Pos_y):
        """派出队列攻击怪物 - 参数来源演示:
        返回: (success: bool, response: dict or None)
        """
        
        
        if not self.is_logged_in:
            return False, None
        
        troop_success = False
        
        from modules.scene.scene_task import SceneTask
        attack_task = SceneTask(self.tcp_client)
        res_pkt, sproto_info = attack_task.addTroop_monster(target_id=monster_scene_id, target_x=Pos_x, target_y=Pos_y )
        # ---- 将回包存入缓存，供后续协议使用 ----
        self.cached_data["find_list"] = res_pkt
        
        print(f"[Client {self.client_id}] 怪物搜索成功, result={res_pkt}, sproto_info={sproto_info}")
        
        if res_pkt.get("err") != GameErrIds.SUCCESS:
            troop_success = True
        if res_pkt.get("troopId"):
            troopId = res_pkt.get("troopId")
        return troop_success, troopId
        
    def Posx_y(self, posdata):
        """
        由于接收后解码的怪物坐标数据异常(double和int类型异常),这里使用其他方法将其强行转换: 
        """
        # 定义一个int类型的数据
        int_num = posdata

        # 将int类型转换为二进制
        int_binary = struct.pack('q', int_num)

        # 将二进制转换为double类型数据
        double_num = struct.unpack('d', int_binary)[0]

        # 尝试转换为int类型去作为派出队伍的目的地参数
        
        double_to_int = int(double_num)
        return double_to_int
        # print(f"原始int值: {int_num}")
        # print(f"转换后的double值: {double_num}")
        
        
        
    # end def

    
    def close(self):
        """关闭连接"""
        if self.tcp_client.gameSock:
            try:
                self.tcp_client.gameSock.close()
            except:
                pass


class PressureTestUser(User):
    """Locust压测用户类 - 使用项目原有登录流程"""
    
    wait_time = between(0.5, 2.0)
    _user_counter = 0
    
    def __init__(self, environment):
        super().__init__(environment)
        
        # 使用唯一ID作为client_id
        PressureTestUser._user_counter += 1
        client_id = PressureTestUser._user_counter
        
        # 获取服务器配置
        host = environment.host or '127.0.0.1'
        port = getattr(environment, 'port', 8001)
        
        self.client = PressureTestClient(host, port, client_id)
        self._login()
    
    def _login(self):
        """登录"""
        start_time = time.time()
        success = self.client.login()
        duration = time.time() - start_time
        
        if success:
            try:
                events.request.fire(
                    request_type="tcp",
                    name="login",
                    response_time=int(duration * 1000),
                    response_length=0,
                    exception=None
                )
            except:
                # 兼容旧版Locust API
                events.request_success.fire(
                    request_type="tcp",
                    name="login",
                    response_time=int(duration * 1000),
                    response_length=0
                )
        else:
            try:
                events.request.fire(
                    request_type="tcp",
                    name="login",
                    response_time=int(duration * 1000),
                    response_length=0,
                    exception=Exception("登录失败")
                )
            except:
                # 兼容旧版Locust API
                events.request_failure.fire(
                    request_type="tcp",
                    name="login",
                    response_time=int(duration * 1000),
                    exception=Exception("登录失败")
                )
    
    @task(10)
    def heartbeat(self):
        """心跳任务"""
        if not self.client.is_logged_in:
            self._login()
            return
        
        start_time = time.time()
        success = self.client.send_heartbeat()
        duration = time.time() - start_time
        
        if success:
            try:
                events.request.fire(
                    request_type="tcp",
                    name="heartbeat",
                    response_time=int(duration * 1000),
                    response_length=0,
                    exception=None
                )
            except:
                # 兼容旧版Locust API
                events.request_success.fire(
                    request_type="tcp",
                    name="heartbeat",
                    response_time=int(duration * 1000),
                    response_length=0
                )
        else:
            try:
                events.request.fire(
                    request_type="tcp",
                    name="heartbeat",
                    response_time=int(duration * 1000),
                    response_length=0,
                    exception=Exception("心跳失败")
                )
            except:
                # 兼容旧版Locust API
                events.request_failure.fire(
                    request_type="tcp",
                    name="heartbeat",
                    response_time=int(duration * 1000),
                    exception=Exception("心跳失败")
                )
    
    @task(5)
    def recruit_hero(self):
        """英雄招募任务 - 调用recruitOne方法"""
        if not self.client.is_logged_in:
            self._login()
            return
        
        start_time = time.time()
        # 使用随机招募类型：1普通招募, 2英雄自选, 3高级招募
        import random
        # recruit_id = random.choice([1, 2, 3])
        recruit_id = 1
        success, _ = self.client.recruit_one(recruit_id=recruit_id)
        duration = time.time() - start_time
        
        if success:
            try:
                events.request.fire(
                    request_type="tcp",
                    name=f"recruitOne_{recruit_id}",
                    response_time=int(duration * 1000),
                    response_length=0,
                    exception=None
                )
            except:
                # 兼容旧版Locust API
                events.request_success.fire(
                    request_type="tcp",
                    name=f"recruitOne_{recruit_id}",
                    response_time=int(duration * 1000),
                    response_length=0
                )
        else:
            try:
                events.request.fire(
                    request_type="tcp",
                    name=f"recruitOne_{recruit_id}",
                    response_time=int(duration * 1000),
                    response_length=0,
                    exception=Exception("英雄招募失败")
                )
            except:
                # 兼容旧版Locust API
                events.request_failure.fire(
                    request_type="tcp",
                    name=f"recruitOne_{recruit_id}",
                    response_time=int(duration * 1000),
                    exception=Exception("英雄招募失败")
                )


class PressureTestRunner:
    """压测运行器"""
    
    def __init__(self, host, port, task_preset='normal'):
        self.host = host
        self.port = port
        self.task_preset = task_preset
    
    def run(self, users=10, spawn_rate=1, run_time='1m'):
        """运行压测"""
        import time
        from locust.env import Environment
        from locust.stats import stats_printer
        
        # 解析运行时间
        try:
            if run_time[-1].isdigit():
                run_seconds = int(run_time)
            else:
                run_seconds = int(run_time[:-1])
                unit = run_time[-1].lower()
                if unit == 'm':
                    run_seconds *= 60
                elif unit == 'h':
                    run_seconds *= 3600
        except (ValueError, IndexError):
            run_seconds = 60
        
        print(f"[PressureTestRunner] 开始压测: {users} 用户, {spawn_rate}/秒, 运行 {run_seconds} 秒")
        print(f"[PressureTestRunner] 目标服务器: {self.host}:{self.port}")
        
        # 创建环境
        env = Environment(
            user_classes=[PressureTestUser],
            host=self.host
        )
        
        # 设置端口
        env.port = self.port
        
        # 创建本地运行器
        env.create_local_runner()
        
        # 启动统计打印
        stats_printer(env.stats)
        
        try:
            env.runner.start(users, spawn_rate=spawn_rate)
            print(f"[PressureTestRunner] 压测已启动")
            
            # 运行指定时间
            import gevent
            def stop_runner():
                print(f"[PressureTestRunner] 到达运行时间，停止压测")
                env.runner.quit()
            
            gevent.spawn_later(run_seconds, stop_runner)
            
            # 等待结束
            env.runner.greenlet.join()
            print(f"[PressureTestRunner] 压测已结束")
            
        except Exception as e:
            print(f"[PressureTestRunner] 运行异常: {e}")
            import traceback
            traceback.print_exc()
            raise


# 统计报告生成
class TestReport:
    """测试报告生成器"""
    
    @staticmethod
    def generate(stats, output_file=None):
        """生成测试报告"""
        report = {
            "summary": {
                "total_requests": 0,
                "total_failures": 0,
                "total_response_time": 0,
                "avg_response_time": 0,
                "min_response_time": float('inf'),
                "max_response_time": 0,
                "requests_per_second": 0
            },
            "requests": []
        }
        
        total_requests = 0
        total_failures = 0
        total_response_time = 0
        min_response_time = float('inf')
        max_response_time = 0
        
        for request_stats in stats.entries:
            num_requests = getattr(request_stats, 'num_requests', 0) or 0
            num_failures = getattr(request_stats, 'num_failures', 0) or 0
            
            total_requests += num_requests
            total_failures += num_failures
            
            if hasattr(request_stats, 'avg_response_time'):
                total_response_time += request_stats.avg_response_time * num_requests
            
            if hasattr(request_stats, 'min_response_time'):
                min_response_time = min(min_response_time, request_stats.min_response_time)
            
            if hasattr(request_stats, 'max_response_time'):
                max_response_time = max(max_response_time, request_stats.max_response_time)
            
            report["requests"].append({
                "name": getattr(request_stats, 'name', 'unknown'),
                "method": getattr(request_stats, 'method', 'tcp'),
                "num_requests": num_requests,
                "num_failures": num_failures,
                "avg_response_time": getattr(request_stats, 'avg_response_time', 0),
                "min_response_time": getattr(request_stats, 'min_response_time', 0),
                "max_response_time": getattr(request_stats, 'max_response_time', 0),
                "median_response_time": getattr(request_stats, 'median_response_time', 0),
                "p95_response_time": request_stats.get_response_time_percentile(0.95) if hasattr(request_stats, 'get_response_time_percentile') else 0,
                "p99_response_time": request_stats.get_response_time_percentile(0.99) if hasattr(request_stats, 'get_response_time_percentile') else 0,
                "avg_content_length": getattr(request_stats, 'avg_content_length', 0)
            })
        
        report["summary"]["total_requests"] = total_requests
        report["summary"]["total_failures"] = total_failures
        report["summary"]["total_response_time"] = total_response_time
        report["summary"]["avg_response_time"] = total_response_time / total_requests if total_requests > 0 else 0
        report["summary"]["min_response_time"] = min_response_time if min_response_time != float('inf') else 0
        report["summary"]["max_response_time"] = max_response_time
        
        if output_file:
            import json
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=4, ensure_ascii=False)
        
        return report