%global tl_name plain-grid
%global tl_revision 78986

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0
Release:	%{tl_revision}.1
Summary:	Four sets of macros for typesetting on a baseline grid
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/plain/contrib/plain-grid
License:	gpl3+
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/plain-grid.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/plain-grid.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package contains four sets of macros. The first handles straight
text on a grid and provides endnotes, the second helps to typeset
displayed equations and inline mathematics, the third adds insertion
support (including footnotes), and the fourth allows the use of vtops
and vboxes in paragraphs.

