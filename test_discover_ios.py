#!/usr/bin/env python3
"""测试 iOS 设备发现功能"""

import sys
sys.path.insert(0, '.')

# 测试 discover_ios_devices 函数
try:
    from AutoGLM_GUI.api.devices import discover_ios_devices
    print("成功导入 discover_ios_devices 函数")

    devices = discover_ios_devices()
    print(f"\n发现的 iOS 设备: {len(devices)}")

    for device in devices:
        print(f"- ID: {device['id']}")
        print(f"  Model: {device['model']}")
        print(f"  Platform: {device['platform']}")
        print(f"  WDA URL: {device['wda_url']}")
        print(f"  Screen Size: {device.get('screen_size', 'N/A')}")

except Exception as e:
    print(f"错误: {e}")
    import traceback
    traceback.print_exc()

# 测试完整的设备列表
try:
    print("\n\n测试完整设备列表...")
    from AutoGLM_GUI.api.devices import list_devices
    from AutoGLM_GUI.schemas import DeviceListResponse

    result = list_devices()
    response = DeviceListResponse(**result)

    print(f"总设备数: {len(response.devices)}")

    for device in response.devices:
        print(f"\n- ID: {device.id}")
        print(f"  Model: {device.model}")
        print(f"  Status: {device.status}")
        print(f"  Platform: {device.platform}")
        print(f"  Connection: {device.connection_type}")
        print(f"  Initialized: {device.is_initialized}")

except Exception as e:
    print(f"错误: {e}")
    import traceback
    traceback.print_exc()