%global debug_package %{nil}

Name:           libreoffice-patch-gtk
Version:        1.0.0
Release:        3%{?dist}
Summary:        LibreOffice non-KDE GTK tweak: XWayland GTK3 wrapper and visible Start Center
License:        MPL-2.0
URL:            https://copr.fedorainfracloud.org/coprs/anifyuliansyah/my-tweaks/
Source0:        libreoffice-wrapper-gtk
Source1:        libreoffice-startcenter.desktop
BuildArch:      noarch
Requires:       libreoffice-core
Requires:       libreoffice-gtk3
Requires:       desktop-file-utils
Provides:       libreoffice-tweak = %{version}-%{release}
Conflicts:      libreoffice-patch

%description
Non-KDE Plasma variant of the local LibreOffice tweaks, installed under /usr/local
so they shadow distribution files without conflicting with libreoffice-core:

* /usr/local/bin/libreoffice wraps /usr/bin/libreoffice and forces the GTK3 VCL
  plugin onto X11/XWayland (SAL_USE_VCLPLUGIN=gtk3, GDK_BACKEND=x11,
  WAYLAND_DISPLAY emptied) with GTK_THEME=Adwaita. The adw-gtk3/dank overrides
  make GTK menus taller than small screens so their bottoms get clipped;
  plain Adwaita menus fit. Plasma users should use libreoffice-patch instead.
* /usr/local/share/applications/libreoffice-startcenter.desktop re-enables the
  Start Center entry (NoDisplay=false) and launches the wrapper above.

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
* Tue Dec 01 2026 anifyuli <anifyuli007@outlook.co.id> - 1.0.0-3
- Pin GTK_THEME=Adwaita: adw-gtk3/dank overrides make GTK menus taller than
  768p screens and get clipped at the bottom

* Tue Dec 01 2026 anifyuli <anifyuli007@outlook.co.id> - 1.0.0-2
- Switch GTK3 wrapper from native Wayland to X11/XWayland: native Wayland GTK
  menus are clipped at the bottom on small screens

* Sat Nov 28 2026 anifyuli <anifyuli007@outlook.co.id> - 1.0.0-1
- Initial GTK/non-KDE variant: native Wayland GTK3 wrapper
