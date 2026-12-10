Summary:	TV player
Name:		freetuxtv
Version:	0.6.6
Release:	4
License:	GPLv2+
Group:		Video
Url:		https://github.com/freetuxtv/freetuxtv
Source0:	http://freetuxtv.googlecode.com/files/%{name}-%{version}.tar.gz
Source1:	freetuxtv-ru.po
Source2:	freetuxtv-ru.gmo
Patch0:         freetuxtv-0.6.6-fbsd-gtk2-fix.patch
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	slibtool
BuildRequires:	make
BuildRequires:	intltool
BuildRequires:	gettext-devel
BuildRequires:	pkgconfig(dbus-glib-1)
BuildRequires:	pkgconfig(gtk+-2.0)
BuildRequires:	pkgconfig(glib-2.0)
BuildRequires:	pkgconfig(libcurl)
BuildRequires:	pkgconfig(libnotify)
BuildRequires:	pkgconfig(libvlc)
BuildRequires:	pkgconfig(sqlite3)
Requires:	vlc

%description
freetuxtv is a player for Television on Internet with french Free
or SFR (ex-Neuf) Internet service providers, and a lot of WebTV in
French languages in the world (Canada, Switzerland, Belgium, etc...).

%files -f %{name}.lang
%doc NEWS AUTHORS COPYING README ChangeLog
%{_bindir}/%{name}
%{_datadir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_iconsdir}/hicolor/*/apps/*

#----------------------------------------------------------------------------

%prep
%setup -q
cp %{SOURCE1} po/ru.po
cp %{SOURCE2} po/ru.gmo
%autopatch -p1
# g_return_if_fail() is a bare return. This function returns a state.
sed -i '/GtkLibvlcState gtkstate = GTK_LIBVLC_STATE_NOTHING_SPECIAL;/,/g_return_if_fail(priv->initialized == TRUE);/ s/g_return_if_fail(priv->initialized == TRUE);/g_return_val_if_fail(priv->initialized == TRUE, gtkstate);/' \
	lib/libvlc-gtk/gtk-libvlc-media-player.c

%build
export CC=gcc
export CXX=g++
# GNU libtool macros plus slibtool's stub ltmain.sh never create the .la files.
export ACLOCAL_PATH=/usr/share/slibtool
autoreconf -fi
# configure.ac disables shared libraries, and the configure macro disables
# static ones. slibtool then sets its driver to false. Keep the static libs
# that the binary links in.
%configure2_5x --with-gtk=2.0 --enable-static --disable-shared
%make

%install
%makeinstall_std

%find_lang %{name}

rm -fr %{buildroot}%{_libdir}/*.a
rm -fr %{buildroot}%{_includedir}

