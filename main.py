from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from funciones_agentes.obtener_precio_accion import obtener_precio_accion
from funciones_agentes.obtener_clima import obtener_clima


options = Options()
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)

while True:

    print("\n--- CHATBOT ---")
    print("1. Consultar precio de una acción")
    print("2. Consultar clima de una ciudad")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        empresa = input("Ingrese la empresa: ")
        resultado = obtener_precio_accion(driver, empresa)
        print(resultado)

    elif opcion == "2":
        ciudad = input("Ingrese la ciudad: ")
        resultado = obtener_clima(driver, ciudad)
        print(resultado)

    elif opcion == "3":
        break

    else:
        print("Opción no válida.")

driver.quit()