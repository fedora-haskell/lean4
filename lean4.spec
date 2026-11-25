# Empty file debugsourcefiles.list
%global debug_package %{nil}

#%%global rcrel rc1

%bcond tests 0
%bcond stage2 0
# mimalloc builds via git
# https://github.com/leanprover/lean4/issues/11777
# https://github.com/leanprover/lean4/issues/15741
%bcond mimalloc 1

Name:           lean4
Version:        4.36.0
Release:        1%{?rcrel:.%rcrel}%{?dist}
Summary:        Functional programming language and theorem prover

License:        Apache-2.0
URL:            https://lean-lang.org/
Source0:        https://github.com/leanprover/lean4/archive/v%{version}%{?rcrel:-%rcrel}/%{name}-%{version}%{?rcrel:-%rcrel}.tar.gz
BuildRequires:  cadical
%if %{with mimalloc}
BuildRequires:  git-core
%endif
%if %{with stage2}
BuildRequires:  ccache
%endif
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  gmp-devel
BuildRequires:  libuv-devel
BuildRequires:  openssl-devel
ExcludeArch:    s390x %{ix86}
Provides:       %{name}-static = %{version}-%{release}
Requires:       gmp-devel
Requires:       libstdc++-devel
Requires:       libuv-devel

%description
Lean is a functional programming language that makes it easy to write
correct and maintainable code. You can also use Lean as an interactive
theorem prover. Lean programming primarily involves defining types and
functions. This allows your focus to remain on the problem domain and
manipulating its data, rather than the details of programming.


%prep
%setup -q -n %{name}-%{version}%{?rcrel:-%rcrel}


%build
%if 0%{?fedora} >= 44
# https://github.com/leanprover/lean4/issues/12575
%global _cmake_generator "Unix Makefiles"
%endif
%cmake \
  -DLEAN_BUILD_TYPE="RELEASE" \
  -DUSE_GITHASH=OFF \
  -DLEAN_INSTALL_PREFIX=%{buildroot} \
  -DINSTALL_CADICAL=OFF \
%if %{without mimalloc}
  -DUSE_MIMALLOC=OFF
%else
%nil
%endif
%cmake_build
%if %{with stage2}
# failing
make -C redhat-linux-build stage2
%endif


%install
# cmake_install does not do anything
%if %{with stage2}
make -C redhat-linux-build/stage2 install
%else
make -C redhat-linux-build/stage1 install
%endif

%define lean lean4
%global leandir %{_libdir}/%{lean}
mkdir -p %{buildroot}%{_libdir}
rm -f %{buildroot}/lean-%{version}-linux/LICENSE*
mv %{buildroot}/lean-%{version}-linux %{buildroot}%{leandir}

strip %{buildroot}%{leandir}/bin/{lake,lean,leanc}
chmod a+x %{buildroot}%{leandir}/lib/lean/lib*shared*.so
strip %{buildroot}%{leandir}/lib/lean/lib*shared*.so

