param(
    [int]$PollSeconds = 5,
    [switch]$Once
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$IncomingDir = Join-Path $RepoRoot "incoming"
$VideoIncomingDir = Join-Path $RepoRoot "video_incoming"

function Get-DropSignature {
    $items = @()
    foreach ($dir in @($IncomingDir, $VideoIncomingDir)) {
        if (Test-Path $dir) {
            $items += Get-ChildItem -Path $dir -Recurse -File -ErrorAction SilentlyContinue |
                Where-Object {
                    $_.FullName -notlike "*\_processed\*" -and
                    $_.Name -notin @("README.md", ".gitkeep", "Thumbs.db", ".DS_Store")
                }
        }
    }
    if (-not $items) { return "" }
    $sorted = $items | Sort-Object FullName
    return ($sorted | ForEach-Object { "$($_.FullName)|$($_.Length)|$($_.LastWriteTimeUtc.Ticks)" }) -join ";"
}

Write-Host "[LPH Watcher] Monitoring incoming/ and video_incoming/ every $PollSeconds s (Ctrl+C to stop)..." -ForegroundColor Cyan
$lastSig = ""

while ($true) {
    $sig = Get-DropSignature
    if ($sig -ne "" -and $sig -ne $lastSig) {
        $lastSig = $sig
        Write-Host "`n[LPH Watcher] New file detected -> running local stage..." -ForegroundColor Green
        & (Join-Path $PSScriptRoot "run_incoming_release.ps1")
    }
    if ($Once) { break }
    Start-Sleep -Seconds $PollSeconds
}
