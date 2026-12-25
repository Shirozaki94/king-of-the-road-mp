# Pornit de joaca.ps1: cat ruleaza jocul, arata in fereastra ce scrie jocul in net.log despre conexiune. Doar citeste.
param([Parameter(Mandatory)]$Game, [Parameter(Mandatory)][string]$Out, [string]$Net = (Join-Path (Split-Path -Parent $Out) 'net.log'))
$ErrorActionPreference = 'SilentlyContinue'
function Log([string]$Text) { Add-Content -LiteralPath $Out -Value ((Get-Date -Format 'HH:mm:ss') + ' ' + $Text) -Encoding UTF8 }
function Say([string]$Text, [string]$Color = 'Gray') { Write-Host ((Get-Date -Format 'HH:mm:ss') + '  ' + $Text) -ForegroundColor $Color; Log $Text }

Set-Content -LiteralPath $Out -Value ('retea ' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss')) -Encoding UTF8
Write-Host ''
Write-Host '--- CONEXIUNE (mesajele apar aici cat incercati) ---' -ForegroundColor Cyan
foreach ($a in Get-NetIPAddress -AddressFamily IPv4) {
    Log ('retea ' + $a.InterfaceAlias + ' ' + $a.IPAddress)
    if ($a.IPAddress -like '26.*') { Say ('IP-ul tau din Radmin: ' + $a.IPAddress) 'White' }
}
foreach ($f in Get-NetFirewallProfile) { Log ('firewall Windows ' + $f.Name + ' ' + $f.Enabled) }
foreach ($f in Get-CimInstance -Namespace root/SecurityCenter2 -ClassName FirewallProduct) { Log ('firewall ' + $f.displayName + ' ' + $f.productState) }

$read = 0; $last = ''; $times = 0; $done = $false
function Update-Net {
    $lines = @(Get-Content -LiteralPath $Net)
    while ($script:read -lt $lines.Count) {
        $line = $lines[$script:read]; $script:read++
        if (-not $line) { continue }
        if ($line -like 'JOIN: sun la*' -and $script:times) { continue }
        if ($line -eq $script:last) { $script:times++; continue }
        if ($line -like 'JOIN: sun la*') { $script:times = 1 } else { $script:last = $line }
        $color = if ($line -like 'CONECTAT*') { 'Green' } elseif ($line -match 'niciun raspuns|inchis|gresit|ocupat|VERSIUNE|eroare') { 'Yellow' } else { 'White' }
        Say $line $color
    }
}
do {
    $done = $Game.WaitForExit(1000)
    Update-Net
} until ($done)
Say 'Jocul s-a inchis.'
