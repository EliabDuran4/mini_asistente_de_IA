# backend/tasks.py
import shutil
import os
from datetime import datetime
from backend.utils import log_message

def organize_files_by_extension(folder_path: str):
    """Organiza los archivos en subcarpetas por extensión."""
    if not os.path.exists(folder_path):
        log_message(f"Carpeta no encontrada: {folder_path}", "ERROR")
        return False

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isfile(file_path):
            ext = filename.split(".")[-1].lower() if "." in filename else "sin_extension"
            dest_folder = os.path.join(folder_path, ext)
            os.makedirs(dest_folder, exist_ok=True)
            shutil.move(file_path, os.path.join(dest_folder, filename))
            log_message(f"Archivo movido: {filename} -> {dest_folder}")
    return True

def generate_report(output_file="report.txt", content="Reporte generado automáticamente"):
    """Crea un reporte de texto simple."""
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"--- Reporte generado {datetime.now()} ---\n")
        f.write(content)
    log_message(f"Reporte creado en {output_file}")
    return output_file

def example_task():
    """Ejemplo de tarea genérica."""
    log_message("Tarea de ejemplo ejecutada correctamente.")
    return "✅ Ejemplo ejecutado"
