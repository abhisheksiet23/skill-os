@echo off
setlocal
set "updateExitCode=1"
set "updateStep=Checking your setup"
set "updateNext=Run this file from your Skill OS folder."
set "updateSource=Not checked"
set "updateValidation=Not run"
set "updatePackage=Not built"
set "updateInstall=Not run"
set "updateLog=%TEMP%\skill-os-update-%RANDOM%-%RANDOM%.log"
echo Skill OS update
echo Pull the latest source, check it, rebuild the package, and reinstall in Codex.
echo.
rem Run from any working directory. No local changes are discarded.
pushd "%~dp0"
if errorlevel 1 (
    echo Update could not start: the Skill OS folder could not be opened.
    echo Run this file from a folder you can access.
    goto :finish
)
echo Skill OS update started %DATE% %TIME% > "%updateLog%"
if errorlevel 1 (
    echo Update could not start: the diagnostic log could not be created.
    echo Check that your Windows temporary folder is writable, then try again.
    popd
    goto :finish
)
echo Checking your setup...

for %%T in (git) do (
    where %%T >nul 2>nul
    if errorlevel 1 (
        set "updateReason=Git could not be found."
        set "updateNext=Install Git for Windows, reopen this window, and try again."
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
    set "updateReason=PowerShell 7 could not be found or started."
    set "updateNext=Install PowerShell 7, or set SKILL_OS_PWSH to its pwsh.exe path. Then try again."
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
    set "updateReason=The Codex command-line tool could not be found or started."
    set "updateNext=Install or repair Codex, or set SKILL_OS_CODEX to its executable path. Then try again."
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
    set "updateReason=Python could not be found or started."
    set "updateNext=Install Python 3.10 or later, or set SKILL_OS_PYTHON to its executable path. Then try again."
    goto :failed
)
:pythonReady

rem Refuse to deploy tracked edits mixed with the fetched release.
git diff --quiet --exit-code >> "%updateLog%" 2>&1
if errorlevel 2 goto :gitCheckFailed
if errorlevel 1 goto :dirty
git diff --cached --quiet --exit-code >> "%updateLog%" 2>&1
if errorlevel 2 goto :gitCheckFailed
if errorlevel 1 goto :dirty

echo Setup ready.
echo.
set "updateStep=Getting the latest source"
set "updateReason=Git could not update this checkout."
set "updateNext=Check the Git message below. If the branches have diverged, resolve them before retrying."
set "updateSource=Update stopped; check the log"
echo [1/4] Getting the latest source...
git pull --ff-only >> "%updateLog%" 2>&1
if errorlevel 1 goto :failed
set "updateSource=Up to date with the current branch's upstream"
echo       Source is up to date.

set "updateStep=Checking the source"
set "updateReason=The source did not pass validation. Installation has not started."
set "updateNext=Fix the validation errors shown below, then run this file again."
set "updateValidation=Did not pass"
echo [2/4] Checking the source...
"%SKILL_OS_PYTHON%" scripts\validate_library.py >> "%updateLog%" 2>&1
if errorlevel 1 goto :failed
set "updateValidation=Passed"
echo       Source checks passed.

set "updateStep=Building the Claude package"
set "updateReason=The Claude package could not be built. Codex installation has not started."
set "updateNext=Check the build error below, fix its cause, then run this file again."
set "updatePackage=Build did not finish"
echo [3/4] Building the Claude package...
"%SKILL_OS_PYTHON%" scripts\build_claude_plugin.py >> "%updateLog%" 2>&1
if errorlevel 1 goto :failed
set "updatePackage=Built: dist\skillmesh.plugin"
echo       Package built.

set "updateStep=Installing in Codex"
set "updateReason=The installer did not confirm a successful installation."
set "updateNext=Check the installer error and recovery path in the log before retrying."
set "updateInstall=Not confirmed; check the log before retrying"
echo [4/4] Installing in Codex...
echo       Preparing dependencies and verifying installation. This may take a few minutes.
echo       To follow the details, open: %updateLog%
"%SKILL_OS_PWSH%" -NoProfile -ExecutionPolicy Bypass -File scripts\Install-SkillMesh.ps1 -Apply -Python "%SKILL_OS_PYTHON%" -Codex "%SKILL_OS_CODEX%" >> "%updateLog%" 2>&1
if errorlevel 1 goto :failed
set "updateInstall=Installed and verified"
echo       Codex installation verified.

echo.
echo Update complete. Skill OS is installed in Codex.
call :summary
echo.
echo Next: start a new Codex task to load the updated skills.
echo If you use Claude, install dist\skillmesh.plugin there manually.
set "updateExitCode=0"
popd
goto :finish

:dirty
echo.
echo Update not started. These files have local changes:
echo.
git -c core.quotePath=false diff --name-only
git -c core.quotePath=false diff --cached --name-only
echo.
echo Next: save these changes with a Git commit, then run this file again.
echo Nothing was downloaded, rebuilt, or reinstalled.
popd
goto :finish

:gitCheckFailed
set "updateReason=Git could not check this folder for local changes."
set "updateNext=Check the Git error below and confirm this is a Skill OS checkout."

:failed
echo.
echo Update incomplete.
echo Stopped at: %updateStep%.
echo %updateReason%
call :summary
echo.
echo Next: %updateNext%
echo %updateReason% >> "%updateLog%"
if "%updateStep%"=="Checking your setup" goto :failureLog
echo.
echo Recent diagnostic output:
"%SKILL_OS_PWSH%" -NoProfile -Command "Get-Content -LiteralPath $env:updateLog -Tail 15" 2>nul
:failureLog
echo.
echo Full log: %updateLog%
popd
goto :finish

:summary
echo.
echo   Source:        %updateSource%
echo   Source checks: %updateValidation%
echo   Claude package: %updatePackage%
echo   Codex:         %updateInstall%
exit /b

:finish
echo.
rem Keep double-clicked windows open; automation can opt out explicitly.
if /i not "%~1"=="--no-pause" (
    echo Press any key to close this updater.
    pause >nul
)
endlocal & exit /b %updateExitCode%
