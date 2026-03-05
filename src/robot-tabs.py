from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
import datetime as dt
import time as t
from os.path import join
from os import listdir
import os

# ==============================
# VARIABLES DEL ROBOT
# ==============================

path = GetVar("workfolder_path")
credentials = GetVar("credentials")
reports = GetVar("reports")

max_time = 5000
n_tabs = 5

# ==============================
# CONFIGURACIÓN CHROME
# ==============================

chrome_options = webdriver.ChromeOptions()
prefs = {"download.default_directory": join(path, "reports")}
chrome_options.add_experimental_option("prefs", prefs)

driver = webdriver.Chrome(options=chrome_options)
driver.delete_all_cookies()

print(f"INFO [{dt.datetime.now()}] Robot execution started.")

driver.get(credentials.get('url'))

# ==============================
# FUNCIONES
# ==============================

def login():
    login_input = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "login")))
    login_input.send_keys(credentials.get('username'))

    password_input = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "password")))
    password_input.send_keys(credentials.get('password'))

    driver.find_element(
        By.XPATH,
        "/html/body/table/tbody/tr[3]/td/form/table/tbody/tr[3]/td/table/tbody/tr/td/a"
    ).click()


def set_report_menu(report):
    driver.switch_to.frame("frmNews")

    for opt in report.get('path'):
        driver.find_element(
            By.CSS_SELECTOR,
            f'.menuTitle[title="{opt}"], .submenutitle[title="{opt}"]'
        ).click()
        t.sleep(1)

    driver.switch_to.default_content()


def set_report_date(report, yesterday):
    iframe = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "frmContents")))
    driver.switch_to.frame(iframe)

    dates = report.get('dates')

    if len(dates) > 1:
        from_date = driver.find_element(By.ID, dates[0])
        from_date.clear()
        from_date.send_keys(yesterday)

        to_date = driver.find_element(By.ID, dates[1])
        to_date.clear()
        to_date.send_keys(yesterday)
    else:
        from_date = driver.find_element(By.ID, dates[0])
        from_date.clear()
        from_date.send_keys(yesterday)


def set_report_options(report):
    if report.get("origins"):
        for origin in report.get("origins"):
            try:
                radio = driver.find_element(By.ID, origin)
                radio.click()
            except:
                pass

    if report.get("formats"):
        for fmt in report.get("formats"):
            try:
                radio = driver.find_element(By.ID, fmt)
                radio.click()
            except:
                pass


def generate_report(report, yesterday):
    set_report_menu(report)
    set_report_date(report, yesterday)
    set_report_options(report)

    driver.find_element(By.ID, report.get('button')).click()

    driver.switch_to.default_content()
    t.sleep(2)


def download_completed():
    try:
        iframe = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.ID, "frmContents")))
        driver.switch_to.frame(iframe)

        WebDriverWait(driver, 2).until(
            EC.invisibility_of_element((By.ID, "WaitImage")))
        driver.switch_to.default_content()
        return True
    except TimeoutException:
        driver.switch_to.default_content()
        return False


# ==============================
# EJECUCIÓN PRINCIPAL
# ==============================

try:
    login()

    yesterday = (dt.datetime.today() - dt.timedelta(days=1)).strftime("%d-%m-%Y")

    home_url = driver.current_url
    home_tab = driver.current_window_handle

    # Dividir reportes en grupos de pestañas
    report_groups = [
        reports[i:i + n_tabs]
        for i in range(0, len(reports), n_tabs)
    ]

    for group in report_groups:

        for report in group:
            print(f"Generating: {report.get('title')}")

            driver.execute_script(f'window.open("{home_url}");')
            driver.switch_to.window(driver.window_handles[-1])

            generate_report(report, yesterday)

        tic = t.perf_counter()

        # Esperar descargas
        while len(driver.window_handles) > 1 and (t.perf_counter() - tic) <= max_time:

            for tab in driver.window_handles[1:]:
                driver.switch_to.window(tab)

                if download_completed():
                    t.sleep(2)
                    driver.execute_script("window.close()")

            t.sleep(1)

        driver.switch_to.window(home_tab)

except Exception as e:
    print(f"ERROR: {e}")

print("Process finished.")
driver.quit()