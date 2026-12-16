import os
import runpy
import sys

root_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(root_dir, "src")

# Создаем ссылки на конфиг и базу из корня внутри папки src, если их там нет
for filename in ("config.ini", "data.db"):
    src_file = os.path.join(src_dir, filename)
    root_file = os.path.join(root_dir, filename)
    if os.path.exists(root_file) and not os.path.exists(src_file):
        os.symlink(root_file, src_file)

os.chdir(src_dir)
sys.path.insert(0, src_dir)
runpy.run_path("main.py", run_name="__main__")
