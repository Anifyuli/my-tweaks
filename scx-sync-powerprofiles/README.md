# scx-sync-powerprofiles

Userspace helper that keeps `scx_loader` scheduler mode in sync with the
desktop PowerProfiles active profile. It watches
`org.freedesktop.UPower.PowerProfiles.ActiveProfile` over D-Bus and switches the
running sched_ext scheduler via `scxctl`, mapping:

- `power-saver` → `powersave`
- `balanced` → `auto`
- `performance` → `lowlatency`

Ships `/usr/bin/scx-sync-powerprofiles-monitor` and
`scx-sync-powerprofiles.service`.

## Prerequisites

`scx-tools` (provides `scxctl` and the `scx_loader` D-Bus service) and
`scx-scheds` (provides the schedulers) come from the
`bieszczaders/kernel-cachyos-addons` Copr. `tuned-ppd` supplies the
PowerProfiles D-Bus property.

## Build

```sh
rpmbuild --define "_sourcedir $PWD" --define "_srcrpmdir $PWD" -bs scx-sync-powerprofiles.spec
```

## License

MIT — see `LICENSE`.
