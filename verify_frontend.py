from playwright.sync_api import sync_playwright

def verify_auth_and_icons():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # 1. Register first user (Admin)
        page.goto("http://localhost:5006/register")
        page.screenshot(path="/home/jules/verification/01_register_page.png")

        page.fill('input[name="username"]', 'adminuser')
        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')

        # Should be redirected to login with success message
        page.screenshot(path="/home/jules/verification/02_login_after_register.png")

        # 2. Login as Admin
        page.fill('input[name="username"]', 'adminuser')
        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')

        # Should be at index page
        page.screenshot(path="/home/jules/verification/03_index_page.png")

        # 3. Check Admin Link
        # Access admin page
        page.goto("http://localhost:5006/admin")
        page.screenshot(path="/home/jules/verification/04_admin_page.png")

        # Logout
        page.goto("http://localhost:5006/logout")
        page.screenshot(path="/home/jules/verification/05_logout.png")

        # 4. Register second user
        page.goto("http://localhost:5006/register")
        page.fill('input[name="username"]', 'user2')
        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')

        # Should see message about waiting for approval
        page.screenshot(path="/home/jules/verification/06_user2_registered.png")

        # 5. Login as user2 (should be pending)
        page.fill('input[name="username"]', 'user2')
        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')
        # Should stay on login with warning
        page.screenshot(path="/home/jules/verification/07_user2_login_fail.png")

        # 6. Login as Admin again to approve
        page.fill('input[name="username"]', 'adminuser')
        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')
        page.goto("http://localhost:5006/admin")

        # Approve user2
        # Find Approve button for user2
        # For simplicity, just screenshot the admin table with user2 pending
        page.screenshot(path="/home/jules/verification/08_admin_page_with_pending.png")

        browser.close()

if __name__ == "__main__":
    verify_auth_and_icons()
