from config import Config

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.customer_login_btn = page.get_by_role("button", name="Customer Login")
        self.user_dropdown = page.locator("#userSelect")
        self.login_btn = page.get_by_role("button", name="Login")

    def navigate(self):
        self.page.goto(Config.BASE_URL)

    def login_as_customer(self, name):
        self.customer_login_btn.click()
        self.user_dropdown.select_option(label=name)
        self.login_btn.click()
