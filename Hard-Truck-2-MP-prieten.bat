@echo off
rem Pentru prieten: un singur fisier. Prima data instaleaza modul, apoi ia ultima versiune si porneste jocul.
setlocal
title Hard Truck 2 MP
set "D=%LOCALAPPDATA%\HardTruck2MP"
set "Z=%TEMP%\hard-truck-2-mp.zip"
if exist "%D%\joaca.bat" goto joc
echo Prima instalare. Iti trebuie jocul de pe GOG deja instalat.
if not exist "%D%" mkdir "%D%"
curl.exe -fL -o "%Z%" https://github.com/Shirozaki94/king-of-the-road-mp/archive/refs/heads/main.zip
if errorlevel 1 goto eroare
tar.exe -xf "%Z%" -C "%D%" --strip-components=1
if errorlevel 1 goto eroare
del "%Z%"
if not exist "%D%\joaca.bat" goto eroare
echo prieten> "%D%\prieten.txt"
:joc
call "%D%\joaca.bat"
exit /b
:eroare
echo.
echo NU A MERS descarcarea. Verifica internetul si ruleaza din nou. Trimite o poza cu fereastra asta.
pause
exit /b 1
