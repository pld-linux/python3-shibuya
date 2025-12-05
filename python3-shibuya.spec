Summary:	A clean, responsive, and customizable Sphinx documentation theme with light/dark mode
Summary(pl.UTF-8):	Czysty, responsywny i konfigurowalny motyw dokumentacji Sphinksa z trybem jasnym i ciemnym
Name:		python3-shibuya
Version:	2025.11.10
Release:	1
License:	BSD
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/shibuya/
Source0:	https://files.pythonhosted.org/packages/source/s/shibuya/shibuya-%{version}.tar.gz
# Source0-md5:	a19a8e3db3766b699e4282c63faaf79d
URL:		https://pypi.org/project/shibuya/
BuildRequires:	python3-modules >= 1:3.10
BuildRequires:	python3-setuptools
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
Requires:	python3-modules >= 1:3.10
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Shibuya, a beautiful, modern, and responsive theme for Sphinx
documentation generator, with great supports for Jupyter extensions.

%description -l pl.UTF-8
Shibuya to ładny, nowoczesny i responsywny motyw dla generatora
dokumentacji Sphinx, z dobrą obsługą rozszerzeń Jupytera.

%prep
%setup -q -n shibuya-%{version}

%build
%py3_build

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE README.md
%dir %{py3_sitescriptdir}/shibuya
%{py3_sitescriptdir}/shibuya/*.py
%{py3_sitescriptdir}/shibuya/__pycache__
%dir %{py3_sitescriptdir}/shibuya/locale
%lang(de) %{py3_sitescriptdir}/shibuya/locale/de
%lang(es) %{py3_sitescriptdir}/shibuya/locale/es
%lang(fr) %{py3_sitescriptdir}/shibuya/locale/fr
%lang(ja) %{py3_sitescriptdir}/shibuya/locale/ja
%lang(ko) %{py3_sitescriptdir}/shibuya/locale/ko
%lang(pt) %{py3_sitescriptdir}/shibuya/locale/pt
%lang(pt_BR) %{py3_sitescriptdir}/shibuya/locale/pt_BR
%lang(zh_CN) %{py3_sitescriptdir}/shibuya/locale/zh
%lang(zh_TW) %{py3_sitescriptdir}/shibuya/locale/zh_TW
%{py3_sitescriptdir}/shibuya/theme
%{py3_sitescriptdir}/shibuya-%{version}-py*.egg-info
