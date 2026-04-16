from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://www.wikipedia.org/")
    driver.maximize_window()

    wait = WebDriverWait(driver, 10)

    # Поиск поля ввода
    search_input = wait.until(
        EC.presence_of_element_located((By.ID, "searchInput"))
    )

    # Ввод текста
    search_input.send_keys("Selenium")

    # Нажатие Enter
    search_input.send_keys(Keys.RETURN)

    # Ожидание загрузки статьи
    wait.until(EC.presence_of_element_located((By.ID, "firstHeading")))

    # Скролл к футеру
    footer = driver.find_element(By.ID, "footer")
    driver.execute_script("arguments[0].scrollIntoView();", footer)

    # Скриншот
    driver.save_screenshot("wiki_result.png")

finally:
    driver.quit()