@echo off
rem Deschide sau inchide porturile jocului (DirectPlay): 47624 si 2300-2400, TCP si UDP.
rem Firewall-ul Windows, plus routerul daca are UPnP. Se ruleaza pe ambele calculatoare.
setlocal
title Hard Truck 2 MP - porturi
net session >nul 2>&1
if not errorlevel 1 goto meniu
echo Cer drepturi de administrator...
powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
exit /b
:meniu
set "N=Hard Truck 2 MP porturi"
set "OP="
echo.
echo   1 = DESCHIDE porturile (inainte de joc)
echo   2 = INCHIDE porturile (dupa joc)
echo.
set /p "OP=Alege 1 sau 2: "
if "%OP%"=="1" goto deschide
if "%OP%"=="2" goto inchide
goto meniu

:deschide
set "IP="
echo.
echo IP-ul extern al prietenului, ca sa intre doar el (il vede pe whatismyip.com).
set /p "IP=IP (gol = oricine de pe internet): "
set "R=any"
if not defined IP goto reguli
set "R=%IP%,LocalSubnet"
:reguli
netsh advfirewall firewall delete rule name="%N%" >nul 2>&1
set "F=OK"
netsh advfirewall firewall add rule name="%N%" dir=in action=allow protocol=TCP localport=47624,2300-2400 remoteip=%R% >nul
if errorlevel 1 set "F=NU A MERS (IP scris gresit?)"
netsh advfirewall firewall add rule name="%N%" dir=in action=allow protocol=UDP localport=47624,2300-2400 remoteip=%R% >nul
if errorlevel 1 set "F=NU A MERS (IP scris gresit?)"
set "B=Get-NetFirewallApplicationFilter | Where-Object { $_.Program -match '\\(king_mp_open|dplaysvr)\.exe$' } | Get-NetFirewallRule | Where-Object { $_.Direction -eq 'Inbound' -and $_.Action -eq 'Block' } | ForEach-Object { $_ | Remove-NetFirewallRule; 'Sters blocaj Windows pentru: ' + $_.DisplayName }"
powershell -NoProfile -Command "%B%"
echo.
echo Firewall Windows: %F%
echo Router: incerc prin UPnP, poate dura un minut...
set "P1=$ErrorActionPreference='Stop'; try { $r=Get-NetRoute -DestinationPrefix '0.0.0.0/0' | Sort-Object { $_.RouteMetric + $_.InterfaceMetric } | Select-Object -First 1; $ip=(Get-NetIPAddress -InterfaceIndex $r.InterfaceIndex -AddressFamily IPv4 | Select-Object -First 1).IPAddress; "
set "P2=$c=(New-Object -ComObject HNetCfg.NATUPnP).StaticPortMappingCollection; if (-not $c) { throw 'routerul nu raspunde la UPnP' }; $ok=0; $e=''; $m=$null; foreach ($p in @(47624)+(2300..2400)) { foreach ($t in 'TCP','UDP') { try { $m=$c.Add($p,$t,$p,$ip,$true,'%N%'); $ok++ } catch { $e=$_.Exception.Message } } }; "
set "P3=Write-Host ('Router: ' + $ok + ' din 204 porturi deschise spre ' + $ip); if ($ok -lt 204) { Write-Host ('Ultima eroare: ' + $e) }; if ($m) { $x=$m.ExternalIPAddress; Write-Host ('IP extern dupa router: ' + $x); "
set "P4=if ($x -match '^(10\.|192\.168\.|172\.(1[6-9]|2[0-9]|3[01])\.|100\.(6[4-9]|[7-9][0-9]|1[01][0-9]|12[0-7])\.)') { Write-Host 'ATENTIE: nu ai IP public (CGNAT sau doua routere). Asa nu merge, folositi Radmin VPN.' } } } catch { Write-Host ('Router: NU A MERS, ' + $_.Exception.Message); Write-Host ('Deschide-le manual in router, spre ' + $ip) }"
powershell -NoProfile -Command "%P1%%P2%%P3%%P4%"
goto gata

:inchide
echo.
netsh advfirewall firewall delete rule name="%N%" >nul 2>&1
echo Firewall Windows: inchis
set "Q=try { $c=(New-Object -ComObject HNetCfg.NATUPnP).StaticPortMappingCollection; $n=0; if ($c) { foreach ($m in @($c)) { if ($m.Description -eq '%N%') { $c.Remove($m.ExternalPort,$m.Protocol); $n++ } } }; Write-Host ('Router: ' + $n + ' porturi inchise') } catch { Write-Host ('Router: NU A MERS, ' + $_.Exception.Message) }"
powershell -NoProfile -Command "%Q%"
:gata
echo.
pause
