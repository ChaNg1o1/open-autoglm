#!/usr/bin/env python3
"""测试修复效果"""

import requests
import json

def test_devices_api():
    """测试设备发现API"""
    print("=== 测试设备发现API ===")

    try:
        response = requests.get("http://localhost:8002/api/devices")
        if response.status_code == 200:
            devices = response.json()
            print("✅ 设备API响应成功")
            print(f"发现设备数: {len(devices.get('devices', []))}")

            for device in devices.get('devices', []):
                print(f"\n设备信息:")
                print(f"  ID: {device.get('id')}")
                print(f"  平台: {device.get('platform')}")
                print(f"  状态: {device.get('status')}")

                if device.get('platform') == 'ios':
                    print("  ⚠️  iOS设备检测到")
        else:
            print(f"❌ 设备API失败: {response.status_code}")
    except Exception as e:
        print(f"❌ 请求失败: {e}")

def test_screenshot_api():
    """测试截图API"""
    print("\n=== 测试截图API ===")

    # 测试Android截图（可能失败，因为没有设备）
    try:
        response = requests.post(
            "http://localhost:8002/api/screenshot",
            json={"device_id": None},
            timeout=5
        )
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print(f"✅ Android截图成功: {result.get('width')}x{result.get('height')}")
                print(f"  敏感屏幕: {result.get('is_sensitive')}")
            else:
                print(f"⚠️  Android截图失败: {result.get('error')}")
        else:
            print(f"❌ 截图API错误: {response.status_code}")
    except Exception as e:
        print(f"⚠️  Android设备未连接: {e}")

    # 测试iOS截图
    try:
        response = requests.post(
            "http://localhost:8002/api/screenshot",
            json={"device_id": "ios-device:8100"},
            timeout=5
        )
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print(f"✅ iOS截图成功: {result.get('width')}x{result.get('height')}")
                print(f"  敏感屏幕: {result.get('is_sensitive')}")
            else:
                print(f"⚠️  iOS截图失败: {result.get('error')}")
        else:
            print(f"❌ iOS截图API错误: {response.status_code}")
    except Exception as e:
        print(f"❌ iOS截图请求失败: {e}")

def main():
    print("\nAutoGLM GUI 修复验证")
    print("="*50)
    print(f"服务器地址: http://localhost:8002")
    print()

    test_devices_api()
    test_screenshot_api()

    print("\n" + "="*50)
    print("测试完成！")
    print("\n请在浏览器中访问 http://localhost:8002 进行完整测试")
    print("注意：")
    print("1. Android设备需要连接并启用USB调试")
    print("2. iOS设备需要WDA服务运行在localhost:8100")
    print("3. 视频流仅支持Android设备")
    print("4. iOS设备请使用截图模式")

if __name__ == "__main__":
    main()