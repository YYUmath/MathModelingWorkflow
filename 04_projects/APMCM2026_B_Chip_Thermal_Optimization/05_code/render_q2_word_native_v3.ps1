$ErrorActionPreference = 'Stop'

$docxPath = Resolve-Path -LiteralPath 'D:\MathModelingWorkflow\04_projects\APMCM2026_B_Chip_Thermal_Optimization\11_question_deliverables\Q2\v3\问题二_论文正文与建模算法补充说明_v3.docx'
$outputDir = 'D:\MathModelingWorkflow\04_projects\APMCM2026_B_Chip_Thermal_Optimization\11_question_deliverables\Q2\v3\qa\word_native_render'
New-Item -ItemType Directory -Force -Path $outputDir | Out-Null
$pdfPath = Join-Path $outputDir '问题二_论文正文与建模算法补充说明_v3_Word原生渲染.pdf'

$word = $null
$doc = $null
try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $word.AutomationSecurity = 3
    $doc = $word.Documents.Open($docxPath.Path, $false, $true)
    $doc.Repaginate()
    $doc.ExportAsFixedFormat($pdfPath, 17)
    [pscustomobject]@{
        pdf = $pdfPath
        pages = $doc.ComputeStatistics(2)
        paragraphs = $doc.Paragraphs.Count
        tables = $doc.Tables.Count
        inline_shapes = $doc.InlineShapes.Count
        equations = $doc.OMaths.Count
        bytes = (Get-Item -LiteralPath $pdfPath).Length
    } | ConvertTo-Json -Compress
}
finally {
    if ($doc -ne $null) {
        $doc.Close($false)
    }
    if ($word -ne $null) {
        $word.Quit()
    }
    if ($doc -ne $null) {
        [System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($doc) | Out-Null
    }
    if ($word -ne $null) {
        [System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($word) | Out-Null
    }
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
}
