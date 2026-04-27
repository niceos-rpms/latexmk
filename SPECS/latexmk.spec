Name:           latexmk
Version:        4.87
Release:        1%{?dist}
Summary:        A make-like utility for LaTeX files
Summary(ru):    Утилита наподобие make для файлов LaTeX

License:        GPL-2.0-or-later
URL:            https://www.cantab.net/users/johncollins/latexmk/

%global upstreamver %{lua:print((rpm.expand("%{version}")):gsub("%.",""))}
Source0:        https://mirrors.ctan.org/support/latexmk.zip
Source1:        latexmkrc
Source2:        latexmk-README.fedora

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  perl
BuildRequires:  unzip

Requires:       perl
# Requires:       tex-latex-bin

%description
Latexmk is a Perl script for running LaTeX the correct number of times to
resolve cross references and related tasks. It also runs auxiliary programs
(bibtex, makeindex, dvips, and/or a previewer as requested). It can start a
previewer and rerun LaTeX when source files change, keeping the preview up
to date. The script runs on UNIX and MS-WINDOWS.

Before using a previewer, read README.niceos.

%description -l ru
Latexmk — это Perl-скрипт, который запускает LaTeX нужное число раз для
разрешения перекрёстных ссылок и других задач. Также он запускает
вспомогательные программы (bibtex, makeindex, dvips и/или просмотрщик по
запросу). Поддерживает запуск просмотрщика и автоматический перезапуск LaTeX
при изменении исходников, чтобы отображение оставалось актуальным. Скрипт
работает в UNIX и MS-WINDOWS.

Перед использованием просмотрщика прочитайте README.niceos.

%prep
%autosetup -n %{name}

# RU: Убираем CRLF, иначе ядро пытается запустить /usr/bin/perl\r и получает "bad interpreter".
# EN: Strip CRLF to avoid "/usr/bin/perl\r: bad interpreter" on execution.
perl -pi -e 's/\r$//' latexmk.pl

# RU: Приводим shebang к startperl, чтобы генераторы зависимостей корректно видели Perl.
# EN: Normalize shebang to startperl so dependency generators detect Perl properly.
perl -MConfig -pi -e 'if ($. == 1) { s|^#!.*$|$Config{startperl} -w| }' latexmk.pl

# RU: Документация для НАЙС.ОС.
# EN: NiceOS-specific documentation.
cp -p %{SOURCE2} README.niceos

# RU: Удаляем Windows-скрипты из документации.
# EN: Drop Windows batch scripts from documentation.
rm -f extra-scripts/*.bat

%build
# RU: Сборка не требуется.
# EN: No build step required.

%install
install -D -m 0755 latexmk.pl %{buildroot}%{_bindir}/latexmk
install -D -m 0644 latexmk.1 %{buildroot}%{_mandir}/man1/latexmk.1
install -D -m 0644 %{SOURCE1} %{buildroot}%{_sysconfdir}/latexmkrc


%files
%license COPYING
%config(noreplace) %{_sysconfdir}/latexmkrc
%doc CHANGES README README.niceos extra-scripts example_rcfiles
%doc latexmk.pdf
%{_bindir}/latexmk
%{_mandir}/man1/latexmk.1*

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 4.87-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
