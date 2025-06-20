@echo off
python -m venv venv
call venv\Scripts\activate.bat
pip install -r requirements.txt
pip freeze > requirements.txt
code .