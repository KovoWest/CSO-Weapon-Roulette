<#
CSO Weapon Roulette Windows 실행 파일 빌드 스크립트

수정 영향: main.py를 진입점으로 사용하므로 앱 시작 파일을 바꾸면 이 스크립트의
$EntryPoint도 함께 바꾼다. 이 스크립트는 매번 현재 소스에서 dist/ exe를 다시 만든다.
#>
$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $PSScriptRoot
Set-Location $ProjectRoot

$Python = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
$EntryPoint = Join-Path $ProjectRoot "main.py"

if (-not (Test-Path $Python)) {
    throw ".venv가 없습니다. 먼저 README.md의 가상환경 생성 절차를 실행하세요."
}

& $Python -m PyInstaller --noconfirm --clean --onefile --windowed --name "CSOWeaponRoulette" $EntryPoint
Write-Host "빌드 완료: $ProjectRoot\dist\CSOWeaponRoulette.exe"

