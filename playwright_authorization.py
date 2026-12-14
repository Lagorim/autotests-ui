from playwright.sync_api import sync_playwright, expect

# sync_playwright() - запускает Playwright, чтобы мы могли использовать его API для управления браузерами
#with — блок гарантирует, что браузер автоматически закроется после завершения работы (без необходимости вручную его закрывать)
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False) #запускаем хром с открытым окном
    page = browser.new_page() # открываем новую вкладку в браузере

    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login")

    #page.locator() — это метод Playwright для нахождения элемента на странице. Мы используем XPath, чтобы найти поле ввода "Email".
    #fill("user@gmail.com") — заполняет поле текстом "user@gmail.com".
    email_input = page.get_by_test_id('login-form-email-input').locator('input')
    email_input.fill("user.name@gmail.com")

    password_input = page.get_by_test_id('login-form-password-input').locator('input')
    password_input.fill("password")

    login_button = page.get_by_test_id('login-page-login-button')
    login_button.click()

    wrong_email_or_password_alert = page.get_by_test_id('login-page-wrong-email-or-password-alert')
    expect(wrong_email_or_password_alert).to_be_visible()
    expect(wrong_email_or_password_alert).to_have_text("Wrong email or password")

    page.wait_for_timeout(5000)


