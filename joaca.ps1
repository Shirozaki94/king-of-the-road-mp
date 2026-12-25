# Un singur clic: ia ultima versiune, porneste jocul, iar la iesire muta logurile de pe laptop pe PC.
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
if (Get-Process -Name 'king_mp_open', 'king' -ErrorAction SilentlyContinue) { throw 'Jocul e deja pornit.' }
try { & (Join-Path $root 'actualizeaza-mod.ps1') }
catch {
    Write-Host "Update nereusit: $($_.Exception.Message)" -ForegroundColor Yellow
    Write-Host 'Pornesc versiunea instalata. Celalalt calculator trebuie sa aiba aceeasi versiune.' -ForegroundColor Yellow
}
$game = $root
$memo = Join-Path $root 'joc.txt'
if (Test-Path -LiteralPath $memo) { $game = Get-Content -LiteralPath $memo -TotalCount 1 }
$exe = Join-Path $game 'king_mp_open.exe'
if (-not (Test-Path -LiteralPath $exe)) { throw 'Lipseste king_mp_open.exe. Ruleaza actualizeaza-mod.bat.' }
Write-Host 'Pornesc jocul. Lasa fereastra asta deschisa: la iesire se ocupa de loguri.'
Remove-Item -LiteralPath (Join-Path $game 'net.log') -ErrorAction SilentlyContinue
$run = Start-Process -FilePath $exe -WorkingDirectory $game -PassThru
try { & (Join-Path $root 'tools/urmareste-retea.ps1') -Game $run -Out (Join-Path $game 'retea.log') -Net (Join-Path $game 'net.log') }
catch { Write-Host "Urmarirea retelei s-a oprit: $($_.Exception.Message)" }
$run.WaitForExit()
# Ce a notat Windows despre caderile jocului in ultimele 3 zile.
try {
    Get-WinEvent -FilterHashtable @{ LogName = 'Application'; ProviderName = 'Application Error', 'Application Hang'; StartTime = (Get-Date).AddDays(-3) } -ErrorAction Stop |
        Where-Object { $_.Message -like '*king*' } | Select-Object -First 10 |
        ForEach-Object { '== ' + $_.TimeCreated.ToString('yyyy-MM-dd HH:mm:ss'); $_.Message } |
        Set-Content -LiteralPath (Join-Path $game 'evenimente.log') -Encoding UTF8
}
catch { Write-Host 'Windows nu a notat nicio cadere a jocului.' }
if (Test-Path -LiteralPath (Join-Path $root 'prieten.txt')) {
    # Prieten din alta casa: logurile raman intr-o arhiva pe Desktop, o trimite el daca e nevoie.
    $logs = 'aimsg.log', 'warn.log', 'ht2_gog.log', 'retea.log', 'net.log', 'crash.log', 'evenimente.log' | ForEach-Object { Join-Path $game $_ } | Where-Object { Test-Path -LiteralPath $_ }
    $pack = Join-Path ([Environment]::GetFolderPath('Desktop')) 'loguri-hard-truck.zip'
    if ($logs) { Compress-Archive -LiteralPath $logs -DestinationPath $pack -Force; Write-Host "Logurile sunt pe Desktop: $pack" }
}
elseif (Get-Command 'py' -ErrorAction SilentlyContinue) { & py -3 (Join-Path $root 'tools/log_transfer.py') auto }
else { Write-Host 'Lipseste Python: logurile nu se trimit singure.' }
