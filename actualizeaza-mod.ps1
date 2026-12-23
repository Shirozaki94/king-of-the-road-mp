# Ia ultima versiune a modului de pe GitHub si o instaleaza in joc. Nu atinge king.exe.
param([string]$Zip)
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
if (Get-Process -Name 'king_mp_open', 'king' -ErrorAction SilentlyContinue) { throw 'Jocul e pornit. Inchide-l si ruleaza din nou.' }
$work = Join-Path ([IO.Path]::GetTempPath()) ('kotr-mod-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $work | Out-Null
try {
    if (-not $Zip) {
        $Zip = Join-Path $work 'main.zip'
        [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
        $ProgressPreference = 'SilentlyContinue'
        Write-Host 'Descarc ultima versiune...'
        Invoke-WebRequest -Uri 'https://github.com/Shirozaki94/king-of-the-road-mp/archive/refs/heads/main.zip' -OutFile $Zip -UseBasicParsing
    }
    Expand-Archive -LiteralPath $Zip -DestinationPath $work
    $new = Join-Path $work 'king-of-the-road-mp-main'
    if (-not (Test-Path -LiteralPath (Join-Path $new 'mod/patch.json'))) { throw 'Descarcarea nu e completa. Incearca din nou.' }
    $changed = 0
    foreach ($file in Get-ChildItem -LiteralPath $new -Recurse -File) {
        $relative = $file.FullName.Substring($new.Length).TrimStart('\', '/')
        $target = Join-Path $root $relative
        if ((Test-Path -LiteralPath $target) -and
            (Get-FileHash -LiteralPath $target).Hash -eq (Get-FileHash -LiteralPath $file.FullName).Hash) { continue }
        New-Item -ItemType Directory -Force -Path (Split-Path -Parent $target) | Out-Null
        Copy-Item -LiteralPath $file.FullName -Destination $target -Force
        $changed++
    }
    Write-Host "Fisiere noi: $changed"
} finally { Remove-Item -LiteralPath $work -Recurse -Force -ErrorAction SilentlyContinue }
& (Join-Path $root 'instaleaza-mod.ps1')
