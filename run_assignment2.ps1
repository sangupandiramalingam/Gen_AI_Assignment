# Reproduce in a separate clone or after backing up rag_results.
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
if (!(Test-Path $python)) { throw 'Create a Python 3.12 virtual environment as described in README.md.' }
$manifest = Get-Content 'rag_results/manifest.json' -Raw | ConvertFrom-Json
$saved = Join-Path 'rag_runs' $manifest.corpus_and_code_id
if (!(Test-Path (Join-Path $saved 'pair_3_focused_prompt.txt'))) {
    & $python -m pip install -r requirements-rag.txt
    if ($LASTEXITCODE -ne 0) { throw 'Installation failed.' }
    & $python rag.py --retrieve-only
    if ($LASTEXITCODE -ne 0) { throw 'Retrieval failed.' }
} else {
    Write-Host 'Using previously retrieved evidence. No re-indexing needed.'
    & $python -m pip install python-dotenv
    if ($LASTEXITCODE -ne 0) { throw 'Installation failed.' }
}
& $python resume_gemini.py
if ($LASTEXITCODE -ne 0) { throw 'API run stopped. Existing predictions were retained.' }
& $python evaluate_rag.py --bundle
if ($LASTEXITCODE -ne 0) { throw 'Evaluation failed.' }
Write-Host 'Review the citation evidence privately before submission.'
