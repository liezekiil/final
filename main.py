import os
import runpy
import sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
sys.path.insert(0, os.getcwd())
runpy.run_path("main.py", run_name="__main__")
