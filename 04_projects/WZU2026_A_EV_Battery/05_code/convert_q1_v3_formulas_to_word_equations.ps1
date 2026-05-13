param(
    [string]$InputDocx = "D:\MathModelingWorkflow\04_projects\WZU2026_A_EV_Battery\08_paper\q1_v3_problem1_paper_level_equation_polished.docx",
    [string]$OutputDocx = "D:\MathModelingWorkflow\04_projects\WZU2026_A_EV_Battery\08_paper\q1_v3_problem1_paper_level_native_equations.docx"
)

$ErrorActionPreference = "Stop"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $doc = $word.Documents.Open($InputDocx)
    $converted = 0
    $skipped = 0

    foreach ($table in @($doc.Tables)) {
        if ($table.Columns.Count -eq 2) {
            for ($rowIndex = 1; $rowIndex -le $table.Rows.Count; $rowIndex++) {
                $numberText = $table.Cell($rowIndex, 2).Range.Text.Trim()
                if ($numberText -match "^\(\d+\)") {
                    $formulaRange = $table.Cell($rowIndex, 1).Range
                    # Exclude the end-of-cell marker; Word cannot convert it to OMath.
                    $formulaRange.End = $formulaRange.End - 1
                    $formulaText = $formulaRange.Text.Trim()
                    if ($formulaText.Length -gt 0) {
                        try {
                            $mathObj = $doc.OMaths.Add($formulaRange)
                            $mathObj.BuildUp()
                            $converted += 1
                        }
                        catch {
                            $skipped += 1
                        }
                    }
                }
            }
        }
    }

    $doc.SaveAs([ref]$OutputDocx)
    $doc.Close()
    Write-Output "Converted formula blocks: $converted"
    Write-Output "Skipped formula blocks: $skipped"
    Write-Output "Saved $OutputDocx"
}
finally {
    $word.Quit()
}
