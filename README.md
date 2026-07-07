# libcdma 源码包仓库

![Version](https://img.shields.io/badge/version-1.0.4-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 介绍

本仓库为 openEuler libcdma 软件包的源码包仓库，用于 RPM 打包和发布。

libcdma 是一个用户态库，提供 Crystal Direct Memory Access (CDMA) 功能，用于 UnifiedBus (UB) 生态系统中的高性能内存操作。支持主机之间以及主机与设备之间的异步内存读写。

### 关联仓库

- **开发仓库**: [openeuler/libcdma](https://atomgit.com/openeuler/libcdma) - 包含完整源代码和开发文档
- **源码包仓库**: 本仓库 - 包含 RPM 打包所需的源码包和 spec 文件

## 软件架构

libcdma 基于 UB（UnifiedBus）协议栈，提供：
- Entity 粒度的 DMA 资源分配
- UBMD（UB 内存描述符）寻址机制
- 异步 DMA 操作（主机间、主机-设备间）
- 原子操作（CAS、FAA）

## 仓库内容

```
libcdma/
├── libcdma-1.0.4.tar.gz    # 源码压缩包
├── libcdma.spec            # RPM 打包规范文件
├── LICENSE                 # MIT 许可证
├── README.md               # 本文件（中文）
└── README.en.md            # 英文说明
```


## 开发指南

如需开发或查看完整源代码，请访问开发仓库：
- [openeuler/libcdma](https://atomgit.com/openeuler/libcdma)

完整的 API 文档和开发示例请参见开发仓库的 `doc/CDMA_API.md`。

## 参与贡献

1. Fork 本仓库或开发仓库
2. 创建功能分支
3. 提交代码更改
4. 创建 Pull Request

贡献指南请参考 [openEuler Contribution Guide](https://www.openeuler.org/zh/community/contribution/)。

## 许可证

本项目采用 MIT 许可证。

- **SPDX-License-Identifier**: MIT
- **版权所有**: © 2025 HiSilicon Technologies Co., Ltd.

详见 [LICENSE](./LICENSE) 文件。
