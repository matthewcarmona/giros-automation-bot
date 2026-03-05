from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
import datetime as dt
import time as t
from os import listdir
from os.path import join

# ===============================
# VARIABLES DEL ENTORNO
# ===============================

path = GetVar("workfolder_path")
reports = GetVar("reports")
credentials = GetVar("credentials")
checklist = GetVar("checklist")

max_time = 4000

# ===============================
# CONFIGURACIÓN DEL NAVEGADOR
# ===============================

chrome_options = webdriver.ChromeOptions()
prefs = {"download.default_directory": join(path, "reports")}
chrome_options.add_experimental_option("prefs", prefs)

driver = webdriver.Chrome(options=chrome_options)
driver.delete_all_cookies()

print(f"INFO [{dt.datetime.now()}] Robot execution started.")

driver.get(credentials.get("url"))

# ===============================
# FUNCIONES
# ===============================

def web_available():
    try:
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located(
                (By.NAME, "login")
            )
        )
        return True
    except TimeoutException:
        return False


def login():
    login_input = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "login"))
    )
    login_input.send_keys(credentials.get("username"))

    password_input = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "password"))
    )
    password_input.send_keys(credentials.get("password"))

    driver.find_element(
        By.XPATH,
        "/html/body/table/tbody/tr[3]/td/form/table/tbody/tr[3]/td/table/tbody/tr/td/a"
    ).click()


def login_successful():
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                (By.XPATH, "/html/body/table/tbody/tr[1]/td/table/tbody/tr/td[2]/a")
            )
        )
        return True
    except TimeoutException:
        return False


def set_report_menu(report):
    driver.switch_to.frame("frmNews")

    for opt in report.get("path"):
        driver.find_element(
            By.CSS_SELECTOR,
            f'.menuTitle[title="{opt}"], .submenutitle[title="{opt}"]'
        ).click()
        t.sleep(1)

    driver.switch_to.default_content()


def set_report_date(report, yesterday, last_year):
    dates = report.get("dates")

    iframe = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "frmContents"))
    )
    driver.switch_to.frame(iframe)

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
            EC.element_to_be_clickable((By.ID, dates[0]))
        )
        from_date.clear()
        from_date.send_keys(yesterday)
        from_date.send_keys(Keys.ENTER)


def set_report_options(report):
    for key in ["origins", "columns", "hierarchies", "formats"]:
        values = report.get(key)
        if values:
            for value in values:
                try:
                    element = WebDriverWait(driver, 5).until(
                        EC.element_to_be_clickable((By.ID, value))
                    )
                    element.click()
                except:
                    pass


# ===============================
# EJECUCIÓN PRINCIPAL
# ===============================

if web_available():

    print(f"INFO [{dt.datetime.now()}] Access to website.")

    login()

    if login_successful():

        print(f"INFO [{dt.datetime.now()}] Login successful.")

        yesterday_date = dt.datetime.today()
        last_year = (yesterday_date - dt.timedelta(days=365)).strftime("%d-%m-%Y")
        yesterday = yesterday_date.strftime("%d-%m-%Y")

        home_url = driver.current_url

        for i, report in enumerate(reports):
            print(f"INFO [{dt.datetime.now()}] Generating report {i+1}")

            driver.execute_script(f'window.open("{home_url}");')
            driver.switch_to.window(driver.window_handles[-1])

            set_report_menu(report)
            set_report_date(report, yesterday, last_year)
            set_report_options(report)

            WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.ID, report.get("button")))
            ).click()

            driver.switch_to.default_content()
            t.sleep(1)

        # ===============================
        # ESPERA DE DESCARGAS
        # ===============================

        tic = t.perf_counter()
        reports_to_download = len(reports)

        while reports_to_download > 0 and (t.perf_counter() - tic) <= max_time:

            files_downloaded = [
                file.split(".")[0]
                for file in listdir(join(path, "reports"))
            ]

            for report in checklist:
                if report.get("report") in files_downloaded and report.get("status") != "downloaded":
                    report["status"] = "downloaded"
                    reports_to_download -= 1
                    print(f"Downloaded: {report.get('report')}")
                    print(f"Remaining: {reports_to_download}")

            t.sleep(2)

        t.sleep(30)

    else:
        print(f"ERROR [{dt.datetime.now()}] Login failed")

else:
    print(f"ERROR [{dt.datetime.now()}] Website not available")

print("Process finished.")
SetVar("checklist", checklist)
driver.quit()