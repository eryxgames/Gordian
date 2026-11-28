@echo off
rem Play Gordian Moon: fetches the engine (CLIo) once into .clio, then starts the game.
where py >nul 2>nul && (py -3 "%~dp0play.py" %*) || (python "%~dp0play.py" %*)
if errorlevel 1 pause
