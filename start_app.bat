@echo off
rem Drop and Create for Windows: double-click to start. Close this window to stop it.
rem First start only: if Python 3.9+ isn't installed, a private copy of Python is downloaded into
rem runtime\ (nothing is installed on the computer), and Guy's lists are downloaded into wildcards\.
setlocal
cd /d "%~dp0"
set "PY="
if exist "runtime\python\python.exe" set "PY=runtime\python\python.exe"
if not defined PY (
  py -3 -c "import sys; sys.exit(sys.version_info < (3, 9))" >nul 2>&1 && set "PY=py -3"
)
if not defined PY (
  python -c "import sys; sys.exit(sys.version_info < (3, 9))" >nul 2>&1 && set "PY=python"
)
if not defined PY call :getpython || goto :failed
%PY% serve.py %*
if errorlevel 1 goto :failed
exit /b 0

:getpython
set "ARCH=amd64"
set "SHA=52b9775fe08eb7344068fb2ea161482cd78fdccbbe921603271cd60aaaec5964"
if /i "%PROCESSOR_ARCHITECTURE%"=="ARM64" (
  set "ARCH=arm64"
  set "SHA=e3468b4af2bec7dd6390a271f347213b1a18658b0bf33a9d2b73554a2fba536e"
)
echo Python was not found. Downloading a private copy of Python 3.14.11 from python.org (about 12 MB)...
if not exist runtime mkdir runtime
set "URL=https://www.python.org/ftp/python/3.14.11/python-3.14.11-embed-%ARCH%.zip"
if exist "%SystemRoot%\System32\curl.exe" (
  "%SystemRoot%\System32\curl.exe" -fL --retry 3 --connect-timeout 20 --max-time 600 -o runtime\python.zip "%URL%"
) else (
  powershell -NoProfile -Command "$ProgressPreference='SilentlyContinue'; [Net.ServicePointManager]::SecurityProtocol='Tls12'; Invoke-WebRequest -UseBasicParsing '%URL%' -OutFile 'runtime\python.zip' -TimeoutSec 600"
)
if errorlevel 1 (echo The Python download failed. Check your internet connection and start again.& exit /b 1)
powershell -NoProfile -Command "$ErrorActionPreference='Stop'; $ProgressPreference='SilentlyContinue'; $z='runtime\python.zip'; if ((Get-FileHash $z -Algorithm SHA256).Hash -ne '%SHA%') { Remove-Item $z; throw 'The Python download did not match its checksum. Try again later.' }; Expand-Archive $z 'runtime\python' -Force; Remove-Item $z"
if errorlevel 1 exit /b 1
set "PY=runtime\python\python.exe"
exit /b 0

:failed
echo.
echo Drop and Create stopped. Read the message above, then press a key to close this window.
pause >nul
exit /b 1
