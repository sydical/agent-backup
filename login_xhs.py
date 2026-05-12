"""
小红书创作者后台登录 - 自动保存状态
检测到登录成功后自动保存，无需手动干预
"""

from playwright.sync_api import sync_playwright
import os
import time

AUTH_FILE = "/root/.openclaw/workspace/xhs_auth.json"
URL = "https://creator.xiaohongshu.com"

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            args=["--no-sandbox"]
        )
        context = browser.new_context(
            viewport={"width": 1280, "height": 800},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )

        # 如果已有保存的状态，先加载
        if os.path.exists(AUTH_FILE):
            print(f"✅ 加载已有状态: {AUTH_FILE}")
            context.set_storage_state(AUTH_FILE)

        page = context.new_page()
        print(f"🔗 打开: {URL}")
        page.goto(URL, timeout=60000)

        # 检查是否需要登录（URL 是否跳转到了登录页）
        time.sleep(2)

        # 等待登录成功（检测 URL 变化或页面元素）
        try:
            page.wait_for_url("**creator.xiaohongshu.com/**", timeout=30000)
            print("✅ 检测到已登录！")
        except Exception:
            print("⏳ 未登录，等待微信扫码...")

            # 等待扫码登录，最多等3分钟
            try:
                page.wait_for_url("**creator.xiaohongshu.com/**", timeout=180000)
                print("✅ 扫码登录成功！")
            except Exception as e:
                print(f"⏰ 等待超时: {e}")
                page.screenshot(path="/root/.openclaw/workspace/xhs_login_timeout.png")
                print("已截图: xhs_login_timeout.png")

        # 截图确认
        page.screenshot(path="/root/.openclaw/workspace/xhs_logged_in.png", full_page=True)
        print("📸 已截图: xhs_logged_in.png")

        # 自动保存登录状态
        print(f"💾 保存登录状态到: {AUTH_FILE}")
        context.storage_state(path=AUTH_FILE)

        # 验证保存成功
        if os.path.exists(AUTH_FILE):
            size = os.path.getsize(AUTH_FILE)
            print(f"✅ 状态已保存！文件大小: {size} bytes")
        else:
            print("❌ 状态保存失败")

        browser.close()
        print("🎉 完成！")

if __name__ == "__main__":
    main()
