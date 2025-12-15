#!/usr/bin/env python3
"""简单的 iOS 设备发现测试"""

import requests

# 测试 WDA 连接
print("测试 WebDriverAgent 连接...")
try:
    response = requests.get("http://localhost:8100/status", timeout=5)
    if response.status_code == 200:
        print("✅ WDA 连接成功！")
        data = response.json()
        print(f"   设备: {data['value'].get('device', 'Unknown')}")
        print(f"   iOS版本: {data['value'].get('os', {}).get('version', 'Unknown')}")
    else:
        print(f"❌ WDA 连接失败: {response.status_code}")
except Exception as e:
    print(f"❌ 连接错误: {e}")

# 测试设备发现
print("\n测试 iOS 设备发现...")
ports = [8100, 8101, 8102]
found_devices = []

for port in ports:
    try:
        response = requests.get(f"http://localhost:{port}/status", timeout=2)
        if response.status_code == 200:
            device_info = {
                "id": f"ios-device:{port}",
                "model": "iOS Device",
                "status": "device",
                "connection_type": "usb",
                "platform": "ios",
                "wda_url": f"http://localhost:{port}",
            }
            found_devices.append(device_info)
            print(f"✅ 发现 iOS 设备在端口 {port}")
    except:
        continue

if found_devices:
    print(f"\n总共发现 {len(found_devices)} 个 iOS 设备:")
    for device in found_devices:
        print(f"  - ID: {device['id']}")
        print(f"    WDA URL: {device['wda_url']}")
else:
    print("\n❌ 未发现 iOS 设备")
    print("请确保:")
    print("1. WebDriverAgent 正在 iOS 设备上运行")
    print("2. 使用 iproxy 进行端口转发: iproxy 8100 8100")