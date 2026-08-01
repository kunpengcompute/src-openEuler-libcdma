#!/bin/bash

set -euo pipefail

trap 'echo "x 错误发生在第 $LINENO 行，命令：$BASH_COMMAND" >&2' ERR

script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "${script_dir}"

pkg_name=$(dpkg-parsechangelog -l debian/changelog -S Source)
deb_version=$(dpkg-parsechangelog -l debian/changelog -S Version)
pkg_version=${deb_version#*:}
pkg_version=${pkg_version%-*}
source_archive="${pkg_name}-${pkg_version}.tar.gz"
source_dir="${pkg_name}-${pkg_version}"

echo "检查构建依赖"
dpkg-checkbuilddeps debian/control

if [ ! -f "${source_archive}" ]; then
    echo "未找到源码包：${script_dir}/${source_archive}" >&2
    exit 1
fi

rm -rf -- "${source_dir}"

echo "创建源码目录：${source_dir}"
mkdir -p "${source_dir}"

echo "解压源码包：${source_archive}"
tar -xzf "${source_archive}" --strip-components=1 -C "${source_dir}"

echo "复制 Debian 配置、源码包和补丁"
rm -rf -- "${source_dir}/debian"
cp -a debian "${source_dir}/"
cp -a "${source_archive}" ./*.patch "${source_dir}/"

cd "${source_dir}"

echo "开始构建 deb 包"
dpkg-buildpackage -rfakeroot -us -uc -b

echo "构建完成，deb 包位于：${script_dir}"
