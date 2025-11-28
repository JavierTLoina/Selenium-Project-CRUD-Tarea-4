#!/usr/bin/env python
"""
Script para ejecutar tests y generar un reporte HTML profesional.
Uso: python run_tests.py
"""

import subprocess
import sys
import json
import re
from datetime import datetime
from pathlib import Path

def run_tests():
    """Ejecuta pytest y retorna un dict con los resultados."""
    print("🚀 Ejecutando tests con pytest-html...")
    
    # Ejecutar pytest con output JSON para capturar resultados
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "tests/test_app.py",
            "-v",
            "--tb=short",
            "--html=report.html",
            "--self-contained-html",
        ],
        capture_output=True,
        text=True
    )
    
    print(result.stdout)
    if result.stderr:
        print(result.stderr)
    
    return result.returncode == 0

if __name__ == "__main__":
    success = run_tests()
    if success:
        print("\n✅ Tests completados exitosamente!")
        print("📊 Abre report.html en tu navegador para ver los resultados.")
    else:
        print("\n⚠️ Algunos tests fallaron. Revisa report.html para detalles.")
    sys.exit(0 if success else 1)
