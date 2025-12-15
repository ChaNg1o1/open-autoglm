#!/usr/bin/env python3
"""测试WDA模块是否可以正常导入和使用"""

import sys
import traceback

def test_wda_import():
    """测试WDA模块导入"""
    print("测试WDA模块导入...")
    try:
        from phone_agent.wda import get_screenshot
        print("✅ WDA模块导入成功")
        return True
    except ImportError as e:
        print(f"❌ WDA模块导入失败: {e}")
        traceback.print_exc()
        return False

def test_phone_agent_path():
    """检查phone_agent模块路径"""
    import phone_agent
    print(f"\nphone_agent模块路径: {phone_agent.__file__}")

    # 检查wda子模块是否存在
    import os
    wda_path = os.path.join(os.path.dirname(phone_agent.__file__), 'wda')
    print(f"wda目录路径: {wda_path}")
    print(f"wda目录是否存在: {os.path.exists(wda_path)}")

    if os.path.exists(wda_path):
        print("wda目录内容:")
        for item in os.listdir(wda_path):
            print(f"  - {item}")

if __name__ == "__main__":
    print(f"Python路径: {sys.path[:3]}")
    test_phone_agent_path()
    test_wda_import()