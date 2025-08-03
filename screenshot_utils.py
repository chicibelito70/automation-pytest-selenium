import os
import shutil

def save_screenshot(driver, filename, test_name, folder="screenshots"):
    test_folder = os.path.join(folder, test_name)
    os.makedirs(test_folder, exist_ok=True)
    path = os.path.join(test_folder, filename)
    driver.save_screenshot(path)

def clear_screenshots(folder="screenshots"):
    if os.path.exists(folder):
        for file_or_dir in os.listdir(folder):
            file_path = os.path.join(folder, file_or_dir)
            if os.path.isfile(file_path):
                os.remove(file_path)
            elif os.path.isdir(file_path):
                # Borra subcarpetas y su contenido
                for subfile in os.listdir(file_path):
                    os.remove(os.path.join(file_path, subfile))
                os.rmdir(file_path)