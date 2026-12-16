# Verifying and preparing a local runtime (Laravel/PHP repo)

Use when the owner asks "can I run it on my PC?", or before writing application code that has to pass the repo's own gate.

## 1. Probe before promising anything

- `php -v` on `PATH` is not evidence: a build can be healthy and still lack `pdo_mysql`, and `vendor/` may be locked to a newer minimum than the installed one. Compare the platform requirement (`vendor/composer/platform_check.php`, or the fatal error text) against the module list.
- Inventory in one batch: `php -v`, `php -m | grep -iE 'pdo_mysql|pdo_sqlite|mbstring|intl|openssl|zip'`, `node -v`, `pnpm -v`, `composer --version`, `git --version`, and `netstat -an | grep 3306`.
- Native binaries do not accept MSYS `/c/...` paths under this shell — call `C:/Users/.../php.exe` and pass `C:/.../composer.phar`.
- If several builds exist (winget PHP, a portable `tools/phpXX`, a Laragon/XAMPP tree), choose by the module the app needs, then run everything through that absolute path. Note the choice in the runbook; the next session will otherwise repeat the probe.
- Known on this box (verified): `C:\Users\Admin\tools\php84\php.exe` (8.4.28, has `pdo_mysql`), Composer at `C:\Users\Admin\work\tools\composer.phar` (run it *through* php84), and `php` on `PATH` is 8.3.37 with **no** `pdo_mysql` — bare `php artisan` dies at the first DB call.

## 2. Reuse a twin tree instead of downloading

- `sha1sum composer.lock` in the target clone and in any already-working copy on the box. Identical lock means identical dependency contract: copy `vendor/` (`robocopy "<src>\vendor" "<dst>\vendor" /E /NFL /NDL /NJH /NJS /NP /MT:16`) rather than `composer install`.
- Rebuild through the matching PHP when the lock differs: `& $php $composerPhar install`.

## 3. Prepare the databases the configs name

- Two names matter: `DB_DATABASE` in `.env` for the app, `DB_DATABASE` in `phpunit.xml` for tests. Create both with the same PHP, no client needed:

```php
$p = new PDO("mysql:host=127.0.0.1;port=3306", "root", "");
$p->exec("CREATE DATABASE IF NOT EXISTS `app_db` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci");
```

- Copy `.env` from the working twin and change only `APP_URL` and `DB_DATABASE`; it is gitignored, so never commit it.

## 4. Boot in ascending order, stop at the first failure

1. `artisan --version` — proves autoload, `.env` and key without touching the DB.
2. `artisan migrate --force`.
3. `artisan db:seed --force` when a dataset is wanted.
4. `artisan serve --host=127.0.0.1 --port=<free port>` + `curl` a route that renders (`/login`), then stop it.

- Serve the clone on its own port: a familiar port (8080, 8000) is usually a *different* tree already running, and its 200 says nothing about the branch under test.
- Stop by PID: `netstat -ano | grep :<port>` → `powershell -NoProfile -Command "Stop-Process -Id <pid> -Force"`. `taskkill //PID` from git-bash mangles the switch and exits 1 while the server keeps listening.

## 5. Test in ascending cost, report counts

- One unit file (seconds), then one feature *directory* (each feature run re-migrates the test DB — assume about a minute per file), then the full gate.
- The full gate is the repo's quality script (e.g. `composer quality`: formatter check + static analysis + suite). A filtered pass is not the suite; say which files ran.
- Some trees wrap PHPUnit in a JSON printer; quote the payload (`{"result":"passed","tests":21,"assertions":52}`) rather than the word "passed".

## 6. Hand the result back as a runbook

- Answer with the verified inventory (which binary, which ports, which databases, what was executed) and the two commands that matter, not prose.
- Write it into the project folder (`00-brief/local-run.md`) with a "what will bite" list: wrong `php` on PATH, slow feature tests, the demo on another port being a different tree, `.env` exclusion.
- Update the spec that was blocked on the runtime: replace "not implemented, no vendor" with the verified state and what is still owed (the full gate). A stale blocker paragraph is how the next session re-litigates a solved problem.

## 7. Proving a sign-in works (break-glass, or no provider locally)

- A failed local login is a database or port mismatch before it is a credential problem. Check in this order: which database the app answering *that URL* reads (a familiar port is usually a different tree), whether anything is listening on the clone's port, and whether the password field is the one actually being submitted — an OAuth button sits above it and does nothing without provider keys. On this box: the demo on `:8080` reads `supportos`, the clone on `:8090` reads `supportos_gitlab`, and a user created in one does not exist in the other.
- Seed the account in **every** database the box serves, not only the clone's, and create it idempotently:

```php
$u = User::updateOrCreate(['email' => $email], ['name' => $name, 'password' => bcrypt($localPassword)]);
$u->forceFill(['email_verified_at' => now()])->save();   // often not fillable: updateOrCreate drops it silently
$u->syncRoles(['super_admin']);
```

  Re-read the row (`$u->fresh()->email_verified_at`) before telling anyone the account is ready; a mass-assignment drop looks like a working create.
- Verify over HTTP, not in tinker. An Inertia/Vue login page ships no `<input>` in its HTML, so a form-scrape finds nothing: keep the cookie jar from `curl -c jar /login`, read the `XSRF-TOKEN` cookie, then `POST /login` as JSON with `X-XSRF-TOKEN: <url-decoded token>` and `X-Requested-With: XMLHttpRequest`. Expect `302 → /dashboard`; then `curl -b jar -L /dashboard` and assert the address appears in the body. `Auth::attempt` proves the password, not the session.
- Never enable break-glass outside `local`/`testing`, and mark any password written into a runbook as local-only, never reused.
- Say which URL and which database the account was proven on; "the login works" without that pair is the sentence that sent the owner to the wrong port.
