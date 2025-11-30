# Cleanup script: delete generated sensitive files locally
# Run this from the repository root: .\cleanup.ps1

$paths = @(
    "**\private.pem",
    "**\public_key.pem",
    "found_secret.txt",
    "brute_output.log",
    "**\malicius-jwks.json"
)

Write-Host "Removing generated files (if present) ..."
foreach ($p in $paths) {
    Get-ChildItem -Path . -Filter (Split-Path $p -Leaf) -Recurse -ErrorAction SilentlyContinue | ForEach-Object {
        try {
            Remove-Item -LiteralPath $_.FullName -Force -ErrorAction Stop
            Write-Host "Removed: $($_.FullName)"
        } catch {
            # ignore
        }
    }
}

Write-Host "Local cleanup complete. Note: this does NOT rewrite git history. See README for git removal steps."
