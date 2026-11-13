Summary: Implementation of CDMA
Name: libcdma
Version: 1.0.4
Release: 4%{?dist}
License: MIT
%global major_version 1

Source0: %{name}-%{version}.tar.gz
Patch1: 0001-ub-libcdma-cdma-debug-ability-enhance.patch
Patch2: 0002-ub-libcdma-fix-cdma-code-format-issue.patch
Patch3: 0003-ub-libcdma-improve-README-documentation.patch
Patch4: 0004-ub-libcdma-fix-some-code-errors-detected-by-AI-in-th.patch
Patch5: 0005-ub-libcdma-Code-log-specifications.patch

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  libummu-devel
Requires: libummu
ExclusiveArch: aarch64

%description
This implementation provides CDMA sending and reception.

%package devel
Summary:  Implementation of CDMA(UB) - Tools and header files for developers
Requires: %{name} = %{version}-%{release}

%description devel
This package is required to develop alternate clients for cdma.

The libCDMA driver program is designed to implement the following two
functionalities:

1. Memory verbs, which are one-sided operations including read, write,
and atomic operations.

2. Event verbs, which involve
registering callback functions with the kernel-mode CDMA for post-processing
asynchronous events.

%prep
%autosetup -p1 -n %{name}-%{version}

%build
rm -rf build
cmake -S . -B build \
      -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_INSTALL_LIBDIR=lib64 \
      -DCMAKE_C_FLAGS="%{optflags}" \
      -DCMAKE_CXX_FLAGS="%{optflags}" \
      -DPROJECT_VERSION=%{version} \
      -DLIB_SOVERSION=%{major_version}

cmake --build build

%install
mkdir -p %{buildroot}%{_docdir}/ub/%{name}/
cp -a doc/* %{buildroot}%{_docdir}/ub/%{name}/
install -m 644 README.md %{buildroot}%{_docdir}/ub/%{name}/

cmake --install build --prefix=%{buildroot}/usr

%files
%{_libdir}/libcdma.so.*

%files devel
%{_includedir}/cdma_u_lib.h
%{_includedir}/cdma_abi.h
%{_libdir}/libcdma.so
%doc %{_docdir}/ub/%{name}/*

%changelog
* Fri Nov 13 2026 Zhou Haoran <zhouhaoran30@huawei.com> - 1.0.4-4
- [Type] sync
- [DESC] synchronize version to opencloudos repository

* Wed Jul 15 2026 qiushengming <846759657@qq.com> - 1.0.4-3
- [Type] sync
- [DESC] Package init
