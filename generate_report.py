#!/usr/bin/env python
"""
Script para generar un reporte HTML profesional de los tests de Selenium.
Ejecuta: python generate_report.py
"""

import subprocess
import sys
from datetime import datetime
from pathlib import Path

# Ejecutar pytest con html report
print("🚀 Ejecutando tests con pytest-html...")
result = subprocess.run(
    [
        sys.executable,
        "-m",
        "pytest",
        "tests/test_app.py",
        "-v",
        "--html=report.html",
        "--self-contained-html",
    ],
    capture_output=False
)

if result.returncode == 0:
    print("\n✅ Tests completados exitosamente!")
    print("📊 Reporte generado en: report.html")
    print("Abre report.html en tu navegador para ver los resultados.")
else:
    print("\n❌ Algunos tests fallaron. Revisa report.html para detalles.")
    sys.exit(1)
