<!-- modjolt:generated start -->

# jqlang/jq: jq -q / --quiet: print nothing on standard output, like grep -q, but keep…

**Author not named**

A community mod. Not reviewed by ModJolt. Not endorsed by jq.

jq -q / --quiet: print nothing on standard output, like grep -q, but keep the exit status (also with -e) and the error messages on standard error exactly as without it

![A terminal: jq -eq '.port' config.json prints nothing and the shell echoes has a port; jq -eq '.tls' exits 1; jq -eq on secrets.json confirms an object without printing the token; a broken file still ](evidence/quiet.png)

_A terminal: jq -eq '.port' config.json prints nothing and the shell echoes has a port; jq -eq '.tls' exits 1; jq -eq on secrets.json confirms an object without printing the token; a broken file still  (mod content `fc997109022c`, 2026-12-18)._

## Use

**1.** Once, in Claude Code:

```text
/plugin install modjolt --marketplace modjolt/modjolt
```

**2.** There is no link to paste. The request appears when the mod is published. Until then this copy is the mod.

To run it yourself: approve it in your own terminal, then `modjolt use`.

Nothing from the mod runs until you approve it in your own terminal. ModJolt is tested with Node.js 20, 22 and 24.

## Share

Nothing is sent until you approve a publish plan in your own terminal. The repository would be under your GitHub account. The description would not call it an official ModJolt mod.

## Where it runs, and what was checked

| | Application runtime | Check record |
|---|---|---|
| macOS | Native. The checks ran the app on the host. | Code: commit `34f7186b8674` (from tag `jq-1.8.2`), mod content `fc997109022c`. Environment: macOS 27.3 (Apple silicon), on the host. Checks: quiet passed, stock-unchanged passed. Date: 2026-12-18. ModJolt 0.4.0-rc.6. |
| Linux | Not recorded. | Not recorded. |

ModJolt has not reviewed this mod. The author's own verification is not assumed: ModJolt runs every check again on your machine when you import it.

## What it does and does not do

It changes these files of jqlang/jq at commit `34f7186b8674` (from tag `jq-1.8.2`):

- `docs/content/manual/dev/manual.yml`
- `src/main.c`
- `tests/shtest`

| Check | What it shows | Command |
|---|---|---|
| `quiet` | proof: failed without the mod, passed with it | `python3 "$MODJOLT_CHECKS/quiet.py" quiet` |
| `stock-unchanged` | guard: passed with and without the mod | `python3 "$MODJOLT_CHECKS/quiet.py" stock` |

It does not touch your existing copies of jq or their data: your agent fetches a fresh copy. Undo restores code, not data the app stored while the mod ran. A check proves the behaviour it tests, not that the code is safe.

**Safety.** Someone else's code. Its checks, dependency install and build then run in the operating system's sandbox and with no network (the dependency download alone reaches package hosts, pinned by the lock file, and runs nothing; the rest of the install and builds then run sandboxed without network). The app then runs with your own rights.

## Licence

- Upstream: [jqlang/jq](https://github.com/jqlang/jq), MIT; its licence file: [UPSTREAM-COPYING](UPSTREAM-COPYING) (`COPYING`). The change follows the upstream licence.
- This repository's own files (checks, docs) are MIT ([LICENSE](LICENSE)), unless their creator says otherwise.
- Independent of the jqlang/jq project. Licence notices stay if the credit below is removed.

<!-- modjolt:generated end -->

Made with [ModJolt](https://github.com/modjolt/modjolt). This line may be removed. The licence notice stays.
