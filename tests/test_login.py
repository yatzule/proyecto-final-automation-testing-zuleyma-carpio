from pages.login_page import LoginPage
import pytest
from utils.reader import read_user_csv

@pytest.mark.parametrize(
        "data",read_user_csv())
def test_login_exitoso(driver,data):
    login_page = LoginPage(driver)

    driver.get("https://www.saucedemo.com/")

    login_page.login(data["usuario"],data["password"])

    if (data["tipo_usuario"] == "True"):
        print(data["tipo_usuario"])
        assert "/inventory.html" in driver.current_url

    elif data["tipo_usuario"] == "False":
        error = login_page.obtener_mensaje_error()
        print(error)
        assert "Epic sadface" in error
