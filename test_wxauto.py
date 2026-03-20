"""
wxauto 测试脚本
这个脚本演示了 wxauto 的基本功能
"""
from wxauto import WeChat

def main():
    print("=" * 50)
    print("wxauto 测试脚本")
    print("=" * 50)

    try:
        # 初始化微信实例
        print("\n1. 正在初始化微信实例...")
        wx = WeChat()
        print("✓ 微信实例初始化成功")

        # 获取当前聊天窗口信息
        print("\n2. 获取当前聊天窗口消息...")
        msgs = wx.GetAllMessage()

        if msgs:
            print(f"✓ 成功获取 {len(msgs)} 条消息")
            print("\n最近的几条消息:")
            for i, msg in enumerate(msgs[-5:], 1):  # 显示最后5条消息
                print(f"  {i}. {msg.sender}: {msg.content[:50]}...")  # 只显示前50个字符
        else:
            print("当前聊天窗口没有消息")

        print("\n" + "=" * 50)
        print("测试完成!")
        print("=" * 50)

    except Exception as e:
        print(f"\n❌ 错误: {e}")
        print("\n请确保:")
        print("  1. 微信已经登录")
        print("  2. 微信窗口已打开")
        print("  3. 已安装所有依赖: pip install -e .")

if __name__ == "__main__":
    main()
