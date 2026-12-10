@echo off
rem Play Gordian Moon: fetches the engine (CLIo) once into .clio, then starts the game.
where py >nul 2>nul
if errorlevel 1 (python "%~dp0play.py" %*) else (py -3 "%~dp0play.py" %*)
rem An error keeps the window open to be read; leaving with Ctrl+C (130) does not.
if errorlevel 1 if not errorlevel 130 pause
