#include <linux/bpf.h>
#include <linux/pkt_cls.h>
#include <bpf/bpf_helpers.h>

#define TLS_HANDSHAKE 0x16
#define X25519_MLKEM768 0x11EC

SEC("tc")
int rewrite_client_hello(struct __sk_buff *skb)
{
    __u8 tls_record_type;
    if (bpf_skb_load_bytes(skb, 0, &tls_record_type, 1) < 0) {
        return TC_ACT_OK;
    }

    if (tls_record_type == TLS_HANDSHAKE) {
        // Find supported_groups extension offset (mocked offset 42)
        int offset = 42; 
        __u16 new_group = X25519_MLKEM768;
        
        // //! ZERO_COPY: bpf_skb_store_bytes in-place
        bpf_skb_store_bytes(skb, offset, &new_group, sizeof(new_group), 0);
    }

    return TC_ACT_OK;
}

char _license[] SEC("license") = "GPL";
