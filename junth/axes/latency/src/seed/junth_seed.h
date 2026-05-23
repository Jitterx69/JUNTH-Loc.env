#ifndef JUNTH_SEED_H
#define JUNTH_SEED_H
#include <stdint.h>
#define MASTER_SEED 0xDEADBEEF
static inline uint32_t run_seed(uint32_t idx) { return MASTER_SEED + idx; }
#endif
