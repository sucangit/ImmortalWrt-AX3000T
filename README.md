# ImmortalWrt · AX3000T 定制固件

面向小米 AX3000T 联发科 MT7981B、256 MiB RAM、stock 分区布局的轻量化固件。以稳定性、内存和功能平衡为目标。

- 上游：[VIKINGYFY/immortalwrt（owrt）](https://github.com/VIKINGYFY/immortalwrt/tree/owrt)
- 构建项目源自 [Xiaodu233/ImmortalWrt-CI-AX3000T](https://github.com/Xiaodu233/ImmortalWrt-CI-AX3000T)
- 定制分支：`ax3000t-custom`
- [固件发布](https://github.com/sucangit/ImmortalWrt-AX3000T/releases)
- 不支持未经验证的高通硬件版本；不以交换芯片名称判断整机版本。

## 保留的核心模块

下表为下一版的配置目标，最终安装清单以每次 Release 的 manifest 为准。

| 类别 | 保留组件 |
| --- | --- |
| 系统 | ImmortalWrt、procd、ubus、uci、BusyBox、APK、日志与时间同步 |
| 管理 | LuCI 中文、Argon、Argon Config、uHTTPd、uHTTPd 管理页面、rpcd |
| 代理 | Momo、luci-app-momo、sing-box、TUN、TPROXY、socket、inet-diag |
| DNS 与 DHCP | dnsmasq-full、odhcpd、odhcp6c、sing-box DNS |
| 防火墙 | firewall4、nftables、连接跟踪、NAT、IPv6 |
| 有线网络 | DSA、PPPoE、bridger、BPF 与流量卸载相关支持 |
| 无线 | MT76、MT7915E、MT7981 固件、wpad-openssl |
| 内存 | ZRAM、zsmalloc |
| 运维 | Dropbear SSH、OpenSSH SFTP Server、Router Tool、fwtool、UBI 工具、uboot-envtools |
| 兼容性 | LuCI Lua Runtime、luci-compat、luci-lib-ipkg、系统文件系统工具、硬件加密支持（待依赖核查） |

## 下一版精简策略

- 禁用 DDNS 及其服务脚本、relayd 与 LuCI relay 协议、bonding 配置、cryptodev。
- 禁用外置 USB 存储及控制器相关软件包、NTFS/exFAT/VFAT、automount。
- 禁用 MPPE、macvlan、网络自检模块的显式选择。
- 不引入 Nikki、Mihomo、HomeProxy、SmartDNS、UPnP、Tailscale 等重复或非必要组件。
- 暂时保留 ext4/F2FS 工具、block-mount、Lua 兼容组件及 kmod-tls，避免破坏系统或插件依赖。
- 禁用配置可能被依赖重新选中；以 defconfig 检查和实际 manifest 为准，不承诺固定的内存节省量。

## 实机验证记录

首版 2026-12-12（Linux 6.18.60，r0-c2c5ad6）已在一台 MT7981B AX3000T 上完成从旧设备标识到 stock 标识的迁移，保留原 U-Boot。启动约 12 分钟、代理未运行时：

| 指标 | 实测 |
| --- | ---: |
| MemTotal | 232.0 MiB |
| MemAvailable | 75.4 MiB |
| ZRAM | 115.0 MiB，未发生交换 |
| Overlay 可用 | 38.8 MiB |

下一版精简配置尚未编译或实机验证。上游源码和 feeds 随构建变化，不能保证每次构建使用相同内核版本。

## 镜像选择与升级

| 镜像 | 用途 |
| --- | --- |
| squashfs-migration | 旧设备标识 `xiaomi,mi-router-ax3000t` 迁移至 stock |
| squashfs-sysupgrade | 已运行 `xiaomi,mi-router-ax3000t-stock` 的设备后续升级 |

升级前备份配置，核对 SHA256SUMS，并使用 `sysupgrade -T` 检查镜像。首次迁移建议不保留旧配置；禁止用 -F 绕过兼容性检查。不需要为本固件更换 BL2、FIP 或 U-Boot，不要刷入 Release 中其他平台的 BL2 文件。

## 默认设置

- 管理地址：192.168.2.1
- 用户名：root；初始密码未设置
- 构建预设 Wi-Fi：OWRT / 12345678（实际启用状态以系统为准）
- 首次登录立即设置管理密码及独立无线密码。

## 构建

在 Actions 中选择 OWRT-Mediatek，分支选择 ax3000t-custom。TEST=true 仅检查配置；TEST=false 正式编译。历史配置名 Mediatek-noProxy 已包含 Momo，并不代表无代理。每次构建发布配置、manifest 和 SHA256SUMS。

- [通用配置](Config/General.txt)
- [设备配置](Config/Mediatek-noProxy.txt)
- [迁移补丁](Scripts/AX3000T-Migration.py)
- [构建工作流](.github/workflows/WRT-CORE.yml)

感谢 OpenWrt、ImmortalWrt、上游构建项目及各软件包维护者。
