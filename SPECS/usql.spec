%define debug_package %{nil}

%global gh_user xo

Name:           usql
Version:        0.22.2
Release:        1%{?dist}
Summary:        Universal command-line interface for SQL databases
Group:          Applications/System
License:        MIT
URL:            https://github.com/%{gh_user}/%{name}
Source:         https://github.com/%{gh_user}/%{name}/archive/v%{version}.tar.gz

# duckdb's prebuilt static libs need a newer libstdc++ than el8's gcc 8
%if 0%{?rhel} == 8
BuildRequires:  gcc-toolset-13-gcc-c++
%endif

%description
usql is a universal command-line interface for PostgreSQL, MySQL, Oracle
Database, SQLite3, Microsoft SQL Server, and many other databases including
NoSQL and non-relational databases!

%prep
%setup -q -n %{name}-%{version}

%build
%if 0%{?rhel} == 8
source /opt/rh/gcc-toolset-13/enable
%endif
CGO_ENABLED=on GO111MODULE=on go build -tags 'linux most sqlite_app_armor sqlite_fts5 sqlite_introspect sqlite_json1 sqlite_stat4 sqlite_userauth sqlite_vtable sqlite_icu no_adodb' -o %{_builddir}/bin/%{name}

%install
install -Dm0755 %{_builddir}/bin/%{name} %{buildroot}%{_bindir}/%{name}

%files
%{_bindir}/%{name}

%changelog
* Mon Dec 28 2026 Jamie Curnow <jc@jc21.com> 0.22.2-1
- https://github.com/xo/usql/releases/tag/v0.22.2

* Sun Dec 27 2026 Jamie Curnow <jc@jc21.com> 0.22.1-1
- https://github.com/xo/usql/releases/tag/v0.22.1

* Wed Sep 23 2026 Jamie Curnow <jc@jc21.com> 0.21.6-1
- https://github.com/xo/usql/releases/tag/v0.21.6

* Mon Sep 14 2026 Jamie Curnow <jc@jc21.com> 0.21.5-1
- https://github.com/xo/usql/releases/tag/v0.21.5

* Fri Apr 24 2026 Jamie Curnow <jc@jc21.com> 0.21.4-1
- https://github.com/xo/usql/releases/tag/v0.21.4

* Thu Mar 26 2026 Jamie Curnow <jc@jc21.com> 0.21.3-1
- https://github.com/xo/usql/releases/tag/v0.21.3

* Wed Mar 4 2026 Jamie Curnow <jc@jc21.com> 0.21.1-1
- https://github.com/xo/usql/releases/tag/v0.21.1

* Wed Mar 4 2026 Jamie Curnow <jc@jc21.com> 0.21.0-1
- https://github.com/xo/usql/releases/tag/v0.21.0

* Mon Jan 12 2026 Jamie Curnow <jc@jc21.com> 0.20.8-1
- https://github.com/xo/usql/releases/tag/v0.20.8

* Thu Jan 8 2026 Jamie Curnow <jc@jc21.com> 0.20.2-1
- https://github.com/xo/usql/releases/tag/v0.20.2

* Mon Dec 22 2025 Jamie Curnow <jc@jc21.com> 0.20.0-1
- https://github.com/xo/usql/releases/tag/v0.20.0

* Wed Oct 1 2025 Jamie Curnow <jc@jc21.com> 0.19.26-1
- https://github.com/xo/usql/releases/tag/v0.19.26

* Mon Jul 21 2025 Jamie Curnow <jc@jc21.com> 0.19.25-1
- https://github.com/xo/usql/releases/tag/v0.19.25

* Tue May 20 2025 Jamie Curnow <jc@jc21.com> 0.19.24-1
- https://github.com/xo/usql/releases/tag/v0.19.24

* Sat May 10 2025 Jamie Curnow <jc@jc21.com> 0.19.23-1
- https://github.com/xo/usql/releases/tag/v0.19.23

* Mon Apr 7 2025 Jamie Curnow <jc@jc21.com> 0.19.21-1
- https://github.com/xo/usql/releases/tag/v0.19.21

