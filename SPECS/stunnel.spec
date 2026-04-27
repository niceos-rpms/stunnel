Name:           stunnel
Version:        5.74
Release:        1%{?dist}
Summary:        Program for creating secure SSL/TLS connections
Summary(ru):    Программа для создания защищённых соединений SSL/TLS

License:        GPL-2.0-or-later
URL:            https://www.stunnel.org
Source0:        https://www.stunnel.org/downloads/archive/5.x/stunnel-%{version}.tar.gz
Source1:        stunnel.sysusers.conf

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  openssl-devel

%if 0%{?with_check}
BuildRequires:  python3-cryptography
BuildRequires:  python3-devel
%endif

Requires:       libnsl
Requires:       openssl-libs
Requires:       perl

%description
stunnel is a proxy designed to add SSL/TLS encryption to existing, unencrypted
network services. It can wrap client or server connections and is commonly used
to secure protocols such as HTTP, SMTP, POP3, IMAP, and other TCP-based services.

%description -l ru
stunnel — прокси-программа, добавляющая шифрование SSL/TLS к существующим
незащищённым сетевым приложениям. Она действует как прокси, шифруя трафик между
клиентом и сервером, и часто используется для защиты протоколов HTTP, SMTP, POP3,
IMAP и других сервисов поверх TCP.

%prep
%autosetup -p1

%build
%configure
%make_build

%install
%make_install

install -d %{buildroot}%{_sysusersdir}
install -p -D -m 0644 %{SOURCE1} %{buildroot}%{_sysusersdir}/%{name}.sysusers.conf

%check
%make_build check

%files
%config(noreplace) %{_sysconfdir}/%{name}/%{name}.conf-sample
%{_bindir}/%{name}
%{_bindir}/stunnel3
%{_libdir}/%{name}/libstunnel.so
%doc %{_docdir}/%{name}
%{_mandir}/man8/%{name}*
%{_sysusersdir}/%{name}.sysusers.conf

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 5.74-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
