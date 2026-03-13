from selenium.webdriver.common.by import By
from time import sleep

def obtener_clima(driver, ciudad):

    driver.get(f"https://www.google.com/search?q=clima+{ciudad}")

    sleep(5)

    try:
        ciudad_nombre = driver.find_element(By.ID, "wob_loc").text
        temperatura = driver.find_element(By.ID, "wob_tm").text
        clima = driver.find_element(By.ID, "wob_dc").text

        return f"El clima en {ciudad_nombre} es {clima} con {temperatura}°C."

    except Exception:
        return "No se pudo obtener el clima en este momento."