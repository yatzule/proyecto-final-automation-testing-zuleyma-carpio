from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def ingresar_usuario(self, usuario):
        campo_usuario = self.wait.until(
            EC.visibility_of_element_located((By.ID, "user-name"))
        )
        campo_usuario.clear()
        campo_usuario.send_keys(usuario)
        return self

    def ingresar_password(self, password):
        campo_password = self.driver.find_element(By.ID, "password")
        campo_password.clear()
        campo_password.send_keys(password)
        return self

    def hacer_click_login(self):
        boton_login = self.wait.until(
            EC.element_to_be_clickable((By.ID, "login-button"))
        )
        boton_login.click()

    def login(self, usuario, password):
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.hacer_click_login()
