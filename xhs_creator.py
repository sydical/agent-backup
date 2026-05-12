"""
小红书创作者后台自动化
用法:
  python3 xhs_creator.py                          # 默认操作：截取后台截图
  python3 xhs_creator.py --action publish         # 发布笔记
  python3 xhs_creator.py --action stats           # 查看数据
  python3 xhs_creator.py --action login           # 重新登录
"""

import os
import sys
import argparse

from playwright.sync_api import sync_playwright

AUTH_FILE = "/root/.openclaw/workspace/xhs_cookies.json"
URL_CREATOR = "https://creator.xiaohongshu.com"
URL_LOGIN = "https://creator.xiaohongshu.com/login"

def get_browser_context():
    """创建带登录状态的浏览器上下文"""
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,  # 无头模式（服务器环境）
            args=["--no-sandbox", "--disable-dev-shm-usage"]
        )

        # 构建 context 参数
        context_options = {
            "viewport": {"width": 1280, "height": 800},
            "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }

        # 如果有保存的登录状态，加载它
        if os.path.exists(AUTH_FILE):
            context_options["storage_state"] = AUTH_FILE
        else:
            print("⚠️  未找到登录状态，请先运行 --action login")

        context = browser.new_context(**context_options)

        yield browser, context

def action_login():
    """登录并保存状态"""
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            args=["--no-sandbox"]
        )
        context = browser.new_context(
            viewport={"width": 1280, "height": 800},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )

        page = context.new_page()
        print(f"🔗 打开: {URL_LOGIN}")
        page.goto(URL_LOGIN, timeout=60000)

        print("⏳ 等待微信扫码登录（最多等待3分钟）...")
        try:
            page.wait_for_url("**creator.xiaohongshu.com/**", timeout=180000)
            print("✅ 登录成功！")
        except Exception as e:
            print(f"⏰ 等待超时: {e}")
            page.screenshot(path="/root/.openclaw/workspace/xhs_login_timeout.png")
            print("📸 已截图: xhs_login_timeout.png")
            browser.close()
            return

        # 保存登录状态
        context.storage_state(path=AUTH_FILE)
        print(f"💾 状态已保存: {AUTH_FILE}")

        page.screenshot(path="/root/.openclaw/workspace/xhs_logged_in.png", full_page=True)
        print("📸 已截图: xhs_logged_in.png")

        browser.close()
        print("🎉 完成！")

def action_screenshot():
    """截取创作者后台截图"""
    print("📸 截取创作者后台...")
    for browser, context in get_browser_context():
        page = context.new_page()
        page.goto(URL_CREATOR, timeout=60000)
        page.wait_for_timeout(3000)  # 等待页面加载

        page.screenshot(path="/root/.openclaw/workspace/xhs_creator_dashboard.png", full_page=True)
        print("✅ 已保存: xhs_creator_dashboard.png")

        browser.close()

def action_stats():
    """查看数据概览"""
    print("📊 查看数据概览...")
    for browser, context in get_browser_context():
        page = context.new_page()
        page.goto(URL_CREATOR + "/dashboard", timeout=60000)
        page.wait_for_timeout(3000)

        page.screenshot(path="/root/.openclaw/workspace/xhs_stats.png", full_page=True)
        print("✅ 已保存: xhs_stats.png")

        # 获取关键数据
        try:
            stats_text = page.inner_text("body")
            print("\n📈 页面内容预览:")
            print(stats_text[:500])
        except:
            pass

        browser.close()

def action_publish():
    """发布笔记（模板）"""
    print("📝 发布笔记...")
    print("⚠️  发布功能需要更多配置，请先手动测试登录状态")

    for browser, context in get_browser_context():
        page = context.new_page()
        page.goto(URL_CREATOR + "/publish", timeout=60000)
        page.wait_for_timeout(3000)

        page.screenshot(path="/root/.openclaw/workspace/xhs_publish.png", full_page=True)
        print("✅ 已保存: xhs_publish.png")

        browser.close()

def main():
    parser = argparse.ArgumentParser(description="小红书创作者后台自动化")
    parser.add_argument("--action", "-a", default="screenshot",
                        choices=["login", "screenshot", "stats", "publish"],
                        help="操作类型")
    args = parser.parse_args()

    if args.action == "login":
        action_login()
    elif args.action == "screenshot":
        action_screenshot()
    elif args.action == "stats":
        action_stats()
    elif args.action == "publish":
        action_publish()

if __name__ == "__main__":
    main()
