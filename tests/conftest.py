import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pathlib import Path

@pytest.fixture
def driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def app_url():
    # app folder la irukura index.html oda path
    path = Path(__file__).resolve().parent.parent / "index.html"
    return path.as_uri()

    # option.add_arguments("--headless=new")