# Pornit de joaca.ps1: cat ruleaza jocul, arata in fereastra ce face conexiunea si scrie retea.log. Doar citeste.
param([Parameter(Mandatory)]$Game, [Parameter(Mandatory)][string]$Out)
$ErrorActionPreference = 'SilentlyContinue'
function Log([string]$Text) { Add-Content -LiteralPath $Out -Value ((Get-Date -Format 'HH:mm:ss') + ' ' + $Text) -Encoding UTF8 }
function Say([string]$Text, [string]$Color = 'Gray') { Write-Host ((Get-Date -Format 'HH:mm:ss') + '  ' + $Text) -ForegroundColor $Color; Log $Text }

Set-Content -LiteralPath $Out -Value ('retea ' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss')) -Encoding UTF8
Write-Host ''
Write-Host '--- CONEXIUNE (mesajele apar aici cat incercati) ---' -ForegroundColor Cyan
if (-not (Test-Path (Join-Path $env:WINDIR 'SysWOW64\dplaysvr.exe'))) { Say 'Lipseste DirectPlay din Windows: Windows Features > Legacy Components > DirectPlay' 'Red' }
foreach ($a in Get-NetIPAddress -AddressFamily IPv4) {
    Log ('retea ' + $a.InterfaceAlias + ' ' + $a.IPAddress)
    if ($a.IPAddress -like '26.*') { Say ('IP-ul tau din Radmin: ' + $a.IPAddress) 'White' }
}
foreach ($p in Get-NetConnectionProfile) { Log ('profil ' + $p.InterfaceAlias + ' ' + $p.NetworkCategory) }
foreach ($f in Get-NetFirewallProfile) { Log ('firewall Windows ' + $f.Name + ' ' + $f.Enabled) }
foreach ($f in Get-CimInstance -Namespace root/SecurityCenter2 -ClassName FirewallProduct) { Log ('firewall ' + $f.displayName + ' ' + $f.productState) }

$old = @{}; $peers = @{}; $silent = @{}; $wait = $false; $begin = Get-Date; $rules = $false
while (-not $Game.HasExited) {
    $ids = @($Game.Id) + @(Get-Process -Name dplaysvr | ForEach-Object { $_.Id })
    $now = @{}
    foreach ($c in Get-NetTCPConnection) {
        if ($ids -notcontains $c.OwningProcess -or $c.RemotePort -in 80, 443 -or $c.RemoteAddress -in '127.0.0.1', '::1') { continue }
        $now["TCP $($c.LocalAddress):$($c.LocalPort) cu $($c.RemoteAddress):$($c.RemotePort) $($c.State)"] = $c
    }
    foreach ($u in Get-NetUDPEndpoint) { if ($ids -contains $u.OwningProcess) { $now["UDP $($u.LocalAddress):$($u.LocalPort)"] = $u } }
    foreach ($n in Get-NetNeighbor -AddressFamily IPv4) { if ($n.IPAddress -like '26.*' -and $n.IPAddress -notlike '*.255' -and "$($n.State)" -in 'Reachable', 'Stale', 'Delay', 'Probe', 'Unreachable', 'Incomplete') { $now["VECIN Radmin $($n.IPAddress) $($n.State)"] = $null } }
    foreach ($k in $now.Keys) {
        if ($old.ContainsKey($k)) { continue }
        Log "+ $k"
        $c = $now[$k]
        if ($k -notlike 'TCP *') { continue }
        $who = "$($c.RemoteAddress)"
        switch ("$($c.State)") {
            'Listen' { if (-not $wait) { $wait = $true; Say 'Jocul tau asculta in retea. Astept sa ajunga celalalt.' 'White' } }
            'Established' { if (-not $peers[$who]) { $peers[$who] = 1; Say "LEGATURA MERGE cu $who" 'Green' } }
            'SynSent' { if (-not $silent[$who]) { $silent[$who] = Get-Date } }
        }
    }
    foreach ($k in $old.Keys) { if (-not $now.ContainsKey($k)) { Log "- $k" } }
    foreach ($who in @($silent.Keys)) {
        if ($silent[$who] -is [datetime] -and -not $peers[$who] -and ((Get-Date) - $silent[$who]).TotalSeconds -ge 3) {
            $silent[$who] = 'spus'; Say "Sun la $who si NU RASPUNDE: cel mai probabil il opreste firewall-ul de la EL." 'Yellow'
        }
    }
    $old = $now
    if (-not $rules) {
        $rules = $true
        foreach ($f in Get-NetFirewallApplicationFilter | Where-Object { $_.Program -match '\\(king_mp_open|dplaysvr)\.exe$' }) {
            foreach ($r in $f | Get-NetFirewallRule) { Log ("regula $($r.Direction) $($r.Action) $($r.Enabled) $($r.Profile) $($f.Program)"); if ("$($r.Action)" -eq 'Block' -and "$($r.Enabled)" -eq 'True') { $blocked = $true } }
        }
        if ($blocked) { Say 'Windows are reguli care BLOCHEAZA jocul. Ruleaza porturi.bat si alege 1.' 'Yellow' }
    }
    $pause = if ($peers.Count -or ((Get-Date) - $begin).TotalMinutes -gt 15) { 20 } else { 1 }
    [void]$Game.WaitForExit($pause * 1000)
}
Write-Host ''
if ($peers.Count) { Say 'Rezumat: v-ati legat in retea.' 'Green' }
elseif ($silent.Count) { Say 'Rezumat: am sunat la celalalt si nu a raspuns (cel mai probabil firewall la EL).' 'Yellow' }
elseif ($wait) { Say 'Rezumat: jocul tau a ascultat, dar nu s-a facut nicio legatura.' 'Yellow' }
else { Say 'Rezumat: jocul nu a deschis nicio conexiune (nu s-a ajuns la HOST sau JOIN).' }
Write-Host "Scris in: $Out"
