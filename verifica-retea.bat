@echo off
rem Doar citeste: cine asculta pe porturile jocului, retelele, regulile de firewall. Nu schimba nimic.
rem Se porneste INAINTE de joc, pe ambele calculatoare, si urmareste 5 minute conexiunile jocului.
setlocal
title Hard Truck 2 MP - verificare retea
set "G="
for /f "tokens=2,*" %%a in ('reg query "HKLM\SOFTWARE\WOW6432Node\GOG.com\Games\1731168163" /v path 2^>nul ^| find "REG_SZ"') do set "G=%%b"
set "O=%USERPROFILE%\Desktop\retea.log"
if defined G (copy nul "%G%\retea.log" >nul 2>&1) && set "O=%G%\retea.log"
echo Pregatesc, cam 20 de secunde...
set "PS=powershell -NoProfile -Command"
echo verificare %DATE% %TIME% > "%O%"
echo == dplay >> "%O%"
if exist "%WINDIR%\SysWOW64\dplaysvr.exe" (echo dplaysvr exista >> "%O%") else echo dplaysvr LIPSESTE >> "%O%"
echo == retele >> "%O%"
%PS% "Get-NetIPAddress -AddressFamily IPv4 | ForEach-Object { $_.InterfaceAlias + ' ' + $_.IPAddress + '/' + $_.PrefixLength + ' ' + $_.AddressState }; Get-NetConnectionProfile | ForEach-Object { $_.InterfaceAlias + ' ' + $_.NetworkCategory }; Get-NetIPInterface -AddressFamily IPv4 | ForEach-Object { $_.InterfaceAlias + ' metric ' + $_.InterfaceMetric }" >> "%O%" 2>&1
echo == firewall >> "%O%"
%PS% "Get-NetFirewallProfile | ForEach-Object { $_.Name + ' pornit ' + $_.Enabled + ' intrare ' + $_.DefaultInboundAction }; Get-CimInstance -Namespace root/SecurityCenter2 -ClassName FirewallProduct -ErrorAction SilentlyContinue | ForEach-Object { 'firewall ' + $_.displayName + ' ' + $_.productState }; Get-CimInstance -Namespace root/SecurityCenter2 -ClassName AntiVirusProduct -ErrorAction SilentlyContinue | ForEach-Object { 'antivirus ' + $_.displayName + ' ' + $_.productState }" >> "%O%" 2>&1
%PS% "Get-NetFirewallApplicationFilter | Where-Object { $_.Program -match 'king|dplaysvr' } | ForEach-Object { $p=$_.Program; $_ | Get-NetFirewallRule | ForEach-Object { 'regula ' + $_.Direction + ' ' + $_.Action + ' ' + $_.Enabled + ' ' + $_.Profile + ' ' + $p } }; Get-NetFirewallRule -DisplayName 'Hard Truck 2 MP porturi' -ErrorAction SilentlyContinue | ForEach-Object { 'regula porturi ' + $_.Action + ' ' + $_.Enabled + ' ' + $_.Profile }" >> "%O%" 2>&1
echo == urmarire >> "%O%"
echo.
echo ACUM porniti jocul: unul HOST, celalalt JOIN de cateva ori. Lasa fereastra asta deschisa.
echo Urmaresc 5 minute...
set "W=$end=(Get-Date).AddMinutes(5); $old=@{}; while ((Get-Date) -lt $end) { $now=@{}; Get-Process king_mp_open,king,dplaysvr -ErrorAction SilentlyContinue | ForEach-Object { $now['PROCES ' + $_.Name]=1 }; "
set "W=%W%Get-NetTCPConnection -ErrorAction SilentlyContinue | Where-Object { $_.LocalPort -eq 47624 -or $_.RemotePort -eq 47624 -or ($_.LocalPort -ge 2300 -and $_.LocalPort -le 2400) -or ($_.RemotePort -ge 2300 -and $_.RemotePort -le 2400) } | ForEach-Object { $now['TCP ' + $_.LocalAddress + ':' + $_.LocalPort + ' cu ' + $_.RemoteAddress + ':' + $_.RemotePort + ' ' + $_.State]=1 }; "
set "W=%W%Get-NetUDPEndpoint -ErrorAction SilentlyContinue | Where-Object { $_.LocalPort -eq 47624 -or ($_.LocalPort -ge 2300 -and $_.LocalPort -le 2400) } | ForEach-Object { $now['UDP ' + $_.LocalAddress + ':' + $_.LocalPort]=1 }; "
set "W=%W%$t=Get-Date -Format HH:mm:ss; foreach ($k in $now.Keys) { if (-not $old[$k]) { $t + ' + ' + $k } }; foreach ($k in $old.Keys) { if (-not $now[$k]) { $t + ' - ' + $k } }; $old=$now; Start-Sleep -Milliseconds 700 }"
%PS% "%W%" >> "%O%" 2>&1
echo.
type "%O%"
echo.
echo GATA. Rezultatul e in: %O%
pause
