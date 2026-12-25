param([string]$Python = 'python',[switch]$Full)
$ErrorActionPreference = 'Stop'
$env:OMP_NUM_THREADS = '1'
$env:OPENBLAS_NUM_THREADS = '1'
$env:PYTHONDONTWRITEBYTECODE = '1'
$destination = Join-Path $PSScriptRoot '.venv'
$runtime = Join-Path $destination 'Scripts\python.exe'
if (!(Test-Path -LiteralPath $runtime)) {
    & $Python -m venv $destination
    if ($LASTEXITCODE) {throw 'Install 64-bit Python 3.12 or provide its path with -Python.'}
}
$requirements = if ($Full) {'requirements.lock'} else {'requirements.txt'}
& $runtime -m pip install --only-binary=:all: -r (Join-Path $PSScriptRoot $requirements)
if ($LASTEXITCODE) {throw 'Review the package installation messages above.'}
& $runtime (Join-Path $PSScriptRoot 'lab.py') doctor
if ($LASTEXITCODE) {throw 'Check the Python version and packages above.'}
Write-Output 'Start with .\.venv\Scripts\python.exe lab.py serve --open'
