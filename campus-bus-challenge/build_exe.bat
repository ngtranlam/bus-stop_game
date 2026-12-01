@echo off
REM Build 202318055_FinalProject.exe va dong goi 202318055_FinalProject.zip (chay tren Windows).
REM Cach dung: mo Command Prompt trong thu muc campus-bus-challenge roi chay build_exe.bat
cd /d "%~dp0"

py -m pip install -r requirements.txt -r requirements-build.txt || goto :error
py -m unittest discover -s tests || goto :error
py -m PyInstaller --onefile --windowed --clean --noconfirm --name 202318055_FinalProject 202318055_FinalProject.py || goto :error
py package_submission.py || goto :error

echo.
echo Xong: dist\202318055_FinalProject.exe va submission\202318055_FinalProject.zip
exit /b 0

:error
echo Build that bai, xem thong bao loi o tren.
exit /b 1