mkdir -p %{buildroot}%{_bindir}
(
cd %{buildroot}%{_bindir}
ln -s ../%{_lib}/%{lean}/bin/* .
)


%check
%if %{with tests}
%ctest
%endif


%files
%license LICENSE
%doc CONTRIBUTING.md README.md RELEASES.md
%{_bindir}/lake
%{_bindir}/lean
%{_bindir}/leanc
%{_bindir}/leanchecker
%{_bindir}/leanexport
%{_bindir}/leanir
%{_bindir}/leanmake
%{_bindir}/leantar
%dir %{leandir}
%{leandir}/bin
%dir %{leandir}/include
%{leandir}/include/lean
%dir %{leandir}/lib
%{leandir}/lib/lean
%dir %{leandir}/share
%{leandir}/share/lean
%dir %{leandir}/src
%{leandir}/src/lean


%changelog
* Wed Nov 25 2026 Jens Petersen <petersen@redhat.com> - 4.36.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.36.0/

* Fri Oct 16 2026 Jens-Ulrik Petersen <petersen@redhat.com> - 4.35.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.35.0/

* Wed Sep 16 2026 Jens Petersen <petersen@redhat.com> - 4.34.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.34.0/

* Thu Sep 10 2026 Jens Petersen <petersen@redhat.com> - 4.33.1-1
- https://lean-lang.org/doc/reference/latest/releases/v4.33.1/

* Tue Aug 11 2026 Jens Petersen <petersen@redhat.com> - 4.33.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.33.0/

* Sun Aug 02 2026 Jens Petersen <petersen@redhat.com> - 4.32.2-1
- https://lean-lang.org/doc/reference/latest/releases/v4.32.2/

* Sun Jun 14 2026 Jens Petersen <petersen@redhat.com> - 4.30.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.30.0

* Fri May 08 2026 Jens Petersen <petersen@redhat.com> - 4.29.1-1
- https://lean-lang.org/doc/reference/latest/releases/v4.29.1

* Sat Mar 28 2026 Jens Petersen <petersen@redhat.com> - 4.29.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.29.0

* Thu Feb 19 2026 Jens Petersen <petersen@redhat.com> - 4.28.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.28.0

* Sat Jan 24 2026 Jens Petersen <petersen@redhat.com> - 4.27.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.27.0

* Thu Dec 18 2025 Jens Petersen <petersen@redhat.com> - 4.26.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.26.0/

* Mon Dec 01 2025 Jens Petersen <petersen@redhat.com> - 4.25.2-1
- update to 4.25.2

* Fri Nov 21 2025 Jens Petersen <petersen@redhat.com> - 4.25.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.25.0/

* Tue Oct 21 2025 Jens Petersen <petersen@redhat.com> - 4.24.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.24.0/

* Wed Sep 17 2025 Jens Petersen <petersen@redhat.com> - 4.23.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.23.0/

* Thu Aug 14 2025 Jens Petersen <petersen@redhat.com> - 4.22.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.22.0/

* Mon Jun 30 2025 Jens Petersen <petersen@redhat.com> - 4.21.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.21.0/

* Thu Jun 12 2025 Jens Petersen <petersen@redhat.com> - 4.20.0-4
- require libstdc++-devel instead of gcc-c++
- fixup liblean_shared_1.so permissions (needed for c9s) - thanks @salimma

* Thu Jun 12 2025 Jens Petersen <petersen@redhat.com> - 4.20.0-3
- requires for c++, gmp, and uv

* Wed Jun 04 2025 Jens Petersen <petersen@redhat.com> - 4.20.0-2
- update to 4.20.1

* Tue Jun 03 2025 Jens Petersen <petersen@redhat.com> - 4.20.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.20.0/

* Sat May 03 2025 Jens Petersen <petersen@redhat.com> - 4.19.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.19.0/

* Wed Apr 02 2025 Jens Petersen <petersen@redhat.com> - 4.18.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.18.0/

* Wed Mar 05 2025 Jens Petersen <petersen@redhat.com> - 4.17.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.17.0/

* Mon Feb  3 2025 Jens Petersen <petersen@redhat.com> - 4.16.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.16.0/

* Wed Jan  8 2025 Jens Petersen <petersen@redhat.com> - 4.15.0-1
- https://lean-lang.org/doc/reference/latest/releases/v4.15.0/

* Mon Dec  2 2024 Jens Petersen <petersen@redhat.com> - 4.14.0-1
- https://github.com/leanprover/lean4/releases/tag/v4.14.0
- https://lean-lang.org/blog/2024-12-9-lean-4140/

* Sat Nov 23 2024 Jens Petersen <petersen@redhat.com> - 4.13.0-4
- use sed to override GMP_LIBRARIES and LIBUV_LIBRARIES with pkgconf --libs

* Fri Nov 22 2024 Jens Petersen <petersen@redhat.com> - 4.13.0-3
- override cmake LIBUV_LIBRARIES with pkgconf --libs

* Sun Nov  3 2024 Jens Petersen <petersen@redhat.com> - 4.13.0-1
- https://github.com/leanprover/lean4/releases/tag/v4.13.0

* Sun Nov  3 2024 Jens Petersen <petersen@redhat.com> - 4.12.0-1
- https://github.com/leanprover/lean4/releases/tag/v4.12.0

* Thu Oct  3 2024 Jens Petersen <petersen@redhat.com> - 4.11.0-1
- https://github.com/leanprover/lean4/releases/tag/v4.11.0

* Thu Aug  1 2024 Jens Petersen <petersen@redhat.com> - 4.10.0-1
- https://github.com/leanprover/lean4/releases/tag/v4.10.0
- add some macros to handle minor point releases

* Fri Jul 12 2024 Jens Petersen <petersen@redhat.com> - 4.9.0-2
- https://github.com/leanprover/lean4/releases/tag/v4.9.1

* Wed Jul  3 2024 Jens Petersen <petersen@redhat.com> - 4.9.0-1
- https://lean-lang.org/blog/2024-7-1-lean-490/
- https://github.com/leanprover/lean4/releases/tag/v4.9.0

* Thu Jun  6 2024 Jens Petersen <petersen@redhat.com> - 4.8.0-1
- https://lean-lang.org/blog/2024-6-1-lean-480/
- https://github.com/leanprover/lean4/releases/tag/v4.8.0

* Fri May 17 2024 Jens Petersen <petersen@redhat.com> - 4.7.0-4
- link with -lgmp instead of libgmp.so file

* Thu May  2 2024 Jens Petersen <petersen@redhat.com> - 4.7.0-3
- install under libdir/lean4 for now with symlinks to bindir

* Tue Apr 30 2024 Jens Petersen <petersen@redhat.com> - 4.7.0-2
- strip bin and lib*.so files

* Mon Apr 29 2024 Jens Petersen <petersen@redhat.com> - 4.7.0-1
- https://github.com/leanprover/lean4/releases/tag/v4.7.0
- https://lean-lang.org/blog/2024-4-4-lean-470/

* Tue Dec 12 2023 Jens Petersen <petersen@redhat.com> - 4.3.0.-1
- initial packaging
