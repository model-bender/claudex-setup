// run-hidden.js - launch the YouTube transcript pipeline with NO visible console window.
// Invoked by the 'YouTube URL Updater' scheduled task via: wscript.exe //B //E:JScript run-hidden.js
// Run() args: intWindowStyle 0 = hidden window; bWaitOnReturn true = wait for the pipeline to
// finish, so the task's duration and time-limit reflect the real run (and its 24h in-script gate
// still decides whether any actual work happens).
// WScript.Quit passes the pipeline's exit code through, so a crash shows up as the task's Last
// Result instead of a 0.
// JScript, not VBScript: Windows is deprecating VBScript and logged a warning on every hourly
// run. The two alternatives without a script host both fall short: `conhost.exe --headless`
// hides the window but reports 0 whatever the pipeline returns, and wslg.exe shows a dialog
// instead of running the command.
// Set before installing: the WSL distro after -d (Ubuntu is the default) and the repo path after cd. Use the same distro and path in install_scheduled_task.ps1.
var shell = WScript.CreateObject("WScript.Shell");
WScript.Quit(shell.Run('wsl.exe -d Ubuntu -e bash -lc "cd /home/YOUR_USER/path/to/claudex-setup && .venv-linux/bin/python scripts/run_pipeline.py"', 0, true));
