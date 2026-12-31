from playwright.sync_api import Page
from config import BASE_URL

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.get_by_role('textbox', name='Username')
        self.password_input = page.get_by_role('textbox', name='Password')
        self.login_button = page.get_by_role('button', name='Login')
        self.error_message = page.get_by_role('alert')
        self.products_heading = page.get_by_text('Products', exact=True)

    def open(self) -> None:
        self.page.goto(BASE_URL)

    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
