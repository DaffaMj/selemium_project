import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def driver():
    """Setup dan teardown browser"""
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()


def test_login_success(driver):
    """Test login ke Practice Software Testing"""
    driver.get("https://practicesoftwaretesting.com/")

    wait = WebDriverWait(driver, 10)

    # Klik tombol Sign in
    login_button = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Sign in")))
    login_button.click()

    # Tunggu form login muncul
    wait.until(EC.presence_of_element_located((By.ID, "email")))

    # Isi form login
    driver.find_element(By.ID, "email").send_keys("daffastudent26@gmail.com")
    driver.find_element(By.ID, "password").send_keys("#Daffa26fr")

    # Klik tombol login
    driver.find_element(By.XPATH, "//button[contains(text(), 'Sign in')]").click()

    # Tunggu proses login selesai
    time.sleep(3)

    # 🔍 Assertion: pastikan user berhasil login
    assert "dashboard" in driver.current_url.lower() or "account" in driver.page_source.lower(), "Login gagal!"

    print("✅ Automation login berhasil dijalankan tanpa error!")