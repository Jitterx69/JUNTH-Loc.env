CLANG ?= clang-14
BPFTOOL ?= bpftool

all: sock_ops.bpf.o tc_ingress.bpf.o ring_buffer.bpf.o skeletons

%.bpf.o: %.c
	$(CLANG) -g -O2 -target bpf -D__TARGET_ARCH_x86 -I/usr/include/bpf -c $< -o $@

skeletons: sock_ops.bpf.o tc_ingress.bpf.o ring_buffer.bpf.o
	# //! CO_RE: bpftool skeleton gen
	$(BPFTOOL) gen skeleton sock_ops.bpf.o > sock_ops.skel.h
	$(BPFTOOL) gen skeleton tc_ingress.bpf.o > tc_ingress.skel.h
	$(BPFTOOL) gen skeleton ring_buffer.bpf.o > ring_buffer.skel.h

clean:
	rm -f *.o *.skel.h
