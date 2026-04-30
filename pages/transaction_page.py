class TransactionPage:
    def __init__(self, page):
        self.page = page
        self.trans_tab = page.get_by_role("button", name="Transactions")
        self.table_rows = page.locator("table tbody tr")

    def open_history(self):
        self.trans_tab.click()

    def get_all_transactions(self):
        # Stores rows in a Python List
        rows = self.table_rows.all_inner_texts()
        return [row.replace('\t', ' ') for row in rows]
