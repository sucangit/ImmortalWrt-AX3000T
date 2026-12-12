#!/usr/bin/env python3
"""Add a separate legacy migration image; leave the stock kernel/DTS unchanged."""
from pathlib import Path

p = Path("target/linux/mediatek/image/filogic.mk")
s = p.read_text()
start = "define Device/xiaomi_mi-router-ax3000t-stock\n"
end = "\nendef\n"
assert s.count(start) == 1, "AX3000T profile changed"
a = s.index(start)
b = s.index(end, a)
block = s[a:b]
needle = "  IMAGE/sysupgrade.bin := sysupgrade-tar | append-metadata"
assert block.count(needle) == 1, "Unexpected stock image recipe"
block = block.replace(needle, needle + "\n  SUPPORTED_DEVICES += xiaomi,mi-router-ax3000t\n  IMAGES += migration.bin\n  IMAGE/migration.bin := ax3000t-legacy-tar | append-metadata")
s = s[:a] + block + s[b:]
p.write_text(s)

p = Path("include/image-commands.mk")
s = p.read_text()
assert "define Build/ax3000t-legacy-tar" not in s
s += """
define Build/ax3000t-legacy-tar
\tsh $(TOPDIR)/scripts/sysupgrade-tar.sh --board xiaomi_mi-router-ax3000t --kernel $(IMAGE_KERNEL) --rootfs $(IMAGE_ROOTFS) $@
endef
"""
p.write_text(s)
