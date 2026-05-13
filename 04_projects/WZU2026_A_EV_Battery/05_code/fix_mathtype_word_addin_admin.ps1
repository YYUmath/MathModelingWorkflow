$ErrorActionPreference = 'Stop'
$srcWll = 'C:\Program Files (x86)\MathType\MathPage\64\MathPage.wll'
$systemStartup = 'C:\Program Files\Microsoft Office\Root\Office16\STARTUP'
$systemWll = Join-Path $systemStartup 'MathPage.wll'
$systemDotm = Join-Path $systemStartup 'MathType Commands 2016.dotm'
$userStartup = Join-Path $env:APPDATA 'Microsoft\Word\STARTUP'
$userBackup = Join-Path $userStartup 'MathType_backup_by_codex'

if (-not (Test-Path -LiteralPath $srcWll)) { throw "Source WLL not found: $srcWll" }
if (-not (Test-Path -LiteralPath $systemStartup)) { throw "Office STARTUP not found: $systemStartup" }
if (-not (Test-Path -LiteralPath $systemDotm)) { throw "MathType Word template not found: $systemDotm" }

Copy-Item -LiteralPath $srcWll -Destination $systemWll -Force

New-Item -ItemType Directory -Path $userBackup -Force | Out-Null
foreach ($name in @('MathType Commands 2016.dotm','MathPage.wll')) {
    $p = Join-Path $userStartup $name
    if (Test-Path -LiteralPath $p) {
        Move-Item -LiteralPath $p -Destination (Join-Path $userBackup $name) -Force
    }
}

$report = @()
$report += 'MathType Word add-in repair completed.'
$report += 'System DOTM: ' + (Get-Item -LiteralPath $systemDotm).FullName
$report += 'System WLL: ' + (Get-Item -LiteralPath $systemWll).FullName + ' Length=' + (Get-Item -LiteralPath $systemWll).Length
if (Test-Path -LiteralPath $userBackup) {
    $items = Get-ChildItem -LiteralPath $userBackup -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Name
    $report += 'User-level backup: ' + $userBackup + ' [' + ($items -join ', ') + ']'
}
$reportPath = Join-Path $env:TEMP 'mathtype_word_addin_repair_report.txt'
$report | Set-Content -LiteralPath $reportPath -Encoding UTF8
