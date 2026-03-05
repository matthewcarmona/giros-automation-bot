from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
import datetime as dt
import time as t
from os import listdir
import os
import json

# ==============================
# VARIABLES BASE DINÁMICAS

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(BASE_DIR, "reports")

# Cargar credenciales desde config.json
with open(os.path.join(BASE_DIR, "config.json"), encoding="utf-8") as f:
    credentials = json.load(f)

# Cargar configuración de reportes desde config/Rutas.json
with open(os.path.join(BASE_DIR, "config", "Rutas.json"), encoding="utf-8") as f:
    reports = json.load(f)

# Checklist inicial
checklist = [
    {'report': 'reporteGirosEnviadosEstados', 'status': 'NA'},
    {'report': 'reporteGirosPagados', 'status': 'NA'},
    {'report': 'reporteGirosAnulados', 'status': 'NA'},
    {'report': 'reporteConciliacionGiros', 'status': 'NA'}
]

# Crear carpeta reports si no existe
if not os.path.exists(path):
    os.makedirs(path)

# ==============================
# OPCIONES DEL NAVEGADOR

chrome_options = webdriver.ChromeOptions()
prefs = {"download.default_directory": path}
chrome_options.add_experimental_option("prefs", prefs)

# ==============================
# FUNCIONES

def web_available(driver: webdriver.Chrome) -> bool:
    try:
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located(
                (By.XPATH, "/html/body/table/tbody/tr[3]/td/form/table/tbody/tr[3]/td/table/tbody/tr/td/a")
            )
        )
    except TimeoutException:
        return False
    else:
        return True


def login_succesfull(driver: webdriver.Chrome) -> bool:
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                (By.XPATH, "/html/body/table/tbody/tr[1]/td/table/tbody/tr/td[2]/a")
            )
        )
    except TimeoutException:
        return False
    else:
        return True


def login(driver: webdriver.Chrome, credentials: dict) -> None:
    login_input = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.NAME, "login"))
    )
    login_input.send_keys(credentials.get("username"))

    password_input = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.NAME, "password"))
    )
    password_input.send_keys(credentials.get("password"))

    driver.find_element(
        By.XPATH,
        "/html/body/table/tbody/tr[3]/td/form/table/tbody/tr[3]/td/table/tbody/tr/td/a",
    ).click()


def set_report_menu(driver: webdriver.Chrome, report: dict) -> None:
    driver.switch_to.frame("frmNews")
    for j, opt in enumerate(report.get("path")):
        if j == 0:
            driver.find_element(
                By.CSS_SELECTOR, f'.menuTitle[title="{opt}"]'
            ).click()
        else:
            driver.find_element(
                By.CSS_SELECTOR, f'.submenutitle[title="{opt}"]'
            ).click()
        t.sleep(1)
    driver.switch_to.default_content()


def set_report_date(driver: webdriver.Chrome, report: dict, yesterday: str, last_year: str) -> None:
    dates = report.get("dates")
    if len(dates) > 1:
        from_date = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, dates[0]))
        )
        from_date.clear()
        from_date.send_keys(last_year)
        from_date.send_keys(Keys.ENTER)

        to_date = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, dates[1]))
        )
        to_date.clear()
        to_date.send_keys(yesterday)
        to_date.send_keys(Keys.ENTER)
    else:
        from_date = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, dates[0]))
        )
        from_date.clear()
        from_date.send_keys(yesterday)
        from_date.send_keys(Keys.ENTER)


def set_report_origins(driver: webdriver.Chrome, report: dict) -> None:
    origins = report.get("origins")
    if origins:
        for origin in origins:
            radio = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.ID, origin))
            )
            radio.click()


def set_report_formats(driver: webdriver.Chrome, report: dict) -> None:
    formats = report.get("formats")
    if formats:
        for _format in formats:
            radio = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.ID, _format))
            )
            radio.click()


def set_report_hour(driver: webdriver.Chrome) -> None:
    hour = "00:00-10:00"
    driver.find_element(
        By.XPATH, f'//option[contains(text(), "{hour}")]'
    ).click()


# ==============================
# EJECUCIÓN

max_time = 80
driver = webdriver.Chrome(options=chrome_options)

driver.delete_all_cookies()
print(f"INFO [{dt.datetime.now()}] Robot execution started.")

driver.get(url=credentials.get("url"))

if web_available(driver):
    print(f"INFO [{dt.datetime.now()}] Access to website.")
    login(driver, credentials)

    if login_succesfull(driver):
        print(f"INFO [{dt.datetime.now()}] Login successful.")
        home = driver.current_url

        yesterday_date = dt.datetime.today()
        yesterday_str = yesterday_date.strftime("%d-%m-%Y")
        last_year_str = yesterday_str

        current_tab = 0

        for i, report in enumerate(reports):
            print(f"INFO [{dt.datetime.now()}] Generating report {i+1}.")
            driver.execute_script(f'window.open("{home}");')
            driver.switch_to.window(driver.window_handles[current_tab + 1])
            current_tab += 1

            set_report_menu(driver, report)

            iframe = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.ID, "frmContents"))
            )
            driver.switch_to.frame(iframe)

            set_report_date(driver, report, yesterday_str, last_year_str)
            set_report_origins(driver, report)
            set_report_formats(driver, report)

            if report.get("title") == "ReportesMCG":
                set_report_hour(driver)

            WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.ID, report.get("button")))
            ).click()

            driver.switch_to.default_content()
            t.sleep(1)

        print("Downloading reports...")

    else:
        print("ERROR: Login failed")
else:
    print("ERROR: Website not available")

print("Process finished.")
driver.quit()