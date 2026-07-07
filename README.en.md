# libcdma Source Package Repository

![Version](https://img.shields.io/badge/version-1.0.4-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Overview

This repository serves as the source package repository for the openEuler libcdma software package, used for RPM packaging and distribution.

libcdma is a user-space library providing Crystal Direct Memory Access (CDMA) functionality for high-performance memory operations within the UnifiedBus (UB) ecosystem. It enables asynchronous memory read and write operations between hosts and between host and devices.

### Related Repositories

- **Development Repository**: [openeuler/libcdma](https://atomgit.com/openeuler/libcdma) - Contains full source code and development documentation
- **Source Package Repository**: This repository - Contains source packages and spec files for RPM packaging

## Software Architecture

libcdma is based on the UB (UnifiedBus) protocol stack, providing:
- Entity-granularity DMA resource allocation
- UBMD (UB Memory Descriptor) addressing mechanism
- Asynchronous DMA operations (host-to-host, host-to-device)
- Atomic operations (CAS, FAA)

## Repository Contents

```
libcdma/
├── libcdma-1.0.4.tar.gz    # Source tarball
├── libcdma.spec            # RPM spec file
├── LICENSE                 # MIT License
├── README.md               # Chinese documentation
└── README.en.md            # English documentation
```


- **Dependency Library**: libummu must be installed

## Development Guide

For development or viewing full source code, please visit the development repository:
- [openeuler/libcdma](https://atomgit.com/openeuler/libcdma)

Complete API documentation and development examples are available in the development repository's `doc/CDMA_API.md`.

## Contributing

1. Fork this repository or the development repository
2. Create a feature branch
3. Commit your code changes
4. Create a Pull Request

For contribution guidelines, please refer to the [openEuler Contribution Guide](https://www.openeuler.org/en/community/contribution/).

## License

This project is licensed under the MIT License.

- **SPDX-License-Identifier**: MIT
- **Copyright**: © 2025 HiSilicon Technologies Co., Ltd.

See the [LICENSE](./LICENSE) file for full license text.
