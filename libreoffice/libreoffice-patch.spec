%global debug_package %{nil}

Name:           libreoffice-patch
Version:        1.0.0
Release:        2%{?dist}
Summary:        LibreOffice KDE Plasma tweak: X11 wrapper and visible Start Center
License:        MPL-2.0
URL:            https://copr.fedorainfracloud.org/coprs/anifyuliansyah/my-tweaks/
Source0:        libreoffice-wrapper-plasma
Source1:        libreoffice-startcenter.desktop
BuildArch:      noarch
Requires:       libreoffice-core
Requires:       desktop-file-utils
Provides:       libreoffice-tweak = %{version}-%{release}
Conflicts:      libreoffice-patch-gtk

%description
KDE Plasma variant of the local LibreOffice tweaks, installed under /usr/local so
they shadow distribution files without conflicting with libreoffice-core:

* /usr/local/bin/libreoffice wraps /usr/bin/libreoffice and keeps the X11 path
  (QT_QPA_PLATFORM=xcb, WAYLAND_DISPLAY=invalid). KWin handles XWayland popup
  bounds correctly, so Plasma does not need the GTK/native-Wayland workaround.
* /usr/local/share/applications/libreoffice-startcenter.desktop re-enables the
  Start Center entry (NoDisplay=false) and launches the wrapper above.

Use libreoffice-patch-gtk instead on non-KDE Plasma desktops such as Niri.

%prep

%build

%install
install -d %{buildroot}%{_prefix}/local/bin
install -d %{buildroot}%{_prefix}/local/share/applications
install -m 0755 %{SOURCE0} %{buildroot}%{_prefix}/local/bin/libreoffice
install -m 0644 %{SOURCE1} %{buildroot}%{_prefix}/local/share/applications/libreoffice-startcenter.desktop

%post
update-desktop-database %{_prefix}/local/share/applications &>/dev/null || :

%postun
update-desktop-database %{_prefix}/local/share/applications &>/dev/null || :

%files
%{_prefix}/local/bin/libreoffice
%{_prefix}/local/share/applications/libreoffice-startcenter.desktop

%changelog
* Sat Nov 28 2026 anifyuli <anifyuli007@outlook.co.id> - 1.0.0-2
- Mark as the KDE Plasma variant and conflict with libreoffice-patch-gtk

* Mon Nov 09 2026 anifyuli <anifyuli007@outlook.co.id> - 1.0.0-1
- Initial package: Qt xcb wrapper + visible Start Center desktop override
