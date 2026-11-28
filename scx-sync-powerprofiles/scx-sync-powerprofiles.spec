%global debug_package %{nil}
%{?systemd_requires}

Name:           scx-sync-powerprofiles
Version:        1.0.0
Release:        1%{?dist}
Summary:        Sync PowerProfiles active profile to scx_loader scheduler mode
License:        MIT
URL:            https://github.com/anifyuli/scx-sync-powerprofiles
Source0:        scx-sync-powerprofiles-monitor
Source1:        scx-sync-powerprofiles.service
Source2:        LICENSE
BuildArch:      noarch
BuildRequires:  systemd-rpm-macros
Requires:       bash
Requires:       systemd
Requires:       dbus-tools
Requires:       scx-tools
Requires:       tuned-ppd

%description
Userspace helper that keeps the scx_loader scheduler mode in sync with the
desktop PowerProfiles (tuned-ppd) active profile. It watches the
org.freedesktop.UPower.PowerProfiles ActiveProfile property over D-Bus and
switches the running sched_ext scheduler via scxctl, without restarting
scx_loader.

%prep

%build

%install
install -d %{buildroot}%{_bindir}
install -d %{buildroot}%{_unitdir}
install -d %{buildroot}%{_licensedir}/%{name}
install -m 0755 %{SOURCE0} %{buildroot}%{_bindir}/scx-sync-powerprofiles-monitor
install -m 0644 %{SOURCE1} %{buildroot}%{_unitdir}/scx-sync-powerprofiles.service
install -m 0644 %{SOURCE2} %{buildroot}%{_licensedir}/%{name}/LICENSE

%post
%systemd_post scx-sync-powerprofiles.service

%preun
%systemd_preun scx-sync-powerprofiles.service

%postun
%systemd_postun_with_restart scx-sync-powerprofiles.service

%files
%license %{_licensedir}/%{name}/LICENSE
%{_bindir}/scx-sync-powerprofiles-monitor
%{_unitdir}/scx-sync-powerprofiles.service

%changelog
* Mon Nov 09 2026 anifyuli <anifyuli007@outlook.co.id> - 1.0.0-1
- Initial package
