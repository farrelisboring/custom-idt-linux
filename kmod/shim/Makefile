# Template Kbuild Makefile for the shim kernel module (kmod/shim)
#
# Build:  make
# Clean:  make clean
# Custom kernel tree: make KDIR=/path/to/kernel/build

obj-m += shim_main.o

# To build a multi-file module named shim.ko instead, replace the line above with:
#   obj-m += shim.o
#   shim-y := shim_main.o other_file.o

# Include shared headers from kmod/include/ and local headers from kmod/shim/
ccflags-y += -I$(src) -I$(src)/../include

# Optional: strict warnings during development
# ccflags-y += -Wall -Wextra

KDIR ?= /lib/modules/$(shell uname -r)/build
PWD  := $(CURDIR)

.PHONY: all clean

all:
	$(MAKE) -C $(KDIR) M=$(PWD) modules

clean:
	$(MAKE) -C $(KDIR) M=$(PWD) clean
