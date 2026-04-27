Name:           perl-JSON
Version:        4.10
Release:        1%{?dist}
Summary:        The perl-JSON package provides a module for working with JSON data in Perl
Summary(ru):    perl-JSON — модуль для работы с данными в формате JSON на языке Perl
License:        Artistic-1.0 AND GPL-1.0-or-later
URL:            https://metacpan.org/pod/JSON
BuildArch:      noarch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        https://cpan.metacpan.org/authors/id/I/IS/ISHIGAKI/JSON-%{version}.tar.gz

BuildRequires:  perl >= 5.28.0
Requires:       perl >= 5.28.0

Provides:       perl(JSON::backportPP::Boolean)

%description
JSON is a Perl module for encoding and decoding data in JSON format. It provides a convenient API
for working with JSON in Perl applications.

%description -l ru
JSON — Perl-модуль для кодирования и декодирования данных в формате JSON. Предоставляет удобный
интерфейс для работы с JSON в Perl-приложениях.

%prep
%autosetup -n JSON-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1 \
    OPTIMIZE="%{optflags}"
%make_build

%install
make pure_install %{?_smp_mflags} DESTDIR=%{buildroot}

# RU: Для Perl-пакетов не упаковываем служебные файлы perllocal.pod и .packlist.
# EN: For Perl packages, do not ship perllocal.pod and .packlist helper files.
find %{buildroot} -name perllocal.pod -delete
find %{buildroot} -name .packlist -delete

# RU: Тесты отключены: в исходном spec использовалась установка зависимостей через cpan (требует сети).
# EN: Tests are disabled: the original spec installed test deps via cpan (requires network access).

%files
%defattr(-,root,root,-)
%{perl_vendorlib}/*
%{perl_vendorarch}/*
%{_mandir}/man3/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 4.10-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
