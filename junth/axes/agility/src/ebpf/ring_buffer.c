#include <linux/bpf.h>
#include <bpf/bpf_helpers.h>

// //! RINGBUF_IPC: 1MiB lock-free
struct {
    __uint(type, BPF_MAP_TYPE_RINGBUF);
    __uint(max_entries, 1048576); // 1 MiB
} events_ringbuf SEC(".maps");

struct MigrationEvent {
    __u64 timestamp;
    __u32 cookie;
    __u8 action;
    __u32 latency_us;
};

SEC("kprobe/tcp_v4_connect")
int BPF_PROG(trace_tcp_connect, struct sock *sk)
{
    struct MigrationEvent *e;
    
    e = bpf_ringbuf_reserve(&events_ringbuf, sizeof(*e), 0);
    if (!e) return 0;
    
    e->timestamp = bpf_ktime_get_ns();
    e->cookie = bpf_get_socket_cookie(sk);
    e->action = 1;
    e->latency_us = 42;
    
    bpf_ringbuf_submit(e, 0);
    return 0;
}

char _license[] SEC("license") = "GPL";
