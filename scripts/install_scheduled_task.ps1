<#
Registers a Windows Scheduled Task that runs run_pipeline.py to discover new
YouTube videos for the creators in transcripts/urls.txt and fetch transcripts.

Why Task Scheduler (not WSL cron): it's VPN-independent and doesn't need the
distro to be awake on a timer. The task runs a local copy of run-hidden.js,
whose wsl.exe starts the distro on demand and runs the pipeline INSIDE WSL using
a dedicated Linux venv (.venv-linux). The pipeline command itself lives in
run-hidden.js. Nothing launches from a \\wsl.localhost\ path, which Task
Scheduler can't reliably resolve at run time (0x80070002 "file not found").

Run from an elevated PowerShell (Run as Administrator). Updating the existing
task fails with Access Denied (0x80070005) without elevation:
    powershell -ExecutionPolicy Bypass -File scripts\install_scheduled_task.ps1

Re-run any time to update the task (it uses -Force). Remove with:
    Unregister-ScheduledTask -TaskName 'YouTube URL Updater' -Confirm:$false
#>

$ErrorActionPreference = 'Stop'

# The pipeline runs inside WSL with the repo's dedicated Linux venv at
# .venv-linux (has youtube-transcript-api, which brings in requests). Create it
# with:
#   wsl -d Ubuntu -e bash -lc 'cd <repo> && uv venv .venv-linux \
#   --python 3.14 && uv pip install --python .venv-linux/bin/python \
#   youtube-transcript-api requests'
$venvPy   = '\\wsl.localhost\Ubuntu\home\YOUR_USER\path\to\claudex-setup\.venv-linux\bin\python'
$taskName = 'YouTube URL Updater'

if (-not (Test-Path $venvPy)) {
    throw "Linux venv Python not found at $venvPy - create .venv-linux in the repo first (see header)."
}

# The launcher is copied to a local folder because the task fires at logon,
# often before WSL has booted. A script on \\wsl.localhost\ is unreachable then,
# so wscript exits 1 without running anything. wsl.exe inside the local copy
# boots the distro itself. Re-run this installer after editing run-hidden.js.
$launcherDir = "$env:LOCALAPPDATA\claudex-setup"
New-Item -ItemType Directory -Force -Path $launcherDir | Out-Null
Copy-Item '\\wsl.localhost\Ubuntu\home\YOUR_USER\path\to\claudex-setup\scripts\run-hidden.js' "$launcherDir\run-hidden.js" -Force

# //E:JScript names the engine, so a changed .js file association can't break the task.
$action  = New-ScheduledTaskAction -Execute "$env:WINDIR\System32\wscript.exe" -Argument "//B //E:JScript `"$launcherDir\run-hidden.js`""
# Fire at logon AND every hour while the PC is on. Logon alone never fires on a
# PC that stays logged in (unlocking the screen is not a logon): there was no
# logon from 2026-10-10 to 2026-10-13, so no run either. run_pipeline.py's own
# 24h gate decides when to actually do work, so all but about one fire a day are
# instant no-ops. No -RepetitionDuration means the hourly repeat never expires.
# -User limits the logon trigger to this account, as the reference XML does.
# Without it the task fires when any account signs in, then cannot run as us.
$logonTrigger  = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
$hourlyTrigger = New-ScheduledTaskTrigger -Once -At (Get-Date).Date -RepetitionInterval (New-TimeSpan -Hours 1)

# Run only when the user is logged on.
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive

# Catch up on a missed run (e.g. PC was off Monday 9am); don't stop on battery.
$settings = New-ScheduledTaskSettingsSet `
    -StartWhenAvailable `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 15)

Register-ScheduledTask -TaskName $taskName `
    -Action $action -Trigger @($logonTrigger, $hourlyTrigger) -Principal $principal -Settings $settings `
    -Description 'Logon and hourly triggers; a 24h in-script gate makes it run at most once a day. Discovers new videos and fetches a batch of transcripts.' `
    -Force | Out-Null

# The launcher was VBScript until 2026-12-02. Drop that stale copy only now:
# a failed registration (say, without elevation) leaves the old task pointing
# at it, and deleting it first would break that task too.
Remove-Item "$launcherDir\run-hidden.vbs" -ErrorAction SilentlyContinue

Write-Host "Registered scheduled task '$taskName' (logon + hourly; 24h in-script gate)."
Get-ScheduledTask -TaskName $taskName | Format-List TaskName, State
