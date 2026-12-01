# my-tweaks

Small desktop-focused Fedora system tweaks packaged for Copr.

Copr project: <https://copr.fedorainfracloud.org/coprs/anifyuliansyah/my-tweaks/>

## Packages

| Package | Purpose |
| --- | --- |
| `scx-sync-powerprofiles` | Keeps the sched_ext scheduler in sync with the desktop PowerProfiles active profile via D-Bus. |
| `libreoffice-patch` | KDE Plasma LibreOffice tweaks: X11/xcb wrapper and visible Start Center. |
| `libreoffice-patch-gtk` | Non-KDE/GTK/Niri LibreOffice tweaks: GTK3-over-XWayland wrapper and visible Start Center. |

Install exactly one LibreOffice variant. They own the same `/usr/local` files,
provide `libreoffice-tweak`, and conflict with each other.

## Install

Enable the Copr repo:

```sh
sudo dnf copr enable anifyuliansyah/my-tweaks
```

Install the package you need:

```sh
sudo dnf install scx-sync-powerprofiles
```

KDE Plasma:

```sh
sudo dnf install libreoffice-patch
```

Non-KDE/GTK/Niri:

```sh
sudo dnf install libreoffice-patch-gtk
```

`scx-sync-powerprofiles` needs `scx-tools` and `scx-scheds` from the
`bieszczaders/kernel-cachyos-addons` Copr. See the Copr project instructions
for the full command sequence.

## Layout

- `scx-sync-powerprofiles/` — spec, monitor script, systemd unit, MIT license.
- `libreoffice/` — both LibreOffice variants, wrappers, and Start Center override.
  `libreoffice-patch-gtk` runs GTK3 through XWayland (`GDK_BACKEND=x11`) with
  `GTK_THEME=Adwaita`: the adw-gtk3/dank overrides make GTK menus taller than
  small screens, so plain Adwaita keeps them from clipping at the bottom.

## Build SRPMs locally

```sh
cd libreoffice
rpmbuild --define "_sourcedir $PWD" --define "_srcrpmdir $PWD" -bs libreoffice-patch.spec
rpmbuild --define "_sourcedir $PWD" --define "_srcrpmdir $PWD" -bs libreoffice-patch-gtk.spec
```

```sh
cd scx-sync-powerprofiles
rpmbuild --define "_sourcedir $PWD" --define "_srcrpmdir $PWD" -bs scx-sync-powerprofiles.spec
```

## Copr chroots

`fedora-44`, `fedora-45`, `fedora-rawhide`, and `epel-10` on both `x86_64`
and `aarch64`.

## License

Per-package licenses are declared in each spec file. `scx-sync-powerprofiles`
is MIT; see `scx-sync-powerprofiles/LICENSE`.
