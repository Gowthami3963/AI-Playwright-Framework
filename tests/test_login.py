import allure
from playwright.sync_api import Page, expect
from config import PASSWORD, USERNAME
from pages.login_page import LoginPage

@allure.title('Valid credentials open the Products page')
def test_valid_credentials_open_products_page(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(USERNAME, PASSWORD)
    expect(page).to_have_url('https://www.saucedemo.com/inventory.html')
    expect(login_page.products_heading).to_be_visible()

@allure.title('Invalid credentials display a login error')
def test_invalid_credentials_display_error(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login('invalid_user', 'wrong_password')
    expect(login_page.error_message).to_contain_text('Username and password do not match any user in this service')
