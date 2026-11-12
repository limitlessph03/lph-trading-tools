param(
    [string]$Product = "",
    [ValidateSet("all", "code", "video")]
    [string]$Only = "all"
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
Push-Location $RepoRoot
try {
    $argsList = @("-m", "pipeline.release_workflow", "stage", "--only", $Only)
    if ($Product -ne "") {
        $argsList += @("--product", $Product)
    }
    Write-Host "[LPH Release] Staging incoming/ and video_incoming/ drops locally..." -ForegroundColor Cyan
    & python @argsList
    $exitCode = $LASTEXITCODE
    if (($Only -in @("all", "code")) -and (Test-Path "staging\LATEST_RELEASE_REPORT.md")) {
        Write-Host "`n--- LATEST CODE RELEASE REPORT ---" -ForegroundColor Yellow
        Get-Content "staging\LATEST_RELEASE_REPORT.md"
    }
    if (($Only -in @("all", "video")) -and (Test-Path "staging\LATEST_VIDEO_RELEASE_REPORT.md")) {
        Write-Host "`n--- LATEST VIDEO RELEASE REPORT ---" -ForegroundColor Yellow
        Get-Content "staging\LATEST_VIDEO_RELEASE_REPORT.md"
    }
    exit $exitCode
}
finally {
    Pop-Location
}
