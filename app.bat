@echo off
REM Set the Conda environment name
set ENV_NAME=base

REM Set the path to the Python script
REM set SCRIPT_PATH=C:\Users\ELBA\Desktop\AppINTIWAYRA\src\main2.py
set SCRIPT_PATH=C:\Users\ELBA\Desktop\AppINTIWAYRA\src\main2.py

REM Activate the Conda environment
REM call C:\Users\LENOVO\anaconda3\condabin\conda activate %ENV_NAME%
call C:\Users\ELBA\anaconda3\condabin\conda activate %ENV_NAME%

REM Run the Python script
python %SCRIPT_PATH%

REM Deactivate the environment (optional)
call conda deactivate

REM Pause to keep the window open (optional)
pause
