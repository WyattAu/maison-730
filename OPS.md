# Ops notes

## Where things run

- Forgejo: services01, `192.168.0.136` (ssh alias `forgejo` -> `:2222`, user `git`).
  Stacks live in `/opt/stacks`; this repo's forge data is `/opt/stacks/operations/forgejo`.
- CI runners: the CachyOS fleet (`sis-rust`, `ubuntu-latest`, `docker-host`) plus one
  on the workstation, all polling services01.

## Remotes and pushing

| Remote | URL | Role |
|---|---|---|
| `origin` | `https://forgejo.wyattau.com/wyatt_admin/maison-730.git` | canonical forge |
| mirror | GitHub `WyattAu` | public mirror |

Pushes to Forgejo repos pass a **repo-lease** gate: acquire the lease first
(`repo-lease acquire <repo> 240`, a 240-minute lease), or use the estate wrapper
`ops/hosting/push-verified.sh` in SimpleInfrastructureStack, which does it
automatically. Without the lease, a push fails even when credentials are fine.

## Local gate

`make check` (voice-lint, mypy on code + tests, full suite) is the authority;
`make check-full` adds the coverage floor and the number-lint report. `make`
alone prints help.

## CI

`.forgejo/workflows/ci.yml` runs `make check` on the estate runners (fast gate on push, coverage and number-lint nightly). `.forgejo/workflows/release.yml` builds a wheel on a `v*` tag.

## Workflow constraint

The act_runner's actions layer can fail at container setup, so Forgejo workflows
here use plain git and shell steps, never `actions/checkout` (see
`.forgejo/workflows/ci.yml`).
