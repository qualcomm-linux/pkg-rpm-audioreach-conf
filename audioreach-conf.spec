%global debug_package %{nil}
%global release_num 2

Name:           audioreach-conf
Version:        1.3.0
Release:        %{release_num}%{?dist}
Summary:        AudioReach configuration files
License:        BSD-3-Clause
URL:            https://github.com/AudioReach/audioreach-conf
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

ExclusiveArch:  aarch64

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  gcc
BuildRequires:  pkgconfig

%description
Provides vendor-, chipset-, and board-specific configuration data used by
AudioReach components, including topology and calibration key-value
definitions for audio use cases.

This build enables the Qualcomm (--with-qcom) configuration set, which
installs ACDB calibration data and card-definition XML files for the
following chipsets:
  qcm6490, qcs615, qcs8275, qcs8300, qcs9075, qcs9100, sm8750,
  GLYMUR, Kaanapali, MAHUA, X1E80100.

%prep
%autosetup -p1

%build
autoreconf -fi
%configure --with-qcom

%make_build

%install
%make_install
install -m 0644 qcom/qli/qcm6490/card-defs.xml %{buildroot}%{_sysconfdir}/card-defs.xml

find %{buildroot} -name '*.la' -delete

%files
%license LICENSE
# Header installed by qcom/Makefile.am (kvh2xml_include_HEADERS)
%{_includedir}/kvh2xml.h

# pkg-config files
%{_libdir}/pkgconfig/kvh2xml.pc
%{_libdir}/pkgconfig/config.pc

# ---- qcm6490 ----
%dir %{_sysconfdir}/acdbdata/QCS6490_RB3Gen2
%{_sysconfdir}/acdbdata/QCS6490_RB3Gen2/acdb_cal.acdb
%{_sysconfdir}/acdbdata/QCS6490_RB3Gen2/workspaceFileXml.qwsp
%dir %{_sysconfdir}/acdbdata/QCM6490_IDP
%{_sysconfdir}/acdbdata/QCM6490_IDP/acdb_cal.acdb
%{_sysconfdir}/acdbdata/QCM6490_IDP/workspaceFileXml.qwsp

# ---- qcs615 ----
%dir %{_sysconfdir}/acdbdata/TALOS_EVK
%{_sysconfdir}/acdbdata/TALOS_EVK/acdb_cal.acdb
%{_sysconfdir}/acdbdata/TALOS_EVK/workspaceFileXml.qwsp

# ---- qcs8275 ----
%dir %{_sysconfdir}/acdbdata/MONACO_EVK
%{_sysconfdir}/acdbdata/MONACO_EVK/acdb_cal.acdb
%{_sysconfdir}/acdbdata/MONACO_EVK/workspaceFileXml.qwsp

# ---- qcs8300 ----
%dir %{_sysconfdir}/acdbdata/qcs8300
%{_sysconfdir}/acdbdata/qcs8300/acdb_cal.acdb
%{_sysconfdir}/acdbdata/qcs8300/workspaceFileXml.qwsp

# ---- qcs9075 ----
%dir %{_sysconfdir}/acdbdata/LEMANS_EVK
%{_sysconfdir}/acdbdata/LEMANS_EVK/acdb_cal.acdb
%{_sysconfdir}/acdbdata/LEMANS_EVK/workspaceFileXml.qwsp

# ---- qcs9100 ----
%dir %{_sysconfdir}/acdbdata/qcs9100
%{_sysconfdir}/acdbdata/qcs9100/acdb_cal.acdb
%{_sysconfdir}/acdbdata/qcs9100/workspaceFileXml.qwsp

# ---- sm8750 ----
%dir %{_sysconfdir}/acdbdata/SM8750_MTP
%{_sysconfdir}/acdbdata/SM8750_MTP/acdb_cal.acdb
%{_sysconfdir}/acdbdata/SM8750_MTP/workspaceFileXml.qwsp

# ---- GLYMUR ----
%dir %{_sysconfdir}/acdbdata/GLYMUR
%{_sysconfdir}/acdbdata/GLYMUR/acdb_cal.acdb
%{_sysconfdir}/acdbdata/GLYMUR/workspaceFileXml.qwsp

# ---- Kaanapali ----
%dir %{_sysconfdir}/acdbdata/Kaanapali
%{_sysconfdir}/acdbdata/Kaanapali/acdb_cal.acdb
%{_sysconfdir}/acdbdata/Kaanapali/workspaceFileXml.qwsp

# ---- MAHUA ----
%dir %{_sysconfdir}/acdbdata/MAHUA
%{_sysconfdir}/acdbdata/MAHUA/acdb_cal.acdb
%{_sysconfdir}/acdbdata/MAHUA/workspaceFileXml.qwsp

