#!/usr/bin/env python3
"""测试截图功能，检查敏感屏幕检测"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_android_screenshot():
    """测试Android截图"""
    print("\n=== 测试Android截图 ===")
    try:
        from phone_agent.adb.screenshot import get_screenshot
        print("✅ Android截图模块导入成功")

        # 尝试获取截图
        screenshot = get_screenshot()
        print(f"截图尺寸: {screenshot.width}x{screenshot.height}")
        print(f"是否为敏感屏幕: {screenshot.is_sensitive}")

        # 检查是否为黑色图像
        import base64
        from io import BytesIO
        from PIL import Image

        img_data = base64.b64decode(screenshot.base64_data)
        img = Image.open(BytesIO(img_data))

        # 转换为灰度并检查平均亮度
        gray = img.convert('L')
        pixels = list(gray.getdata())
        avg_brightness = sum(pixels) / len(pixels)

        print(f"图像平均亮度: {avg_brightness:.2f} (0-255)")
        if avg_brightness < 10:
            print("⚠️  检测到黑色图像，可能是敏感屏幕")
        else:
            print("✅ 图像正常")

    except Exception as e:
        print(f"❌ Android截图测试失败: {e}")

def test_ios_screenshot():
    """测试iOS截图"""
    print("\n=== 测试iOS截图 ===")
    try:
        from phone_agent.wda import get_screenshot
        print("✅ iOS截图模块导入成功")

        # 尝试获取截图（使用默认WDA URL）
        screenshot = get_screenshot(device_id="http://localhost:8100")
        print(f"截图尺寸: {screenshot.width}x{screenshot.height}")
        print(f"是否为敏感屏幕: {screenshot.is_sensitive}")

    except Exception as e:
        print(f"❌ iOS截图测试失败: {e}")
        import traceback
        traceback.print_exc()

def test_gui_screenshot_endpoint():
    """测试GUI截图端点"""
    print("\n=== 测试GUI截图端点 ===")
    try:
        # 导入GUI的截图函数
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'AutoGLM-GUI'))
        from AutoGLM_GUI.adb_plus import capture_screenshot
        print("✅ GUI截图模块导入成功")

        # 尝试获取截图
        screenshot = capture_screenshot()
        print(f"截图尺寸: {screenshot.width}x{screenshot.height}")
        print(f"是否为敏感屏幕: {screenshot.is_sensitive}")

    except Exception as e:
        print(f"❌ GUI截图测试失败: {e}")

if __name__ == "__main__":
    print("开始测试截图功能...")
    test_android_screenshot()
    test_ios_screenshot()
    test_gui_screenshot_endpoint()