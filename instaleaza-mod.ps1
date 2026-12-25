# Creeaza king_mp_open.exe langa king.exe, din mod\patch.json. king.exe este doar citit.
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$patch = Get-Content -LiteralPath (Join-Path $root 'mod/patch.json') -Raw | ConvertFrom-Json
$memo = Join-Path $root 'joc.txt'

function Get-Sha([byte[]]$Bytes) { [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($Bytes)).Replace('-', '') }
function Test-Game([string]$Dir) {
    if (-not $Dir) { return $false }
    $exe = Join-Path $Dir 'king.exe'
    (Test-Path -LiteralPath $exe) -and (Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash -eq $patch.original_sha256
}

# 1. Folderul jocului: retinut, langa mod, registrul GOG, apoi cautare pe disc.
$places = @()
if (Test-Path -LiteralPath $memo) { $places += (Get-Content -LiteralPath $memo -TotalCount 1) }
$places += $root, (Split-Path -Parent $root)
foreach ($key in 'HKLM:\SOFTWARE\WOW6432Node\GOG.com\Games\1731168163', 'HKLM:\SOFTWARE\GOG.com\Games\1731168163') {
    try { $places += (Get-ItemProperty -Path $key -ErrorAction Stop).path } catch { }
}
$game = $places | Where-Object { Test-Game $_ } | Select-Object -First 1
if (-not $game) {
    Write-Host 'Caut jocul pe disc. Poate dura un minut...'
    $drives = if ($env:KOTR_SEARCH) { $env:KOTR_SEARCH } else { [IO.DriveInfo]::GetDrives() | Where-Object { $_.DriveType -eq 'Fixed' -and $_.IsReady } | ForEach-Object { $_.RootDirectory.FullName } }
    $found = @(Get-ChildItem -Path $drives -Filter 'king.exe' -Recurse -Depth 7 -File -ErrorAction SilentlyContinue |
        ForEach-Object { $_.DirectoryName } | Sort-Object -Unique | Where-Object { Test-Game $_ })
    if ($found.Count -eq 0) { throw 'Nu am gasit versiunea GOG potrivita a jocului (king.exe).' }
    if ($found.Count -eq 1) { $game = $found[0] }
    else {
        Write-Host 'Am gasit mai multe copii ale jocului:'
        for ($i = 0; $i -lt $found.Count; $i++) { Write-Host "  $($i + 1). $($found[$i])" }
        $n = 0
        if (-not [int]::TryParse((Read-Host 'Scrie numarul copiei care merge'), [ref]$n) -or $n -lt 1 -or $n -gt $found.Count) { throw 'Numar gresit. Ruleaza din nou.' }
        $game = $found[$n - 1]
    }
}
Write-Host "Joc: $game"
try { Set-Content -LiteralPath $memo -Value $game -Encoding UTF8 } catch { }

# 2. Aplica modificarile pe o copie, verifica octetii vechi si rezultatul final.
$out = Join-Path $game 'king_mp_open.exe'
$bytes = [IO.File]::ReadAllBytes((Join-Path $game 'king.exe'))
if ($patch.patched_size -gt $bytes.Length) { $big = New-Object 'byte[]' ([int]$patch.patched_size); [Array]::Copy($bytes, $big, $bytes.Length); $bytes = $big }
foreach ($p in $patch.patches) {
    $at = [Convert]::ToInt32($p.offset, 16)
    for ($i = 0; $i -lt $p.new.Length; $i += 2) {
        if ($bytes[$at + $i / 2] -ne [Convert]::ToByte($p.old.Substring($i, 2), 16)) { throw "Octeti neasteptati la $($p.offset). Nu am scris nimic." }
        $bytes[$at + $i / 2] = [Convert]::ToByte($p.new.Substring($i, 2), 16)
    }
}
if ((Get-Sha $bytes) -ne $patch.patched_sha256) { throw 'Verificarea finala a esuat. Nu am scris nimic.' }
try { [IO.File]::WriteAllBytes($out, $bytes) }
catch { throw 'Nu pot scrie in folderul jocului. Inchide jocul; daca tot nu merge, click dreapta pe .bat si Run as administrator.' }

# 3. Scurtatura pe Desktop.
try {
    $link = (New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path ([Environment]::GetFolderPath('Desktop')) 'Hard Truck 2 MP.lnk'))
    $play = Join-Path $root 'joaca.bat'
    if (Test-Path -LiteralPath $play) { $link.TargetPath = $play; $link.WorkingDirectory = $root }
    else { $link.TargetPath = $out; $link.WorkingDirectory = $game }
    $link.IconLocation = "$out,0"
    $link.Save()
    $ports = Join-Path $root 'porturi.bat'
    if (Test-Path -LiteralPath $ports) {
        $link = (New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path ([Environment]::GetFolderPath('Desktop')) 'Hard Truck 2 MP - porturi.lnk'))
        $link.TargetPath = $ports; $link.WorkingDirectory = $root
        $link.Save()
    }
} catch { Write-Host "Fara scurtatura. Porneste direct: $out" }
Write-Host "GATA. Versiunea modului: $($patch.version)" -ForegroundColor Green
Write-Host 'Pe PC si pe laptop trebuie sa apara aceeasi versiune.'
