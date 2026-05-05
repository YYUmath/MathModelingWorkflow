$conflictPaths = @(
"01_paper_notes",
"99_legacy_archive",
"02_knowledge_base\by_problem_type",
"02_knowledge_base\general",
"03_templates\paper_analysis"
)

$conflictFiles = @(
"modeling_patterns.md",
"visualization_patterns.md",
"writing_patterns.md",
"code_patterns.md",
"evaluation_metrics.md",
"assumptions_library.md",
"paper_structure_library.md",
"paper_note_template.md",
"problem_analysis_template.md"
)

Write-Host "Checking old directory conflicts..." -ForegroundColor Cyan

$hasConflict = $false

foreach ($p in $conflictPaths) {
    if (Test-Path $p) {
        Write-Host "CONFLICT PATH FOUND: $p" -ForegroundColor Red
        $hasConflict = $true
    }
}

Write-Host "Checking old file conflicts recursively..." -ForegroundColor Cyan

foreach ($f in $conflictFiles) {
    $found = Get-ChildItem -Path "." -Recurse -Force -File -Filter $f -ErrorAction SilentlyContinue |
        Where-Object { $_.FullName -notmatch "\\.git\\" }

    foreach ($item in $found) {
        Write-Host "CONFLICT FILE FOUND: $($item.FullName)" -ForegroundColor Red
        $hasConflict = $true
    }
}

if (-not $hasConflict) {
    Write-Host "No old directory or file conflicts found." -ForegroundColor Green
} else {
    Write-Host "Old conflicts still exist. Delete the listed paths." -ForegroundColor Yellow
}
