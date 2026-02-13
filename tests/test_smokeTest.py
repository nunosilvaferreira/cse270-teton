import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE = "http://127.0.0.1:5500/teton/1.6/"

class TestSmokeTest:

  def setup_method(self, method):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    self.driver = webdriver.Chrome(options=options)
    self.wait = WebDriverWait(self.driver, 12)

  def teardown_method(self, method):
    self.driver.quit()

  def test_01_logo_title_header(self):
    self.driver.get(BASE + "index.html")
    self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".header-logo img")))
    assert self.driver.find_element(By.CSS_SELECTOR, ".header-title h1").text == "Teton Idaho"
    assert self.driver.find_element(By.CSS_SELECTOR, ".header-title h2").text == "Chamber of Commerce"
    assert self.driver.title == "Teton Idaho CoC"

  def test_02_spotlights_and_join(self):
    self.driver.get(BASE + "index.html")
    self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".main-spotlight")))
    self.wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Join Us!"))).click()
    self.wait.until(EC.url_contains("join.html"))

  def test_03_directory_grid_list(self):
    self.driver.get(BASE + "directory.html")
    self.wait.until(EC.element_to_be_clickable((By.ID, "directory-grid"))).click()
    self.wait.until(lambda d: "Teton Turf and Tree" in d.find_element(By.ID, "directory-data").text)
    self.wait.until(EC.element_to_be_clickable((By.ID, "directory-list"))).click()
    self.wait.until(lambda d: "Teton Turf and Tree" in d.find_element(By.ID, "directory-data").text)

  def test_04_join_form_next_email(self):
    self.driver.get(BASE + "join.html")
    self.wait.until(EC.presence_of_element_located((By.NAME, "fname"))).send_keys("John")
    self.driver.find_element(By.NAME, "lname").send_keys("Doe")
    self.driver.find_element(By.NAME, "bizname").send_keys("Example Business")
    self.driver.find_element(By.NAME, "biztitle").send_keys("Owner")
    self.driver.find_element(By.NAME, "submit").click()
    self.wait.until(EC.presence_of_element_located((By.NAME, "email")))

  def test_05_admin_invalid_login(self):
    self.driver.get(BASE + "admin.html")
    self.wait.until(EC.presence_of_element_located((By.ID, "username"))).send_keys("wronguser")
    self.driver.find_element(By.ID, "password").send_keys("wrongpass")
    self.driver.find_element(By.CSS_SELECTOR, ".mysubmit").click()
    self.wait.until(lambda d: "Invalid username and password." in d.page_source)
