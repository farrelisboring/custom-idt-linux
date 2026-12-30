# Top-level Makefile for kmod/
#
# Builds the shim module first so shim/Module.symvers is available
# when building the arch-dependent module.
#
# Usage:
#   make          # build shim, then arch
#   make shim     # build shim only
#   make arch     # build shim (if needed) and arch
#   make clean    # clean both modules
#   make KDIR=/path/to/kernel/build

KDIR ?= /lib/modules/$(shell uname -r)/build

.PHONY: all shim arch clean

all: shim arch

shim:
	$(MAKE) -C shim KDIR="$(KDIR)"

arch: shim
	$(MAKE) -C arch KDIR="$(KDIR)"

clean:
	$(MAKE) -C arch KDIR="$(KDIR)" clean
	$(MAKE) -C shim KDIR="$(KDIR)" clean
