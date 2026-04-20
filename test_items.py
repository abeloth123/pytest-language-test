import time
from selenium.webdriver.common.by import By

link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207"


def test_add_to_cart_button_exists(browser):
    browser.get(link)
    time.sleep(30)  # чтобы ты успела посмотреть на кнопку
    button = browser.find_elements(By.CSS_SELECTOR, ".btn-add-to-basket")
    assert len(button) > 0, "Кнопка добавления в корзину не найдена"
