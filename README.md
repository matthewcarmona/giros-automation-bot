# Giros Reports Automation Bot

## Description

Python automation bot developed to download, process and automatically send financial transaction reports from an internal corporate system.

The automation workflow includes:

- Automated login into the internal system
- Generation and download of reports
- Validation and organization of downloaded files
- Automated email delivery of processed reports

⚠ This project cannot be executed outside the corporate environment because it depends on internal systems and private network access.

---

## Technologies Used

- Python 3
- Selenium WebDriver
- SMTP (Office365)
- JSON configuration files

---

## Project Structure

Auto Reportes Giros/  
TXT files used as dynamic parameters for the automation process.

config/  
JSON configuration files containing report names, paths and automation settings.

modules/  
Main automation blocks (Bloque1 to Bloque8) responsible for report generation and download.

src/  
Auxiliary modules for validations, email sending and utilities.

robot.py  
Main Selenium automation script that orchestrates the process.

---

## Security

Sensitive credentials are not included in this repository.

The `.gitignore` file prevents uploading configuration files that may contain private data such as credentials or internal paths.

---

## Author

Developed by **Matthew Carmona**

Automation developer focused on process automation, scripting and operational efficiency using Python.
