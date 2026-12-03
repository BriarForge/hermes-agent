# Fork divergences

BriarForge/hermes-agent vs NousResearch/hermes-agent. This English intent ledger is not a SHA replay recipe. Assess each item against the next release tag's behavior, regardless of filenames; drop it if upstream satisfies it, otherwise re-implement on the new tree.

## Snapshot

- Baseline: upstream release `v0.23.6` (`a6d60eda2a`); fork HEAD adds D1, D3 and this ledger.
- Previous baseline: `v0.23.4`; sync on 2026-12-04 AWST.
- Active divergences: D1, D3, D4. Both re-implemented on this tag. D2 was already absorbed on `v0.22.2`.

## D1 — Install & Update E2E on forks

Forks often have no origin release tags. A manual dispatch or workflow call must still pick real upstream release baselines rather than fail or sample canaries. If scheduled triggers return, skip schedules on forks; never suppress manual dispatch or workflow calls. Before picking, if local release tags are absent on a fork, fetch them from `github.event.repository.parent.clone_url` (fallback `https://github.com/NousResearch/hermes-agent.git`). Both the shell and Python pickers must use local fetched tags when origin has no release refs; they must not try to fetch those same refs from fork origin. Error messages must mention the fork/shallow-clone case. Accept both CalVer and semver stable release names. Follow the schedule and picker if upstream renames the files.

On `v0.23.6`, `.github/workflows/install-e2e.yml` still has no schedule and still has `workflow_dispatch` and `workflow_call`; its pick-releases checkout still did not fetch missing parent tags (it uses `useblacksmith/checkout` with `fetch-tags: true`, so it fetches the fork's own empty tag set). `scripts/sandbox/pick-release-tags.sh` was still CalVer-only against origin, and `scripts/releases/pick_tags.py` still failed when origin had no release tags. Re-implemented on those three files plus `tests/scripts/test_pick_release_tags.py`. Reassess behavior on each new tag rather than replaying a commit.

Two naming series are live upstream at once: the legacy calendar series (`v2026.9.24`, Sept 2026) and the current semver series (`v0.23.6`, Dec 2026). Numeric version sort compares the first component, so `0` sorts below `2026` and a mixed list would report the September tag as the newest release and never sample the current one. The shell picker therefore keeps only the newest series present before sampling; within one series, name order is the chronology. The Python picker already orders by tag creation date and needs no such filter.

## D3 — No case-colliding agent contributor files

Neither `contributors/emails/agent@agents-Mac-mini.local` nor `contributors/emails/agent@Agents-Mac-mini.local` should be tracked. The stale agent IDs previously collided on case-insensitive filesystems and caused dirty checkouts and updater autostashes. On the next tag check *both* names case-insensitively; if upstream has neither, drop D3; otherwise remove both from the tree. On `v0.23.6`, the lowercase spelling returned and was removed. The uppercase spelling was absent.

## D4 — Script tests must not reach the desktop session

`tests/scripts/` runs the real `posix.sh`, whose `notify_fallback` showed real "Hermes update" popups on the developer's desktop. `tests/scripts/conftest.py` points `DBUS_SESSION_BUS_ADDRESS` at an unreachable path and removes `DISPLAY` and `WAYLAND_DISPLAY`. Drop it when upstream isolates these tests.

## Absorbed

D2 (Vite dashboard config): already satisfied by upstream on `v0.22.2`; do not re-implement.

## Host note

`/home/mike/Work/BriarForge/hermes-agent` is the fork checkout. `/home/mike/.hermes/hermes-agent` is a separate installed upstream clone; do not reset it as if it were this fork. Update only via a release-tag-safe path, never an updater path that syncs upstream/main.
