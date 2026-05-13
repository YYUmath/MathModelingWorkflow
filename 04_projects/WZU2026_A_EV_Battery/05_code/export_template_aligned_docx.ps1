param(
    [string]$MarkdownPath = "04_projects/WZU2026_A_EV_Battery/08_paper/main_paper_template_aligned.md",
    [string]$TemplatePath = "C:\Users\ycy78\Documents\xwechat_files\wxid_sjaf0yr07ut312_34a3\msg\file\2026-05\论文的框架.docx",
    [string]$OutputPath = "04_projects/WZU2026_A_EV_Battery/08_paper/main_paper_template_aligned.docx"
)

$ErrorActionPreference = "Stop"

function Resolve-RequiredPath([string]$PathValue) {
    if (-not (Test-Path -LiteralPath $PathValue)) {
        throw "Path not found: $PathValue"
    }
    return (Resolve-Path -LiteralPath $PathValue).Path
}

function Strip-MarkdownInline([string]$Text) {
    $result = $Text
    $result = $result -replace '\*\*(.*?)\*\*', '$1'
    $result = $result -replace '`([^`]*)`', '$1'
    $result = $result -replace '\[(.*?)\]\((.*?)\)', '$1'
    return $result
}

function Is-TableSeparator([string]$Line) {
    $trimmed = $Line.Trim()
    if (-not $trimmed.StartsWith("|")) {
        return $false
    }
    $cells = $trimmed.Trim("|").Split("|")
    foreach ($cell in $cells) {
        if (($cell.Trim() -replace ":", "" -replace "-", "").Length -gt 0) {
            return $false
        }
    }
    return $true
}

function Parse-TableRows([string[]]$Lines) {
    $rows = New-Object System.Collections.Generic.List[object]
    foreach ($line in $Lines) {
        if (Is-TableSeparator $line) {
            continue
        }
        $cells = $line.Trim().Trim("|").Split("|") | ForEach-Object { Strip-MarkdownInline $_.Trim() }
        $rows.Add($cells)
    }
    return $rows
}

$markdownFullPath = Resolve-RequiredPath $MarkdownPath
$templateFullPath = Resolve-RequiredPath $TemplatePath
$outputFullPath = [System.IO.Path]::GetFullPath((Join-Path (Get-Location) $OutputPath))
$outputDir = Split-Path -Parent $outputFullPath
if (-not (Test-Path -LiteralPath $outputDir)) {
    New-Item -ItemType Directory -Path $outputDir | Out-Null
}

$mdDir = Split-Path -Parent $markdownFullPath
$lines = [System.IO.File]::ReadAllLines($markdownFullPath, [System.Text.Encoding]::UTF8)

