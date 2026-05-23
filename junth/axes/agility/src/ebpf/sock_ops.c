#include <linux/bpf.h>
#include <bpf/bpf_helpers.h>
#include <bpf/bpf_core_read.h>

struct {
    __uint(type, BPF_MAP_TYPE_HASH);
    __uint(max_entries, 65536);
    __type(key, __u32);   // connection cookie
    __type(value, __u8);  // route (0: normal, 1: migrate, 2: canary)
} conn_map SEC(".maps");

SEC("sockops")
int intercept_conn(struct bpf_sock_ops *skops)
{
    __u32 op = skops->op;
    if (op == BPF_SOCK_OPS_ACTIVE_ESTABLISHED_CB || op == BPF_SOCK_OPS_PASSIVE_ESTABLISHED_CB) {
        __u32 cookie = bpf_get_socket_cookie(skops);
        __u8 *route = bpf_map_lookup_elem(&conn_map, &cookie);
        
        if (route && (*route == 1 || *route == 2)) {
            // Enable header modifications
            bpf_sock_ops_cb_flags_set(skops, BPF_SOCK_OPS_WRITE_HDR_OPT_CB_FLAG);
        }
        
        if (!route) {
            __u8 init_route = 0;
            // //! ATOMIC_MAP: bpf_map_update_elem
            bpf_map_update_elem(&conn_map, &cookie, &init_route, BPF_NOEXIST);
        }
    }
    return 0;
}

char _license[] SEC("license") = "GPL";
