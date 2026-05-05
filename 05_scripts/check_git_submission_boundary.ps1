param(
    [switch]$ShowDiffStat
)

Write-Host "Checking Git submission boundary..." -ForegroundColor Cyan

$status = git status --short

if (-not $status) {
    Write-Host "Working tree is clean." -ForegroundColor Green
    exit 0
}

Write-Host ""
Write-Host "Current uncommitted changes:" -ForegroundColor Yellow
$status | ForEach-Object { Write-Host $_ }

Write-Host ""
Write-Host "Warning:" -ForegroundColor Red
Write-Host "If you run git add ., all files listed above will be included." -ForegroundColor Red
Write-Host "If some files are unrelated to the current task, add explicit paths instead of git add ." -ForegroundColor Red

if ($ShowDiffStat) {
    Write-Host ""
    Write-Host "Diff stat:" -ForegroundColor Cyan
    git diff --stat
}

Write-Host ""
Write-Host "Recommended next steps:" -ForegroundColor Cyan
Write-Host "1. Review the list above."
Write-Host "2. If all changes belong to the current task, then git add . is acceptable."
Write-Host "3. If unrelated changes exist, use git add with explicit file paths."
