# Automatización de Reportes - Giros

## Descripción

Proyecto desarrollado en Python para automatizar la descarga,
procesamiento y envío automático de reportes desde un sistema
corporativo interno mediante Selenium y SMTP.

El flujo del robot incluye:

1. Login automático al sistema interno.
2. Generación y descarga de reportes.
3. Validación de archivos descargados.
4. Envío automático por correo electrónico.

⚠ Este proyecto no es ejecutable fuera del entorno corporativo,
ya que depende de sistemas internos y red privada.

---

## Tecnologías utilizadas

- Python 3.x
- Selenium WebDriver
- SMTP (Office365)
- JSON para configuración dinámica

---

## Estructura del Proyecto

Auto Reportes Giros/
Archivos TXT utilizados como parámetros dinámicos.

config/
Archivos JSON con configuración de rutas y reportes.

modules/
Bloques principales de automatización (Bloque1 a Bloque8).

src/
Módulos auxiliares: validaciones, envío de correo y utilidades.

robot.py
Script principal de automatización Selenium.

---

## Seguridad

Las credenciales no deben almacenarse en el repositorio.
El archivo `.gitignore` evita subir archivos sensibles.

---

## Autor

Proyecto desarrollado para automatización interna corporativa.