jq 1.8.2 with one change: `-q` / `--quiet` writes nothing to standard output, like `grep -q`, while the exit status (also with `-e`) and every error message stay as without it. See [the mod's page](https://github.com/modjolt/jq-quiet) for what it does and does not do.

Built from jq's source at 1.8.2 (`34f7186b`) and [the patch in this repository](https://github.com/modjolt/jq-quiet/blob/main/quiet/patch.diff) by [a public workflow](https://github.com/modjolt/jq-quiet/blob/main/.github/workflows/release.yml). Each Linux x64, Linux ARM64 and macOS Intel file was built on its own system, which then ran jq's full test suite and the mod's checks with it. The macOS Apple silicon file is cross-built on an Intel Mac and was tried the same way on an Apple silicon Mac by hand. The Linux files are static, with no library dependencies. `gh attestation verify <file> --repo modjolt/jq-quiet` shows where a file was built.

| File | For |
|---|---|
| `jq-quiet-linux-amd64.tar.gz` | Linux, x64 |
| `jq-quiet-linux-arm64.tar.gz` | Linux, ARM64 |
| `jq-quiet-macos-arm64.tar.gz` | macOS, Apple silicon |
| `jq-quiet-macos-amd64.tar.gz` | macOS, Intel |

Each holds one `jq` binary. Put it next to yours or in place of it; everything else works as in jq 1.8.2. `jq --version` says `jq-1.8.2-modjolt.1`. There is no Windows build.

On a Mac, a file downloaded in a browser needs `xattr -d com.apple.quarantine jq` before it starts.

Not made or endorsed by jq's maintainers. jq is MIT licensed (see COPYING in each file); the source of this build is jq 1.8.2 plus the patch linked above.
