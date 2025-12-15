#!/usr/bin/env python3
"""检查AutoGLM GUI配置"""

import sys
import os
import subprocess

def check_adb():
    """检查ADB是否安装"""
    print("=== 检查ADB ===")
    try:
        result = subprocess.run(['adb', 'version'], capture_output=True, text=True)
        print(f"✅ ADB已安装: {result.stdout.split()[3]}")
        return True
    except FileNotFoundError:
        print("❌ ADB未安装")
        return False

def check_devices():
    """检查连接的设备"""
    print("\n=== 检查设备 ===")
    try:
        result = subprocess.run(['adb', 'devices'], capture_output=True, text=True)
        lines = result.stdout.strip().split('\n')[1:]  # 跳过标题行
        devices = [line for line in lines if line.strip()]
        if devices:
            print(f"✅ 发现 {len(devices)} 个设备:")
            for device in devices:
                print(f"  - {device}")
            return True
        else:
            print("❌ 未发现连接的设备")
            return False
    except Exception as e:
        print(f"❌ 检查设备失败: {e}")
        return False

def check_python_modules():
    """检查Python模块"""
    print("\n=== 检查Python模块 ===")

    # 必需的模块
    required_modules = [
        'fastapi',
        'uvicorn',
        'pillow',
        'requests',
        'phone_agent',
        'AutoGLM_GUI'
    ]

    all_ok = True
    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module}")
        except ImportError as e:
            print(f"❌ {module}: {e}")
            all_ok = False

    return all_ok

def check_wda():
    """检查WDA（iOS支持）"""
    print("\n=== 检查WDA（iOS支持） ===")
    try:
        import requests
        # 检查常见的WDA端口
        wda_ports = [8100, 8101, 8102]
        wda_found = False

        for port in wda_ports:
            try:
                resp = requests.get(f"http://localhost:{port}/status", timeout=1)
                if resp.status_code == 200:
                    print(f"✅ 发现WDA服务在端口 {port}")
                    wda_found = True
                    break
            except:
                continue

        if not wda_found:
            print("⚠️  未发现WDA服务（仅影响iOS设备）")

        return True
    except ImportError:
        print("⚠️  requests未安装，无法检查WDA")
        return True

def check_dependencies():
    """检查所有依赖"""
    print("AutoGLM GUI 配置检查\n" + "="*50)

    # 检查环境
    print(f"Python版本: {sys.version}")
    print(f"当前目录: {os.getcwd()}")
    print(f"VIRTUAL_ENV: {os.environ.get('VIRTUAL_ENV', 'None')}\n")

    # 运行各项检查
    results = []
    results.append(("ADB", check_adb()))
    results.append(("设备", check_devices()))
    results.append(("Python模块", check_python_modules()))
    results.append(("WDA", check_wda()))

    # 总结
    print("\n" + "="*50)
    print("检查总结:")
    for name, ok in results:
        status = "✅ 通过" if ok else "❌ 失败"
        print(f"  {name}: {status}")

    # 建议
    print("\n建议:")
    if not results[0][1]:  # ADB失败
        print("- 安装ADB: brew install android-platform-tools (macOS)")
    if not results[1][1]:  # 设备失败
        print("- 连接Android设备并启用USB调试")
        print("- 运行 adb devices 确认设备连接")
    if not results[2][1]:  # 模块失败
        print("- 运行 uv sync 安装依赖")
        print("- 运行 cd AutoGLM-GUI && uv run python scripts/build.py 构建前端")

if __name__ == "__main__":
    check_dependencies()