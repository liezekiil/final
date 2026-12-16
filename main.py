import os
import runpy
import shutil
import sys

root_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(root_dir, "src")
data_dir = os.getenv("DATA_DIR", "/app/data")

os.makedirs(data_dir, exist_ok=True)
# Создаем папку для бэкапов внутри src, чтобы не падал background_runner
os.makedirs(os.path.join(src_dir, "backups"), exist_ok=True)

for filename in ("config.ini", "data.db"):
    root_file = os.path.join(root_dir, filename)
    persisted_file = os.path.join(data_dir, filename)
    src_file = os.path.join(src_dir, filename)

    if not os.path.exists(persisted_file) and os.path.exists(root_file):
        shutil.copy2(root_file, persisted_file)

    if os.path.exists(persisted_file):
        if os.path.islink(src_file) or os.path.exists(src_file):
            os.remove(src_file)
        os.symlink(persisted_file, src_file)

os.chdir(src_dir)
sys.path.insert(0, src_dir)
runpy.run_path("main.py", run_name="__main__")
