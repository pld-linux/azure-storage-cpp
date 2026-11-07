Summary:	Azure Storage Client Library for C++ (deprecated)
Summary(pl.UTF-8):	Biblioteka Azure Storage Client dla C++ (przestarzała)
Name:		azure-storage-cpp
Version:	7.5.0
Release:	2
License:	Apache v2.0
Group:		Libraries
#Source0Download: https://github.com/Azure/azure-storage-cpp/releases
Source0:	https://github.com/Azure/azure-storage-cpp/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	fed50779b589f2da29d62c533a29c474
Patch0:		%{name}-boost.patch
URL:		https://github.com/Azure/azure-storage-cpp
# log log_setup random system thread locale regex filesystem chrono date_time
BuildRequires:	boost-devel >= 1.66
BuildRequires:	cmake >= 2.6
BuildRequires:	cpprestsdk-devel >= 2.9
BuildRequires:	libstdc++-devel >= 6:4.7
BuildRequires:	libuuid-devel
BuildRequires:	libxml2-devel >= 2.0
BuildRequires:	openssl-devel >= 1.0.0
BuildRequires:	pkgconfig
BuildRequires:	rpmbuild(macros) >= 1.605
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The Azure Storage Client Library for C++ allows you to build
applications against Microsoft Azure Storage.

Note: this library is deprecated and no longer developed, users should
move to azure-sdk-cpp.

%description -l pl.UTF-8
Biblioteka Azure Storage Client dla C++ pozwala budować aplikacje
wykorzystujące Microsoft Azure Storage.

Uwaga: ta biblioteka jest przestarzała i nie jest już rozwijana,
użytkownicy powinni się przenieść na azure-sdk-cpp.

%package devel
Summary:	Header files for Azure Storage C++ library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki Azure Storage C++
Group:		Development/Libraries
Requires:	%{name} = %{version}-%{release}
Requires:	boost-devel >= 1.66
Requires:	cpprestsdk-devel >= 2.9
Requires:	libstdc++-devel >= 6:4.7
Requires:	libuuid-devel
Requires:	libxml2-devel >= 2.0
Requires:	openssl-devel >= 1.0.0

%description devel
Header files for Azure Storage C++ library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki Azure Storage C++.

%prep
%setup -q
%patch -P0 -p1

%{__mv} "documentation/Microsoft Azure Storage Client Library for C++ 2.0.0.md" documentation/Microsoft_Azure_Storage_Client_Library_for_C++_2.0.0.md

%build
install -d build
cd build
%cmake ../Microsoft.WindowsAzure.Storage

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -C build install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc BreakingChanges.txt Changelog.txt README.md
%{_libdir}/libazurestorage.so.*.*
%ghost %{_libdir}/libazurestorage.so.7

%files devel
%defattr(644,root,root,755)
%doc documentation/Microsoft_Azure_Storage_Client_Library_for_C++_2.0.0.md
%{_libdir}/libazurestorage.so
%{_includedir}/was
%{_includedir}/wascore
