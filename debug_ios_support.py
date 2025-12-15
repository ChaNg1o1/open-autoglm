#!/usr/bin/env python3
"""调试 iOS 支持导入问题"""

import sys
import os
sys.path.insert(0, '/Users/chang1o/Downloads/Open-AutoGLM')
sys.path.insert(0, '/Users/chang1o/Downloads/Open-AutoGLM/AutoGLM-GUI')

print("Python Path:")
for p in sys.path:
    print(f"  - {p}")

print("\n测试导入...")

# 测试 agents.py 中的导入逻辑
print("\n1. 测试基础模块...")
try:
    from phone_agent import PhoneAgent
    print("✅ PhoneAgent 导入成功")
except Exception as e:
    print(f"❌ PhoneAgent 导入失败: {e}")

try:
    from phone_agent.agent import AgentConfig
    print("✅ AgentConfig 导入成功")
except Exception as e:
    print(f"❌ AgentConfig 导入失败: {e}")

try:
    from phone_agent.model import ModelConfig
    print("✅ ModelConfig 导入成功")
except Exception as e:
    print(f"❌ ModelConfig 导入失败: {e}")

print("\n2. 测试 iOS 模块...")
try:
    from phone_agent.agent_ios import PhoneAgentIOS, AgentConfig as AgentConfigIOS
    print("✅ PhoneAgentIOS 和 AgentConfigIOS 导入成功")
    IOS_SUPPORT = True
except ImportError as e:
    print(f"❌ iOS 模块导入失败: {e}")
    IOS_SUPPORT = False
    PhoneAgentIOS = None
    AgentConfigIOS = None

print(f"\nIOS_SUPPORT = {IOS_SUPPORT}")

# 测试 WDA 模块
print("\n3. 测试 WDA 模块...")
try:
    from phone_agent.wda import set_wda_url
    print("✅ WDA set_wda_url 导入成功")
except ImportError as e:
    print(f"❌ WDA 模块导入失败: {e}")

# 测试 handler_ios
print("\n4. 测试 handler_ios...")
try:
    from phone_agent.actions.handler_ios import ActionHandlerIOS
    print("✅ ActionHandlerIOS 导入成功")
except ImportError as e:
    print(f"❌ ActionHandlerIOS 导入失败: {e}")

# 测试完整的 agents 导入
print("\n5. 测试完整的 agents.py 导入逻辑...")
try:
    exec(open('/Users/chang1o/Downloads/Open-AutoGLM/AutoGLM-GUI/AutoGLM_GUI/api/agents.py').read())
    print("✅ agents.py 执行成功")
except Exception as e:
    print(f"❌ agents.py 执行失败: {e}")
    import traceback
    traceback.print_exc()