@echo off
rem Doar citeste: cine asculta pe porturile jocului, retelele, regulile de firewall. Nu schimba nimic.
rem Se ruleaza cu jocul pornit, in ecranul de asteptare dupa HOST.
setlocal
title Hard Truck 2 MP - verificare retea
set "G="
for /f "tokens=2,*" %%a in ('reg query "HKLM\SOFTWARE\WOW6432Node\GOG.com\Games\1731168163" /v path 2^>nul ^| find "REG_SZ"') do set "G=%%b"
set "O=%USERPROFILE%\Desktop\retea.log"
if defined G (copy nul "%G%\retea.log" >nul 2>&1) && set "O=%G%\retea.log"
set "IP="
set /p "IP=IP-ul celuilalt din Radmin (Enter daca nu il stii): "
echo Verific, dureaza cam 30 de secunde...
set "PS=powershell -NoProfile -Command"
echo verificare %DATE% %TIME% celalalt=%IP% > "%O%"
echo == dplay >> "%O%"
if exist "%WINDIR%\SysWOW64\dplaysvr.exe" (echo dplaysvr exista >> "%O%") else echo dplaysvr LIPSESTE >> "%O%"
echo == procese >> "%O%"
%PS% "Get-Process king*,dplaysvr -ErrorAction SilentlyContinue | ForEach-Object { $_.Name + ' ' + $_.Id }" >> "%O%" 2>&1
echo == porturi >> "%O%"
%PS% "Get-NetTCPConnection -ErrorAction SilentlyContinue | Where-Object { $_.LocalPort -eq 47624 -or ($_.LocalPort -ge 2300 -and $_.LocalPort -le 2400) -or $_.RemotePort -eq 47624 } | ForEach-Object { 'TCP ' + $_.LocalAddress + ':' + $_.LocalPort + ' ' + $_.RemoteAddress + ':' + $_.RemotePort + ' ' + $_.State + ' pid ' + $_.OwningProcess }; Get-NetUDPEndpoint | Where-Object { $_.LocalPort -eq 47624 -or ($_.LocalPort -ge 2300 -and $_.LocalPort -le 2400) } | ForEach-Object { 'UDP ' + $_.LocalAddress + ':' + $_.LocalPort + ' pid ' + $_.OwningProcess }" >> "%O%" 2>&1
echo == retele >> "%O%"
%PS% "Get-NetIPAddress -AddressFamily IPv4 | ForEach-Object { $_.InterfaceAlias + ' ' + $_.IPAddress + '/' + $_.PrefixLength + ' ' + $_.AddressState }; Get-NetConnectionProfile | ForEach-Object { $_.InterfaceAlias + ' ' + $_.NetworkCategory }; Get-NetIPInterface -AddressFamily IPv4 | ForEach-Object { $_.InterfaceAlias + ' metric ' + $_.InterfaceMetric }" >> "%O%" 2>&1
echo == firewall >> "%O%"
%PS% "Get-NetFirewallProfile | ForEach-Object { $_.Name + ' pornit ' + $_.Enabled + ' intrare ' + $_.DefaultInboundAction }; Get-CimInstance -Namespace root/SecurityCenter2 -ClassName FirewallProduct -ErrorAction SilentlyContinue | ForEach-Object { 'firewall ' + $_.displayName + ' ' + $_.productState }; Get-CimInstance -Namespace root/SecurityCenter2 -ClassName AntiVirusProduct -ErrorAction SilentlyContinue | ForEach-Object { 'antivirus ' + $_.displayName + ' ' + $_.productState }" >> "%O%" 2>&1
%PS% "Get-NetFirewallApplicationFilter | Where-Object { $_.Program -match 'king|dplaysvr' } | ForEach-Object { $p=$_.Program; $_ | Get-NetFirewallRule | ForEach-Object { 'regula ' + $_.Direction + ' ' + $_.Action + ' ' + $_.Enabled + ' ' + $_.Profile + ' ' + $p } }; Get-NetFirewallRule -DisplayName 'Hard Truck 2 MP porturi' -ErrorAction SilentlyContinue | ForEach-Object { 'regula porturi ' + $_.Action + ' ' + $_.Enabled + ' ' + $_.Profile }" >> "%O%" 2>&1
if not defined IP goto gata
echo == legatura >> "%O%"
ping -n 3 %IP% >> "%O%" 2>&1
%PS% "$r=Test-NetConnection '%IP%' -Port 47624 -WarningAction SilentlyContinue; 'port 47624 la celalalt: ' + $r.TcpTestSucceeded + ' prin ' + $r.InterfaceAlias" >> "%O%" 2>&1
:gata
echo.
type "%O%"
echo.
echo GATA. Rezultatul e in: %O%
pause
