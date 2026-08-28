param(
    [ValidateRange(1, 168)]
    [int]$DurationHours = 24,
    [ValidateRange(10, 3600)]
    [int]$IntervalSeconds = 60,
    [string]$OutputPath = (Join-Path $PSScriptRoot '..\06_outputs\tables\codex_disk_io_monitor.csv')
)

$ErrorActionPreference = 'Stop'
$OutputPath = [System.IO.Path]::GetFullPath($OutputPath)
$outputDirectory = Split-Path -Parent $OutputPath
New-Item -ItemType Directory -Path $outputDirectory -Force | Out-Null

# Only aggregate I/O counters and file metadata; do not inspect conversation content.
$codexRoot = Join-Path $env:USERPROFILE '.codex'
$trackedFiles = @(
    'logs_2.sqlite', 'logs_2.sqlite-wal', 'state_5.sqlite-wal',
    'session_index.jsonl', 'log\codex-tui.log'
)
$deadline = (Get-Date).AddHours($DurationHours)
$previousWriteBytes = $null

while ((Get-Date) -lt $deadline) {
    $processes = @(Get-Process -ErrorAction SilentlyContinue | Where-Object {
        $_.ProcessName -match '^(ChatGPT|Codex|app-server)(-|$)'
    })
    $writeBytes = [int64](($processes | Measure-Object -Property IOWriteBytes -Sum).Sum)
    $deltaBytes = if ($null -eq $previousWriteBytes) { 0 } else { [Math]::Max(0, $writeBytes - $previousWriteBytes) }
    $previousWriteBytes = $writeBytes

    $sizes = @{}
    $modified = @{}
    foreach ($relativePath in $trackedFiles) {
        $item = Get-Item -LiteralPath (Join-Path $codexRoot $relativePath) -ErrorAction SilentlyContinue
        $key = ($relativePath -replace '[^A-Za-z0-9]', '_').Trim('_')
        $sizes[$key] = if ($item) { $item.Length } else { $null }
        $modified[$key] = if ($item) { $item.LastWriteTimeUtc.ToString('o') } else { $null }
    }

    [pscustomobject]@{
        timestamp_utc = (Get-Date).ToUniversalTime().ToString('o')
        matching_process_count = $processes.Count
        matching_process_names = (($processes.ProcessName | Sort-Object -Unique) -join ';')
        process_write_bytes_total = $writeBytes
        process_write_bytes_delta = $deltaBytes
        logs_db_bytes = $sizes['logs_2_sqlite']
        logs_wal_bytes = $sizes['logs_2_sqlite_wal']
        state_wal_bytes = $sizes['state_5_sqlite_wal']
        session_index_bytes = $sizes['session_index_jsonl']
        tui_log_bytes = $sizes['log_codex_tui_log']
        logs_db_modified_utc = $modified['logs_2_sqlite']
        logs_wal_modified_utc = $modified['logs_2_sqlite_wal']
        state_wal_modified_utc = $modified['state_5_sqlite_wal']
        session_index_modified_utc = $modified['session_index_jsonl']
        tui_log_modified_utc = $modified['log_codex_tui_log']
    } | Export-Csv -LiteralPath $OutputPath -Append -NoTypeInformation -Encoding utf8

    Start-Sleep -Seconds $IntervalSeconds
}
