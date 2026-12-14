

from playwright.sync_api import sync_playwright, expect
with sync_playwright() as playwright:

# открытие браузера
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()

# переход по ссылке
    page.goto(
        "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration"
    )
    registration_button = page.get_by_test_id('registration-page-registration-button')
    expect(registration_button).to_be_disabled()

# проверка видимости логина пароля и кнопки


    registration_email_input = page.get_by_test_id('registration-form-email-input').locator('input')
    expect(registration_email_input).to_be_visible()
    registration_email_input.fill('user.name@gmail.com')

    username_input = page.get_by_test_id('registration-form-username-input').locator('input')
    username_input.fill("username")

    registration_password_input = page.get_by_test_id('registration-form-password-input').locator('input')
    expect(registration_password_input).to_be_visible()
    registration_password_input.fill('password')

    expect(registration_button).to_be_enabled()
