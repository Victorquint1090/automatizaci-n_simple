from selenium.webdriver.common.by import By
from time import sleep

def obtener_precio_accion(driver, consulta):

    driver.get(f"https://www.google.com/search?q=precio+acción+{consulta}")

    sleep(10)

    try:
        empresa = driver.find_element(By.CSS_SELECTOR, "div.PZPZlf").text
        precio = driver.find_element(By.CSS_SELECTOR, "span[jsname='vWLAgc']").text

        return f"{empresa}: ${precio}"

    except Exception:
        return "No se pudo obtener el precio de la acción en este momento."
