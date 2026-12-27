@echo off
setlocal
set "PAGE=%~dp0index.html"
if not exist "%PAGE%" (
  echo Extrae todo el ZIP antes de abrir el aplicativo.
  pause
  exit /b 1
)
set "EDGE=%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"
if not exist "%EDGE%" set "EDGE=%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"
if not exist "%EDGE%" set "EDGE=%LOCALAPPDATA%\Microsoft\Edge\Application\msedge.exe"
if exist "%EDGE%" (
  start "" "%EDGE%" --app="file:///%PAGE:\=/%"
  exit /b 0
)
start "" "%PAGE%"
