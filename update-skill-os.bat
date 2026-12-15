@echo off
setlocal
set "updateExitCode=1"
rem Run from any working directory. No local changes are discarded.
pushd "%~dp0"
if errorlevel 1 (
    echo FAILED: Could not open the Skill OS repository folder.
    goto :finish
)

for %%T in (git) do (
    where %%T >nul 2>nul
    if errorlevel 1 (
        echo ERROR: %%T is required on PATH.
        goto :failed
    )
)

rem Explorer may not inherit Codex's PATH. Also check installed PowerShell copies.
if defined SKILL_OS_PWSH goto :checkPowerShell
set "SKILL_OS_PWSH=pwsh"
where pwsh >nul 2>nul
if not errorlevel 1 goto :checkPowerShell
if exist "%ProgramFiles%\PowerShell\7\pwsh.exe" (
    set "SKILL_OS_PWSH=%ProgramFiles%\PowerShell\7\pwsh.exe"
    goto :checkPowerShell
)
for /f "delims=" %%P in ('call "%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -Command "foreach ($package in @(Get-AppxPackage -Name 'OpenAI.CodexPrimaryRuntime*')) { $candidate = Join-Path $package.InstallLocation 'dependencies\native\powershell\pwsh.exe'; if (Test-Path -LiteralPath $candidate) { Write-Output $candidate; break } }" 2^>nul') do set "SKILL_OS_PWSH=%%P"
:checkPowerShell
"%SKILL_OS_PWSH%" -NoProfile -Command "if ($PSVersionTable.PSVersion.Major -lt 7) { exit 1 }" >nul 2>nul
if errorlevel 1 (
    echo ERROR: PowerShell 7 could not be found. Install it or set SKILL_OS_PWSH to its pwsh.exe path.
    goto :failed
)

rem Resolve the CLI before changing or rebuilding anything.
if defined SKILL_OS_CODEX goto :checkCodex
set "SKILL_OS_CODEX=codex"
where codex >nul 2>nul
if not errorlevel 1 goto :checkCodex
for /f "delims=" %%P in ('call "%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -Command "foreach ($package in @(Get-AppxPackage -Name 'OpenAI.Codex')) { $candidate = Join-Path $package.InstallLocation 'app\resources\codex.exe'; if (Test-Path -LiteralPath $candidate) { Write-Output $candidate; break } }" 2^>nul') do set "SKILL_OS_CODEX=%%P"
:checkCodex
call "%SKILL_OS_CODEX%" --version >nul 2>nul
if errorlevel 1 (
    echo ERROR: Codex CLI could not be found. Set SKILL_OS_CODEX to its executable path, then run this file again.
    goto :failed
)

rem Allow an explicit interpreter; otherwise try PATH, then existing uv Python.
if defined SKILL_OS_PYTHON goto :checkPython
set "SKILL_OS_PYTHON=python"
python --version >nul 2>nul
if not errorlevel 1 goto :pythonReady
for /f "delims=" %%P in ('uv --no-cache python find --offline 3.12 2^>nul') do set "SKILL_OS_PYTHON=%%P"
:checkPython
"%SKILL_OS_PYTHON%" --version >nul 2>nul
if errorlevel 1 (
    echo ERROR: Set SKILL_OS_PYTHON to a working Python 3.10+ executable.
    goto :failed
)
:pythonReady

rem Refuse to deploy tracked edits mixed with the fetched release.
git diff --quiet --exit-code
if errorlevel 1 goto :dirty
git diff --cached --quiet --exit-code
if errorlevel 1 goto :dirty

echo [1/4] Getting latest changes from the current branch's upstream...
git pull --ff-only
if errorlevel 1 goto :failed

echo [2/4] Validating Skill OS...
"%SKILL_OS_PYTHON%" scripts\validate_library.py
if errorlevel 1 goto :failed

echo [3/4] Rebuilding the Claude plugin package...
"%SKILL_OS_PYTHON%" scripts\build_claude_plugin.py
if errorlevel 1 goto :failed

echo [4/4] Rebuilding and reinstalling SkillMesh in Codex...
"%SKILL_OS_PWSH%" -NoProfile -ExecutionPolicy Bypass -File scripts\Install-SkillMesh.ps1 -Apply -Python "%SKILL_OS_PYTHON%" -Codex "%SKILL_OS_CODEX%"
if errorlevel 1 goto :failed

echo.
echo SUCCESS: Skill OS updated and reinstalled. Start a new Codex task to load it.
echo Claude package: dist\skillmesh.plugin - install this manually in Claude if needed.
set "updateExitCode=0"
popd
goto :finish

:dirty
echo.
echo Update not started: your Skill OS folder has local changes.
echo Save these changes in Git before installing the latest version:
echo.
git status --short
echo.
echo Next: commit these files in Git, then run update-skill-os.bat again.
echo Nothing was downloaded, rebuilt, or reinstalled.
popd
goto :finish

:failed
echo FAILED: Update stopped. Review the error above before retrying.
popd

:finish
echo.
rem Keep double-clicked windows open; automation can opt out explicitly.
if /i not "%~1"=="--no-pause" pause
endlocal & exit /b %updateExitCode%
