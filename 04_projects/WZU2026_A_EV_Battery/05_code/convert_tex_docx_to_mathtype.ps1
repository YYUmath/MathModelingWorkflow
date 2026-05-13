param(
    [Parameter(Mandatory=$true)]
    [string]$InputDocx,

    [Parameter(Mandatory=$true)]
    [string]$OutputDocx
)

$ErrorActionPreference = 'Stop'

$inputPath = (Resolve-Path -LiteralPath $InputDocx).Path
$outputPath = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($OutputDocx)

$word = $null
$doc = $null
$converted = 0
$errors = New-Object System.Collections.Generic.List[string]

try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $doc = $word.Documents.Open($inputPath)

    # Iterate backwards because each conversion replaces selected TeX text with
    # an inline MathType OLE object, which can alter paragraph ranges.
    for ($i = $doc.Paragraphs.Count; $i -ge 1; $i--) {
        $paragraph = $doc.Paragraphs.Item($i)
        $text = $paragraph.Range.Text.Trim([char]13, [char]7, ' ', "`t")
        if ($text.StartsWith('$') -and $text.EndsWith('$') -and $text.Length -gt 2) {
            try {
                $range = $doc.Range($paragraph.Range.Start, $paragraph.Range.Start + $text.Length)
                $range.Select()
                $word.Run('MTTeXToggle.DlgMain')
                $converted += 1
            } catch {
                $errors.Add("Paragraph ${i}: $($_.Exception.Message)")
            }
        }
    }

    $doc.SaveAs2($outputPath)

    $progIds = New-Object System.Collections.Generic.List[string]
    for ($i = 1; $i -le $doc.InlineShapes.Count; $i++) {
        try {
            $progIds.Add($doc.InlineShapes.Item($i).OLEFormat.ProgID)
        } catch {
            $progIds.Add('non-ole')
        }
    }

    [pscustomobject]@{
        InputDocx = $inputPath
        OutputDocx = $outputPath
        Converted = $converted
        InlineShapes = $doc.InlineShapes.Count
        OMaths = $doc.OMaths.Count
        MathTypeObjects = ($progIds | Where-Object { $_ -eq 'Equation.DSMT4' }).Count
        Errors = ($errors -join ' | ')
    } | Format-List
} finally {
    if ($doc -ne $null) { $doc.Close([ref]$false) | Out-Null }
    if ($word -ne $null) { $word.Quit() | Out-Null }
    if ($doc -ne $null) { [System.Runtime.InteropServices.Marshal]::ReleaseComObject($doc) | Out-Null }
    if ($word -ne $null) { [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null }
}
