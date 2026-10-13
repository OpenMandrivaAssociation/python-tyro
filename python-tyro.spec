Name:		python-tyro
Version:	1.0.16
Release:	1
Summary:	CLI interfaces and configuration objects from Python types
License:	MIT
Group:		Development/Python
URL:		https://github.com/brentyi/tyro
Source0:	https://files.pythonhosted.org/packages/source/t/tyro/tyro-%{version}.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python3)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(hatchling)
BuildRequires:	python%{pyver}dist(wheel)
Requires:	python%{pyver}dist(typeguard)
Requires:	python%{pyver}dist(docstring-parser)
Requires:	python%{pyver}dist(typing-extensions)

%description
Generate command-line interfaces and configuration objects from type
annotations. Used by Unsloth for its CLI.

%files
%doc README.md
%license LICENSE
%{py_sitedir}/tyro
%{py_sitedir}/tyro-*.*-info
