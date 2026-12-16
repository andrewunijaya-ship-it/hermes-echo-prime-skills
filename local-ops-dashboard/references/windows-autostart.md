# Windows login autostart for a local service

Goal: a localhost service (dashboard, worker, watcher) starts when the user logs in, with no
admin rights, no console window, and a way to prove it actually ran.

## Pick the mechanism

| Mechanism | When | Notes |
|---|---|---|
| HKCU `...\CurrentVersion\Run` | default choice | per-user, no admin, runs at login, one visible command line |
| Startup folder shortcut | same effect | harder to inspect/verify programmatically |
| Task Scheduler `ONLOGON` | need restart-on-failure, delay, or run-whatever | needs credentials for "run whether logged on or not" |
| Real service (`sc`/NSSM) | must run with no user session | needs admin + wrapper; usually overkill |

A "service" request from a normal user is almost always satisfied by HKCU Run. Say which one you
chose and what it does not do (no start before login, no crash restart).

## Recipe: HKCU Run + PowerShell 7 + pythonw

1. `autostart.ps1` in the project folder:
   - exit 0 immediately if the port already listens (`Get-NetTCPConnection -LocalPort N -State
     Listen`, fallback `netstat -ano | Select-String ":N\s+.*LISTENING"`);
   - resolve the interpreter: newest Hermes venv `pythonw.exe`, then the Hermes tools dir, then
     `(Get-Command pythonw.exe).Source`;
   - `Start-Process -FilePath $py -ArgumentList $quotedScript -WorkingDirectory $base
     -WindowStyle Hidden -RedirectStandardOutput out.log -RedirectStandardError err.log`;
   - append a line to `autostart.log` in both branches (started / already running).
2. `register-autostart.ps1`: resolve `pwsh.exe` (fall back to `powershell.exe`) and write
   `HKCU:\Software\Microsoft\Windows\CurrentVersion\Run` value `Name` =
   `"<exe>" -NoProfile -NoLogo -ExecutionPolicy Bypass -WindowStyle Hidden -File "<autostart.ps1>"`.
3. Thin `enable-autostart.cmd` / `disable-autostart.cmd` / `stop-service.cmd` wrappers.

## Pitfalls that cost real time

- **PowerShell 5.1 reads BOM-less UTF-8 as ANSI.** An em dash or curly quote in a `.ps1` is a
  parse error (`The string is missing the terminator`). Keep launcher scripts ASCII-only, and run
  them on `pwsh` 7 when available. Check `pwsh -v` before assuming 5.1.
- **`Start-Process -ArgumentList @($path)` does not quote.** PowerShell joins the array with
  spaces, so a path containing spaces arrives truncated and the child exits with code 2 and no
  message. Quote by hand: `$arg = '"' + $script + '"'` and pass that string.
- **`pythonw.exe` has no stdout.** `print()` raises `AttributeError: 'NoneType' object has no
  attribute 'write'` and kills the process right after it logged its start line — the symptom is
  "it ran once, then nothing". Guard prints or redirect stdout/stderr from the launcher.
- **Run values are raw CreateProcess command lines.** Quote the executable path and the script
  path; PATH lookup works but aliases can move after an upgrade.
- **Store-app aliases (`WindowsApps\pwsh.exe`) work** but are per-user registrations; keep the
  re-register script so a moved alias is one click to repair.
- **Do not let two instances bind the same port**: `allow_reuse_address = False` on the server and
  a port check in the launcher.

## Verify (do all four)

1. Run the launcher once: the service answers (`curl -s http://127.0.0.1:PORT/api/health` → 200).
2. Run it again: it logs `already listening` and there is still exactly one LISTENING socket
   (`netstat -ano | grep ":PORT.*LISTENING"`).
3. `reg query HKCU\...\Run /v <Name>` returns the exact command line you intended.
4. Kill the process and run the launcher again to prove it self-heals; then check the service log
   has a fresh start line with today's timestamp.

If the service is silent, read `server.err.log` / `autostart.log` before touching code — the
windowless path has no console, so the log is the only evidence.