# ---- X1E80100 ----
%dir %{_sysconfdir}/acdbdata/X1E80100
%{_sysconfdir}/acdbdata/X1E80100/acdb_cal.acdb
%{_sysconfdir}/acdbdata/X1E80100/workspaceFileXml.qwsp

# ---- NORD_RIDE ----
%dir %{_sysconfdir}/acdbdata/NORD_RIDE
%{_sysconfdir}/acdbdata/NORD_RIDE/acdb_cal.acdb
%{_sysconfdir}/acdbdata/NORD_RIDE/workspaceFileXml.qwsp

# ---- NORD_RRD ----
%dir %{_sysconfdir}/acdbdata/NORD_RRD
%{_sysconfdir}/acdbdata/NORD_RRD/acdb_cal.acdb
%{_sysconfdir}/acdbdata/NORD_RRD/workspaceFileXml.qwsp

# ---- shikra CQS ----
%dir %{_sysconfdir}/acdbdata/shikra_cqs_evk
%{_sysconfdir}/acdbdata/shikra_cqs_evk/acdb_cal.acdb
%{_sysconfdir}/acdbdata/shikra_cqs_evk/workspaceFileXml.qwsp

# ---- shikra IQS ----
%dir %{_sysconfdir}/acdbdata/shikra_iqs_evk
%{_sysconfdir}/acdbdata/shikra_iqs_evk/acdb_cal.acdb
%{_sysconfdir}/acdbdata/shikra_iqs_evk/workspaceFileXml.qwsp

# ---- HAWI ----
%dir %{_sysconfdir}/acdbdata/HAWI
%{_sysconfdir}/acdbdata/HAWI/acdb_cal.acdb
%{_sysconfdir}/acdbdata/HAWI/workspaceFileXml.qwsp

# ---- MAILI ----
%dir %{_sysconfdir}/acdbdata/MAILI
%{_sysconfdir}/acdbdata/MAILI/acdb_cal.acdb
%{_sysconfdir}/acdbdata/MAILI/workspaceFileXml.qwsp

# ---- arduino_monza ----
%dir %{_sysconfdir}/acdbdata/arduino_monza
%{_sysconfdir}/acdbdata/arduino_monza/acdb_cal.acdb
%{_sysconfdir}/acdbdata/arduino_monza/workspaceFileXml.qwsp

# ---- monaco_gertrude ----
%dir %{_sysconfdir}/acdbdata/monaco_gertrude
%{_sysconfdir}/acdbdata/monaco_gertrude/acdb_cal.acdb
%{_sysconfdir}/acdbdata/monaco_gertrude/workspaceFileXml.qwsp

# ---- qcs615 sound card ----
%dir %{_sysconfdir}/acdbdata/qcs615_snd_card
%{_sysconfdir}/acdbdata/qcs615_snd_card/acdb_cal.acdb
%{_sysconfdir}/acdbdata/qcs615_snd_card/workspaceFileXml.qwsp

# card-defs.xml is installed to $(sysconfdir) — last board's install wins
%{_sysconfdir}/card-defs.xml

%changelog
* Tue Dec 22 2026 Chiluka Rohith <rchiluka@qti.qualcomm.com> - 1.3.0-2
- Drop the custom RB3Gen2/QCM6490 ACDB override files and use packaged data

* Fri Dec 11 2026 Febin Francis <ffrancis@qti.qualcomm.com> - 1.3.0-1
- Update to 1.3.0 (includes the unpackaged 1.2.0)
- Package the ACDB directories of NORD_RRD, HAWI, MAILI, arduino_monza,
  monaco_gertrude and qcs615_snd_card
- Rename the NORD_RIDE_SX ACDB directory to NORD_RIDE

* Tue Oct 27 2026 Febin Francis <ffrancis@qti.qualcomm.com> - 1.1.3-1
- Update to 1.1.3
- Add NORD_RIDE_SX and shikra CQS/IQS ACDB data
- Add Fluence_NN and SVA usecase graphs

* Mon Oct 05 2026 Chiluka Rohith <rchiluka@qti.qualcomm.com> - 1.1.0-3
- qcm6490: update acdb for audio record and playback

* Tue Sep 16 2026 Chiluka Rohith <rchiluka@qti.qualcomm.com> - 1.1.0-2
- Explicitly install QCM6490 card-defs.xml to ensure correct board config

* Thu Aug 14 2026 Chiluka Rohith <rchiluka@qti.qualcomm.com> - 1.1.0-1
- Initial RPM packaging of audioreach-conf version 1.1.0
