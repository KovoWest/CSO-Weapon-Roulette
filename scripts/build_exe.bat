@echo off
REM PowerShell 빌드 스크립트를 호출해 최신 소스를 EXE에 반영합니다.
powershell -ExecutionPolicy Bypass -File "%~dp0build_exe.ps1"
pause

