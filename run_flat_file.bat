@echo off
cd /d "C:\Users\adminis\Desktop\Company Flat Report"

echo Running Company Flat File Generator...
echo.

python create_flat_file.py

IF NOT EXIST "Company_Flat_File.csv" (
    echo.
    echo **************************************
    echo   ERROR: Flat file was NOT created
    echo **************************************
) ELSE (
    echo.
    echo ======================================
    echo   SUCCESS: Flat file created
    echo ======================================
)

pause

