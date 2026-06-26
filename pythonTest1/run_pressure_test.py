#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
压测启动脚本
使用方法:
    python run_pressure_test.py [options]
    
选项:
    --host HOST           服务器地址 (默认: 127.0.0.1)
    --port PORT           服务器端口 (默认: 8001)
    --users USERS         并发用户数 (默认: 100)
    --spawn-rate RATE     用户生成速率 (默认: 10)
    --run-time TIME       运行时间 (默认: 60s)
    --task-preset PRESET  任务预设: light, normal, heavy, combat, gather (默认: normal)
    --config FILE         配置文件路径
    --generate-report     生成报告
    --help                显示帮助信息
"""

import argparse
import sys
import os

# 添加模块路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modules.pressure import PressureTestRunner, load_config, create_default_config


def main():
    parser = argparse.ArgumentParser(description="压力测试工具")
    
    parser.add_argument('--host', type=str, default='10.0.0.142', help='服务器地址')
    parser.add_argument('--port', type=int, default=8007, help='服务器端口')
    parser.add_argument('--users', type=int, default=10, help='并发用户数')
    parser.add_argument('--spawn-rate', type=int, default=1, help='用户生成速率')
    parser.add_argument('--run-time', type=str, default='60s', help='运行时间')
    parser.add_argument('--task-preset', type=str, default='normal', 
                        choices=['light', 'normal', 'heavy', 'combat', 'gather'],
                        help='任务预设配置')
    parser.add_argument('--config', type=str, default=None, help='配置文件路径')
    parser.add_argument('--generate-report', action='store_true', help='生成报告')
    
    args = parser.parse_args()
    
    # 加载配置
    if args.config and os.path.exists(args.config):
        config = load_config(args.config)
    elif os.path.exists('pressure_config.json'):
        config = load_config()
    else:
        config = create_default_config()
    
    # 使用命令行参数覆盖配置
    if args.host:
        config.host = args.host
    if args.port:
        config.port = args.port
    if args.users:
        config.users = args.users
    if args.spawn_rate:
        config.spawn_rate = args.spawn_rate
    if args.run_time:
        config.run_time = args.run_time
    if args.task_preset:
        config.task_preset = args.task_preset
    if args.generate_report:
        config.generate_report = True
    
    print("="*60)
    print("压力测试配置")
    print("="*60)
    print(f"服务器地址: {config.host}:{config.port}")
    print(f"并发用户数: {config.users}")
    print(f"用户生成速率: {config.spawn_rate}/秒")
    print(f"运行时间: {config.run_time}")
    print(f"任务预设: {config.task_preset}")
    print(f"生成报告: {config.generate_report}")
    print("="*60)
    
    # 创建并运行压测
    runner = PressureTestRunner(config.host, config.port, config.task_preset)
    
    try:
        runner.run(
            users=config.users,
            spawn_rate=config.spawn_rate,
            run_time=config.run_time
        )
        
        if config.generate_report:
            print(f"\n测试完成! 报告已保存到: {config.report_file}")
    
    except KeyboardInterrupt:
        print("\n测试被用户中断")
    except Exception as e:
        print(f"\n测试发生错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()