# Template Kbuild Makefile for the arch-dependent kernel module (kmod/arch)
#
# Note: Build kmod/shim first so Module.symvers exists for EXPORT_SYMBOL* resolution.
#
# Build:  make
# Clean:  make clean
# Custom kernel tree: make KDIR=/path/to/kernel/build

obj-m += arch_module.o

# To build a multi-file module named arch.ko instead, replace the line above with:
#   obj-m += arch.o
#   arch-y := arch_module.o other_file.o

# Include shared headers (kmod/include/) and shim interface (kmod/shim/shim_interface.h)
ccflags-y += -I$(src) -I$(src)/../include -I$(src)/../shim

# Optional: strict warnings during development
# ccflags-y += -Wall -Wextra

KDIR ?= /lib/modules/$(shell uname -r)/build
PWD  := $(CURDIR)

# Resolve symbols exported by kmod/shim via its Module.symvers
SHIM_SYMVERS ?= $(PWD)/../shim/Module.symvers
ifneq ($(wildcard $(SHIM_SYMVERS)),)
KBUILD_EXTRA_SYMBOLS := $(SHIM_SYMVERS)
endif

.PHONY: all clean

all:
	$(MAKE) -C $(KDIR) M=$(PWD) KBUILD_EXTRA_SYMBOLS="$(KBUILD_EXTRA_SYMBOLS)" modules

clean:
	$(MAKE) -C $(KDIR) M=$(PWD) clean
