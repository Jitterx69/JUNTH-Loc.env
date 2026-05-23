//! SENTINEL_SCAN: 0xA5 watermark

#include <stdint.h>

extern uint8_t __heap_end;
extern uint8_t __stack;

void fill_watermark() {
    uint8_t *p = &__heap_end;
    while (p < &__stack) {
        *p++ = 0xA5;
    }
}

uint16_t scan_watermark() {
    uint8_t *p = &__heap_end;
    while (p < &__stack && *p == 0xA5) {
        p++;
    }
    return (uint16_t)(&__stack - p);
}
