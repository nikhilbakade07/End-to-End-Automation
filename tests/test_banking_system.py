import pytest
from pages.login_page import LoginPage
from pages.customer_page import CustomerPage
from pages.transaction_page import TransactionPage
from utils.logger import get_logger

log = get_logger()


@pytest.mark.parametrize("user", ["Hermoine Granger"])
def test_banking_end_to_end(page, user):
    login = LoginPage(page)
    customer = CustomerPage(page)
    trans = TransactionPage(page)

    # 1. Login
    login.navigate()
    login.login_as_customer(user)
    log.info(f"Logged in as {user}")

    # 2. Deposit
    initial_balance = customer.get_balance()
    customer.deposit_money(500)
    assert customer.message.inner_text() == "Deposit Successful"
    assert customer.get_balance() == initial_balance + 500
    log.info("Deposit successful")

    # 3. Withdrawal (Success)
    customer.withdraw_money(200)
    assert customer.message.inner_text() == "Transaction successful"
    log.info("Withdrawal successful")

    # 4. Withdrawal (Insufficient Balance)
    customer.withdraw_money(5000)
    assert customer.message.inner_text() == "Transaction Failed. You can not withdraw amount more than the balance."
    log.info("Insufficient balance check passed")

    # 5. Transactions
    trans.open_history()
    records = trans.get_all_transactions()
    log.info(f"Transactions found: {len(records)}")

    # 6. Logout
    customer.logout_btn.click()
    assert login.customer_login_btn.is_visible()