* Wed Mar 5 2025 Jamie Curnow <jc@jc21.com> 0.19.19-1
- https://github.com/xo/usql/releases/tag/v0.19.19

* Tue Mar 4 2025 Jamie Curnow <jc@jc21.com> 0.19.18-1
- https://github.com/xo/usql/releases/tag/v0.19.18

* Sat Feb 22 2025 Jamie Curnow <jc@jc21.com> 0.19.17-1
- https://github.com/xo/usql/releases/tag/v0.19.17

* Tue Jan 14 2025 Jamie Curnow <jc@jc21.com> 0.19.16-1
- https://github.com/xo/usql/releases/tag/v0.19.16

* Mon Dec 9 2024 Jamie Curnow <jc@jc21.com> 0.19.14-1
- https://github.com/xo/usql/releases/tag/v0.19.14

* Fri Oct 25 2024 Jamie Curnow <jc@jc21.com> 0.19.12-1
- https://github.com/xo/usql/releases/tag/v0.19.12

* Tue Oct 22 2024 Jamie Curnow <jc@jc21.com> 0.19.4-1
- https://github.com/xo/usql/releases/tag/v0.19.4

* Tue Jun 25 2024 Jamie Curnow <jc@jc21.com> 0.19.3-1
- https://github.com/xo/usql/releases/tag/v0.19.3

* Wed May 22 2024 Jamie Curnow <jc@jc21.com> 0.19.1-1
- https://github.com/xo/usql/releases/tag/v0.19.1

* Thu Jan 4 2024 Jamie Curnow <jc@jc21.com> 0.17.4-1
- https://github.com/xo/usql/releases/tag/v0.17.4

* Thu Aug 17 2023 Jamie Curnow <jc@jc21.com> 0.15.0-1
- https://github.com/xo/usql/releases/tag/v0.15.0

* Wed Jul 19 2023 Jamie Curnow <jc@jc21.com> 0.14.12-1
- https://github.com/xo/usql/releases/tag/v0.14.12

* Tue Jul 4 2023 Jamie Curnow <jc@jc21.com> 0.14.10-1
- https://github.com/xo/usql/releases/tag/v0.14.10

* Tue Jun 6 2023 Jamie Curnow <jc@jc21.com> 0.14.8-1
- https://github.com/xo/usql/releases/tag/v0.14.8

* Thu Mar 9 2023 Jamie Curnow <jc@jc21.com> 0.13.10-1
- https://github.com/xo/usql/releases/tag/v0.13.10

* Fri Feb 3 2023 Jamie Curnow <jc@jc21.com> 0.13.8-1
- https://github.com/xo/usql/releases/tag/v0.13.8

* Thu Jan 5 2023 Jamie Curnow <jc@jc21.com> 0.13.5-1
- https://github.com/xo/usql/releases/tag/v0.13.5

* Tue Jan 3 2023 Jamie Curnow <jc@jc21.com> 0.13.4-1
- https://github.com/xo/usql/releases/tag/v0.13.4

* Mon Nov 14 2022 Jamie Curnow <jc@jc21.com> 0.13.1-1
- https://github.com/xo/usql/releases/tag/v0.13.1

* Mon Sep 12 2022 Jamie Curnow <jc@jc21.com> 0.12.13-1
- https://github.com/xo/usql/releases/tag/v0.12.13

* Thu Aug 4 2022 Jamie Curnow <jc@jc21.com> 0.11.12-1
- https://github.com/xo/usql/releases/tag/v0.11.12

* Wed Aug 3 2022 Jamie Curnow <jc@jc21.com> 0.11.1-1
- https://github.com/xo/usql/releases/tag/v0.11.1

* Tue Aug 31 2021 Jamie Curnow <jc@jc21.com> 0.9.4-1
- https://github.com/xo/usql/releases/tag/v0.9.4

* Mon Aug 23 2021 Jamie Curnow <jc@jc21.com> 0.9.3-1
- https://github.com/xo/usql/releases/tag/v0.9.3

* Thu Jul 8 2021 Jamie Curnow <jc@jc21.com> 0.9.2-1
- https://github.com/xo/usql/releases/tag/v0.9.2

