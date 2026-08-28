$ErrorActionPreference = 'Stop'

$projectDir = Resolve-Path -LiteralPath 'D:\MathModelingWorkflow\04_projects\APMCM2026_B_Chip_Thermal_Optimization'
$qaDir = Join-Path $projectDir '09_audit\mathtype_backend_trial'
New-Item -ItemType Directory -Force -Path $qaDir | Out-Null
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$docxPath = Join-Path $qaDir ("mathtype_backend_trial_$stamp.docx")
$pdfPath = Join-Path $qaDir ("mathtype_backend_trial_$stamp.pdf")
$templatePath = 'C:\Program Files\Microsoft Office\root\Office16\STARTUP\MathType Commands 2016.dotm'

$equations = @(
    '\frac{R-R_{\min}}{R_{\max}-R_{\min}}',
    '\widehat{\mathbf y}(a,b,n)=\mathbf B^{\mathsf T}\boldsymbol\phi_3(\mathbf z)',
    '\widehat{\boldsymbol\beta}=\arg\min_{\boldsymbol\beta}\left\|\mathbf y-\mathbf\Phi\boldsymbol\beta\right\|_2^2+\lambda\left\|\boldsymbol\beta\right\|_2^2',
    '\mathrm{NRMSE}=\frac{\sqrt{N^{-1}\sum_{i=1}^{N}(y_i-\widehat y_i)^2}}{y_{\max}-y_{\min}}'
)

$word = $null
$doc = $null
try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $word.AutomationSecurity = 1

    $loaded = $false
    foreach ($addin in $word.AddIns) {
        if ($addin.FullName -eq $templatePath) {
            $addin.Installed = $true
            $loaded = $true
            break
        }
    }
    if (-not $loaded) {
        $null = $word.AddIns.Add($templatePath, $true)
    }

    $doc = $word.Documents.Add()
    $title = $doc.Paragraphs.Add()
    $title.Range.Text = 'MathType 公式后端试验'
    $title.Range.Font.NameFarEast = '宋体'
    $title.Range.Font.Name = 'Times New Roman'
    $title.Range.Font.Size = 16
    $title.Range.Font.Bold = 1
    $title.Alignment = 1
    $title.Range.InsertParagraphAfter()

    foreach ($latex in $equations) {
        $paragraph = $doc.Paragraphs.Add()
        $paragraph.Range.Text = $latex
        $paragraph.Alignment = 1
        $range = $paragraph.Range.Duplicate
        $range.End = $range.End - 1
        $range.Select()
        $word.Run('MTCommand_TeXToggle')
        $paragraph.Range.InsertParagraphAfter()
    }

    $doc.SaveAs2($docxPath, 16)
    $doc.ExportAsFixedFormat($pdfPath, 17)

    $oleCount = 0
    $progIds = @()
    foreach ($shape in $doc.InlineShapes) {
        if ($shape.Type -eq 1) {
            try {
                $progId = $shape.OLEFormat.ProgID
                if ($progId) {
                    $oleCount += 1
                    $progIds += $progId
                }
            } catch {
            }
        }
    }
    [pscustomobject]@{
        docx = $docxPath
        pdf = $pdfPath
        inline_shapes = $doc.InlineShapes.Count
        ole_equations = $oleCount
        prog_ids = ($progIds -join ',')
        bytes = (Get-Item -LiteralPath $docxPath).Length
    } | ConvertTo-Json -Compress
}
finally {
    if ($doc -ne $null) {
        $doc.Close($false)
    }
    if ($word -ne $null) {
        $word.Quit()
    }
    [System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($doc) | Out-Null
    [System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($word) | Out-Null
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
}
