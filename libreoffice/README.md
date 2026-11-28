# LibreOffice tweaks

Two mutually exclusive variants install local overrides under `/usr/local` so
they shadow distribution files without conflicting with `libreoffice-core`.

- `libreoffice-patch` — KDE Plasma. `/usr/local/bin/libreoffice` keeps the
  X11/xcb path (`QT_QPA_PLATFORM=xcb`, `WAYLAND_DISPLAY=invalid`); KWin handles
  XWayland popup bounds correctly.
- `libreoffice-patch-gtk` — non-KDE/GTK/Niri. `/usr/local/bin/libreoffice`
  forces native Wayland with the GTK3 VCL plugin (`SAL_USE_VCLPLUGIN=gtk3`,
  `GDK_BACKEND=wayland`). Under `xwayland-satellite`, long GTK menus lose their
  scroll arrows at 768p; native Wayland keeps them scrollable to the bottom.

Both variants install
`/usr/local/share/applications/libreoffice-startcenter.desktop` to make the
LibreOffice Start Center visible (`NoDisplay=false`).

## Build

```sh
rpmbuild --define "_sourcedir $PWD" --define "_srcrpmdir $PWD" -bs libreoffice-patch.spec
```

```sh
rpmbuild --define "_sourcedir $PWD" --define "_srcrpmdir $PWD" -bs libreoffice-patch-gtk.spec
```