$word = $null
$doc = $null
try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $doc = $word.Documents.Open($templateFullPath)
    $doc.Content.Delete()

    $wdStyleNormal = -1
    $wdStyleHeading1 = -2
    $wdStyleHeading2 = -3
    $wdStyleHeading3 = -4
    $wdStyleHeading4 = -5
    $wdStyleTitle = -63
    $wdAlignCenter = 1
    $wdAutoFitWindow = 2

    try {
        $normal = $doc.Styles.Item($wdStyleNormal)
        $normal.Font.Name = "Times New Roman"
        $normal.Font.NameFarEast = "宋体"
        $normal.Font.Size = 10.5
        $normal.ParagraphFormat.LineSpacingRule = 5
        $normal.ParagraphFormat.LineSpacing = 18
    } catch {
        # Style customization is best-effort because localized Word installs differ.
    }

    function Get-EndRange {
        return $doc.Range([Math]::Max(0, $doc.Content.End - 1), [Math]::Max(0, $doc.Content.End - 1))
    }

    function Add-Paragraph([string]$Text, [int]$StyleId = $wdStyleNormal, [bool]$Center = $false, [bool]$Code = $false) {
        $range = Get-EndRange
        $paragraph = $doc.Paragraphs.Add($range)
        $paragraph.Range.Text = $Text
        try { $paragraph.Range.Style = $doc.Styles.Item($StyleId) } catch {}
        if ($Center) {
            $paragraph.Range.ParagraphFormat.Alignment = $wdAlignCenter
        }
        if ($Code) {
            try {
                $paragraph.Range.Font.Name = "Courier New"
                $paragraph.Range.Font.Size = 9
            } catch {
                # Code-block font styling is optional for export.
            }
        }
        $paragraph.Range.InsertParagraphAfter()
    }

    function Add-WordTable([object]$Rows) {
        if ($Rows.Count -eq 0) {
            return
        }
        $rowCount = $Rows.Count
        $colCount = 0
        foreach ($row in $Rows) {
            if ($row.Count -gt $colCount) {
                $colCount = $row.Count
            }
        }
        if ($colCount -eq 0) {
            return
        }

        $range = Get-EndRange
        $table = $doc.Tables.Add($range, $rowCount, $colCount)
        $table.Borders.Enable = $true
        $table.AutoFitBehavior($wdAutoFitWindow) | Out-Null

        for ($r = 0; $r -lt $rowCount; $r++) {
            for ($c = 0; $c -lt $colCount; $c++) {
                $value = ""
                if ($c -lt $Rows[$r].Count) {
                    $value = [string]$Rows[$r][$c]
                }
                $cellRange = $table.Cell($r + 1, $c + 1).Range
                $cellRange.Text = $value
                $cellRange.Font.NameFarEast = "宋体"
                $cellRange.Font.Name = "Times New Roman"
                $cellRange.Font.Size = 9
                if ($r -eq 0) {
                    $cellRange.Bold = $true
                }
            }
        }
        $table.Range.InsertParagraphAfter()
    }

    function Add-Image([string]$Alt, [string]$ImageRef) {
        $imagePath = $ImageRef
        if (-not [System.IO.Path]::IsPathRooted($imagePath)) {
            $imagePath = [System.IO.Path]::GetFullPath((Join-Path $mdDir $imagePath))
        }
        if (-not (Test-Path -LiteralPath $imagePath)) {
            Add-Paragraph ("[图片缺失] " + $Alt + "：" + $ImageRef)
            return
        }
        $range = Get-EndRange
        $shape = $doc.InlineShapes.AddPicture($imagePath, $false, $true, $range)
        $shape.Range.ParagraphFormat.Alignment = $wdAlignCenter
        if ($shape.Width -gt 430) {
            $shape.LockAspectRatio = $true
            $shape.Width = 430
        }
        Add-Paragraph $Alt $wdStyleNormal $true
    }

    $inCode = $false
    $codeBuffer = New-Object System.Collections.Generic.List[string]
    $tableBuffer = New-Object System.Collections.Generic.List[string]
    $paragraphBuffer = New-Object System.Collections.Generic.List[string]
    $titleAdded = $false
    $codeFence = ([string][char]96) * 3

    function Flush-Paragraph {
        if ($paragraphBuffer.Count -gt 0) {
            $text = ($paragraphBuffer | ForEach-Object { $_.Trim() }) -join ""
            if ($text.Trim().Length -gt 0) {
                Add-Paragraph (Strip-MarkdownInline $text)
            }
            $paragraphBuffer.Clear()
        }
    }

    function Flush-Table {
        if ($tableBuffer.Count -gt 0) {
            $rows = Parse-TableRows $tableBuffer.ToArray()
            Add-WordTable $rows
            $tableBuffer.Clear()
        }
    }

    function Flush-Code {
        if ($codeBuffer.Count -gt 0) {
            Add-Paragraph ([string]::Join([Environment]::NewLine, $codeBuffer.ToArray())) $wdStyleNormal $false $true
            $codeBuffer.Clear()
        }
    }

    foreach ($rawLine in $lines) {
        $line = $rawLine.TrimEnd()

        if ($line.Trim().StartsWith($codeFence)) {
            Flush-Paragraph
            Flush-Table
            if ($inCode) {
                Flush-Code
                $inCode = $false
            } else {
                $inCode = $true
            }
            continue
        }

        if ($inCode) {
            $codeBuffer.Add($line)
            continue
        }

        if ($line.Trim().StartsWith('|')) {
            Flush-Paragraph
            $tableBuffer.Add($line)
            continue
        } else {
            Flush-Table
        }

        if ($line.Trim().Length -eq 0) {
            Flush-Paragraph
            continue
        }

        if ($line -match '^!\[(.*?)\]\((.*?)\)') {
            Flush-Paragraph
            Add-Image $matches[1] $matches[2]
            continue
        }

        if ($line -match '^# (.+)$') {
            Flush-Paragraph
            $text = Strip-MarkdownInline $matches[1]
            if (-not $titleAdded) {
                Add-Paragraph $text $wdStyleTitle $true
                $titleAdded = $true
            } else {
                Add-Paragraph $text $wdStyleHeading1
            }
            continue
        }

        if ($line -match '^## (.+)$') {
            Flush-Paragraph
            Add-Paragraph (Strip-MarkdownInline $matches[1]) $wdStyleHeading1
            continue
        }

        if ($line -match '^### (.+)$') {
            Flush-Paragraph
            Add-Paragraph (Strip-MarkdownInline $matches[1]) $wdStyleHeading2
            continue
        }

        if ($line -match '^#### (.+)$') {
            Flush-Paragraph
            Add-Paragraph (Strip-MarkdownInline $matches[1]) $wdStyleHeading3
            continue
        }

        if ($line -match '^> (.+)$') {
            Flush-Paragraph
            Add-Paragraph (Strip-MarkdownInline $matches[1])
            continue
        }

        if ($line -match '^\s*[-*]\s+(.+)$') {
            Flush-Paragraph
            Add-Paragraph ("• " + (Strip-MarkdownInline $matches[1]))
            continue
        }

        if ($line -match '^\s*\d+\.\s+(.+)$') {
            Flush-Paragraph
            Add-Paragraph ($line.Trim())
            continue
        }

        $paragraphBuffer.Add($line)
    }

    Flush-Paragraph
    Flush-Table
    Flush-Code

    $doc.SaveAs([ref]$outputFullPath)
    Write-Output "DOCX_CREATED: $outputFullPath"
} finally {
    if ($doc -ne $null) {
        $doc.Close([ref]$false)
    }
    if ($word -ne $null) {
        $word.Quit()
    }
}
