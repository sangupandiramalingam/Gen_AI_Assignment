# Run only after reviewing the enclosed report and citation audit.
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
if (!(Test-Path '.git')) { throw 'Extract this update into your existing Gen_AI_Assignment Git repository.' }
$remote = git remote get-url origin
if ($LASTEXITCODE -ne 0 -or $remote -notmatch 'sangupandiramalingam/Gen_AI_Assignment(\.git)?$') {
    throw 'Unexpected origin. No files have been staged.'
}
$dirty = git diff --cached --name-only
if ($dirty) { throw 'Other files are already staged. Commit or unstage them first.' }
$files = @('.gitignore','README.md','rag.py','resume_gemini.py','evaluate_rag.py', 'requirements-rag.txt','run_assignment2.ps1','push_assignment2.ps1','rag_results')
$oldFiles = @('run_local.py','requirements-local.txt','rag_results/pair_1_prompt_only.json','rag_results/pair_2_prompt_only.json','rag_results/pair_3_prompt_only.json')
$presentOldFiles = @($oldFiles | Where-Object { Test-Path $_ })
if ($presentOldFiles.Count -gt 0) { throw 'Old Qwen files still exist. Back them up outside this repository before running the script.' }
# Never publish a mixed-model or incomplete result set.
foreach ($pair in 1..3) {
    foreach ($setting in @('baseline','improved','focused')) {
        $f = "rag_results/pair_${pair}_${setting}.json"
        if (!(Test-Path $f)) { throw "Missing Gemini prediction: $f" }
        $prediction = Get-Content $f -Raw | ConvertFrom-Json
        if ($prediction.model -ne 'gemini-3.8-flash') { throw "Unexpected model in $f" }
    }
}
$review = Get-Content 'rag_results/manual_review.json' -Raw | ConvertFrom-Json
foreach ($entry in $review.experiments.PSObject.Properties) {
    if ($null -eq $entry.Value.claim_correct -or $null -eq $entry.Value.all_statements_cited) { throw 'Citation and claim manual review is still pending.' }
    foreach ($c in $entry.Value.citation_occurrences) { if ($null -eq $c.correct) { throw 'Citation review pending.' } }
}
git add -- $files
if ($LASTEXITCODE -ne 0) { throw 'Staging failed.' }
$staged = git diff --cached --name-only
if ($staged -match '(^|/)(\.env$|rag_runs/|Data/)|\.pdf$|\.gguf$|\.zip$') { throw 'Private or large file staged. Do not commit.' }
git diff --cached --stat
if (!$staged) { Write-Host 'No changes to commit.'; exit 0 }
git commit -m 'Complete Assignment 2 RAG implementation and experiments'
if ($LASTEXITCODE -ne 0) { throw 'Commit failed.' }
git push origin main
if ($LASTEXITCODE -ne 0) { throw 'Push failed. Check your GitHub login and branch.' }
git status
