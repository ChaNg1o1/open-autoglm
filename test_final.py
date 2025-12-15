#!/usr/bin/env python3
"""最终测试敏感屏幕检测是否工作"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_final():
    print("=== 最终测试 ===\n")

    from phone_agent.adb.screenshot import get_screenshot

    # 获取截图
    screenshot = get_screenshot()

    print(f"截图尺寸: {screenshot.width}x{screenshot.height}")
    print(f"是否标记为敏感屏幕: {screenshot.is_sensitive}")

    if screenshot.is_sensitive:
        print("\n✅ 成功！敏感屏幕检测已修复。")
        print("GUI现在应该会正确显示'敏感内容'提示。")
    else:
        print("\n❌ 问题仍然存在，图像未被标记为敏感屏幕。")

if __name__ == "__main__":
    test_final()