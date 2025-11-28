import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "http://127.0.0.1:5000"


@pytest.mark.usefixtures("browser")
class TestITLATaskManager:

    def test_01_homepage_brand(self, browser):
        browser.get(BASE_URL + "/")
        wait = WebDriverWait(browser, 10)
        brand = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".navbar-brand")))
        assert "ITLA Task Manager" in brand.text
        print("Marca ITLA Task Manager encontrada en navbar")

    def test_02_login_form_fields(self, browser):
        browser.get(BASE_URL + "/")
        wait = WebDriverWait(browser, 10)
        user_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder=Usuario]")))
        pwd_input = browser.find_element(By.CSS_SELECTOR, "input[placeholder=Contraseña]")
        assert user_input.is_displayed()
        assert pwd_input.is_displayed()
        print("Campos Usuario y Contraseña visibles")

    def test_03_login_button_exists(self, browser):
        browser.get(BASE_URL + "/")
        wait = WebDriverWait(browser, 10)
        btn = wait.until(EC.presence_of_element_located((By.XPATH, "//button[contains(text(), 'Entrar')]")))
        assert btn.is_displayed()
        print("Botón Entrar visible")

    def test_05_create_task_button(self, browser):
        browser.get(BASE_URL + "/tasks")
        wait = WebDriverWait(browser, 10)
        create_btn = wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(text(), 'Crear nueva tarea')]")))
        assert create_btn.is_displayed()
        print("Botón Crear nueva tarea visible")

    def test_06_create_task_form(self, browser):
        browser.get(BASE_URL + "/task/create")
        wait = WebDriverWait(browser, 10)
        title_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[name=title]")))
        guardar_btn = browser.find_element(By.XPATH, "//button[contains(text(), 'Guardar')]")
        assert title_input.is_displayed()
        assert guardar_btn.is_displayed()
        print("Formulario de crear tarea visible con campo título y botón Guardar")


