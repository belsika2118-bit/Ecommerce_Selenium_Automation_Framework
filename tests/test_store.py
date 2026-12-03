 install -r requirementsfrom selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_javascript_alert(driver, app_url):

    driver.get(app_url)

    # Click alert button
    driver.find_element(
        By.ID, "alert-button"
    ).click()

    # Wait for alert
    alert = WebDriverWait(driver, 5).until(
        EC.alert_is_present()
    )

    # Verify alert message
    assert alert.text == "ShopEase information alert"

    # Accept alert
    alert.accept()
