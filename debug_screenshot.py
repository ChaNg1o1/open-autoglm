#!/usr/bin/env python3
"""详细调试截图功能"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 先添加黑色图像检测函数到模块
def debug_android_screenshot():
    """调试Android截图的详细流程"""
    print("\n=== 调试Android截图流程 ===")

    # 导入模块
    from phone_agent.adb.screenshot import get_screenshot, _is_black_image
    import base64
    from io import BytesIO
    from PIL import Image

    print("✅ 导入模块成功")

    # 获取截图
    screenshot = get_screenshot()
    print(f"\n截图基本信息:")
    print(f"  尺寸: {screenshot.width}x{screenshot.height}")
    print(f"  标记为敏感屏幕: {screenshot.is_sensitive}")

    # 手动检查图像
    img_data = base64.b64decode(screenshot.base64_data)
    img = Image.open(BytesIO(img_data))

    # 转换为灰度并分析
    gray = img.convert('L')
    pixels = list(gray.getdata())
    avg_brightness = sum(pixels) / len(pixels)

    print(f"\n图像分析:")
    print(f"  图像尺寸: {img.size}")
    print(f"  图像模式: {img.mode}")
    print(f"  平均亮度: {avg_brightness:.2f}")

    # 测试黑色检测函数
    is_black = _is_black_image(img)
    print(f"  黑色检测结果: {is_black}")

    # 检查像素分布
    unique_colors = set(pixels)
    print(f"  唯一颜色数: {len(unique_colors)}")
    if len(unique_colors) == 1:
        print(f"  唯一颜色值: {list(unique_colors)[0]}")

    # 检查前10个像素
    print(f"  前10个像素值: {pixels[:10]}")

if __name__ == "__main__":
    debug_android_screenshot()