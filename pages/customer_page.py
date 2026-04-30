class CustomerPage:
    def __init__(self, page):
        self.page = page
        self.balance_val = page.locator(".borderM strong:nth-child(2)")
        self.deposit_tab = page.get_by_role("button", name="Deposit")
        self.withdraw_tab = page.get_by_role("button", name="Withdrawl")
        self.amount_input = page.locator("input[placeholder='amount']")
        self.submit_btn = page.locator("button[type='submit']")
        self.message = page.locator("span.error")
        self.logout_btn = page.get_by_role("button", name="Logout")

    def deposit_money(self, amount):
        self.deposit_tab.click()
        self.amount_input.fill(str(amount))
        self.submit_btn.click()

    def withdraw_money(self, amount):
        self.withdraw_tab.click()
        self.page.wait_for_timeout(500) # Small wait for UI transition
        self.amount_input.fill(str(amount))
        self.submit_btn.click()

    def get_balance(self):
        return int(self.balance_val.inner_text())
