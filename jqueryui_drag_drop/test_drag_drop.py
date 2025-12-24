from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://jqueryui.com/droppable/"


def test_drag_and_drop_positive(driver):
    driver.get(URL)

    # Switch to iframe
    frame = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "demo-frame"))
    )
    driver.switch_to.frame(frame)

    # Locate elements
    source = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "draggable"))
    )
    target = driver.find_element(By.ID, "droppable")

    # Perform drag and drop
    ActionChains(driver).drag_and_drop(source, target).perform()

    # Validate success text
    assert "Dropped!" in target.text


def test_drag_and_drop_negative(driver):
    driver.get(URL)

    # Switch to iframe
    frame = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "demo-frame"))
    )
    driver.switch_to.frame(frame)

    target = driver.find_element(By.ID, "droppable")

    # Validate default text (no drop)
    assert "Drop here" in target.text
