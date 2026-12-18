# jq, with -q / --quiet

<!-- modjolt:generated start -->
<img src="images/modjolt-mark.png" alt="ModJolt" width="160">

**Official [ModJolt](https://github.com/modjolt/modjolt) mod.** ModJolt: you describe the feature you want in an app, Claude Code builds it, and ModJolt keeps it working when the app updates. Not endorsed by jq's maintainers.

![A terminal: jq -eq '.port' config.json prints nothing and the shell echoes has a port; jq -eq '.tls' exits 1; jq -eq on secrets.json confirms an object without printing the token; a broken file still gets jq's parse error; find -execdir jq -eq lists only the settings.json that has a Value](images/quiet.png)

`jq -q` writes nothing to standard output, like `grep -q`. Together with `-e` it tests a value without printing it: `jq -eq '.port' config.json && echo ok`. No `> /dev/null`, so it works where there is no shell to redirect, such as systemd's `ExecCondition=` or `find -execdir`, and it keeps sensitive values out of CI logs. The exit status and every error message stay exactly what they are without `-q`. For [jq](https://github.com/jqlang/jq) 1.8.2.

**Get it.** One `jq` binary, next to yours or in place of it. On Linux x64 (static, no dependencies):

```bash
curl -fsSL https://github.com/modjolt/jq-quiet/releases/download/v1/jq-quiet-linux-amd64.tar.gz | tar xz && ./jq/jq --version
```

[All downloads](https://github.com/modjolt/jq-quiet/releases/latest): Linux x64 and ARM64, macOS Apple silicon and Intel.

**Asked for in** [jq #1225](https://github.com/jqlang/jq/issues/1225) ([our answer](https://github.com/jqlang/jq/issues/1225#issuecomment-7839089137)).

## Install

**Runs on macOS.** Not tried on Linux yet. Builds with autotools (autoconf, automake, libtool) and a C compiler; oniguruma is built in.

**1.** Once, in Claude Code:

```text
/plugin install modjolt --marketplace modjolt/modjolt
```

**2.** Paste:

```text
Give me jqlang/jq with this exact mod: https://github.com/modjolt/jq-quiet/tree/569ac4189d4736c2a1f584f5df76f3ff565bb1f1/quiet and nothing else. Use ModJolt from its Claude Code plugin; if ModJolt is not installed, stop and ask me to run /plugin install modjolt --marketplace modjolt/modjolt first. Use a fresh copy of the jq version the mod names. Show me what the mod changes and stop for my own approval before any third-party code runs. Then open the working app.
```

Nothing from the mod runs until you approve it in your own terminal. The link is pinned to commit `569ac4189d4736c2a1f584f5df76f3ff565bb1f1`.

## What it does and does not do

jq gets one option, `-q` / `--quiet`.

- Nothing is written to standard output: no values, no `--seq` separators, no newlines.
- The exit status is the one jq would give without `-q`: with `-e`, 0, 1 or 4 from the last value; parse and runtime errors still exit 5 (2 for usage and system errors).
- Standard error is untouched: parse errors, runtime errors, `debug`, `stderr` and `halt_error` messages appear as before.
- It combines with other short options: `-eq`, `-qe`, `-rq`.
- `jq --help` and the manual describe it, and jq's own test suite has new tests for it.

Limits: jq still reads every input to the end, since with `-e` the last value decides the exit status; it does not stop at the first match like `grep -q`.

**Create.** Ask Claude to extend this mod and keep these checks. That stays on your machine until you share it.

**Share.** A mod you publish is a community mod under your name. It is not an official ModJolt mod.

## Checks and the tested code

| | Application runtime | Check record |
|---|---|---|
| macOS | Native. | 2026-12-18, on a Mac. Code: jq jq-1.8.2, mod tree `569ac4189d4736c2a1f584f5df76f3ff565bb1f1`. Evidence: `quiet/images/quiet.png` in that tree. Checks: `quiet` and `stock-unchanged`. |
| Linux | The app can run on Linux. | Not recorded. |

Builds with autotools (autoconf, automake, libtool) and a C compiler; oniguruma is built in. The checks need Python 3.8 or newer. The download at the top needs no build tools and no ModJolt.

## Licence

Independent mod, not endorsed by jq's maintainers; the code change follows jq's MIT licence ([UPSTREAM-LICENSE](quiet/UPSTREAM-LICENSE)); this repository's own files (checks, docs) are MIT ([LICENSE](LICENSE)).

Made with [ModJolt](https://github.com/modjolt/modjolt). Make the feature. Keep the change. Share the feature, not the fork.
<!-- modjolt:generated end -->
