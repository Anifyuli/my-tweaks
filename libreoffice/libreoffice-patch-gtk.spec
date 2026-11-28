%global debug_package %{nil}

Name:           libreoffice-patch-gtk
Version:        1.0.0
Release:        1%{?dist}
Summary:        LibreOffice non-KDE GTK tweak: native Wayland wrapper and visible Start Center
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

* /usr/local/bin/libreoffice wraps /usr/bin/libreoffice and forces native Wayland
  with the GTK3 VCL plugin (SAL_USE_VCLPLUGIN=gtk3, GDK_BACKEND=wayland).
  Under xwayland-satellite, long GTK menus are mispositioned and lose their
  scroll arrows at 768p; native Wayland keeps them scrollable to the bottom.
  Plasma users should use libreoffice-patch instead.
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
* Sat Nov 28 2026 anifyuli <anifyuli007@outlook.co.id> - 1.0.0-1
- Initial GTK/non-KDE variant: native Wayland GTK3 wrapper
