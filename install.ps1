$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path

Write-Host "Installing Alaamri AutoCAD MCP locally..."

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw "Python 3 is required. Install it from https://www.python.org/downloads/ and run this script again."
}

python -m pip install --upgrade -r (Join-Path $Root "requirements.txt")

if (Get-Command codex -ErrorAction SilentlyContinue) {
    codex mcp remove alaamri-autocad 2>$null
    codex mcp add alaamri-autocad -- python (Join-Path $Root "server.py")
    Write-Host "Registered alaamri-autocad in Codex."
} else {
    Write-Warning "Codex CLI was not found. Install dependencies now, then register server.py in your MCP client."
}

Write-Host "Done. Open AutoCAD with a DWG, then start a new Codex session."
