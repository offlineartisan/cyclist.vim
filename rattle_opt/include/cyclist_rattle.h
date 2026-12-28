#ifndef CYCLIST_RATTLE_H
#define CYCLIST_RATTLE_H

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

size_t cyclist_rattle_cycle_index_base(size_t cur, size_t n, uint32_t forward);
size_t cyclist_rattle_cycle_index_opt(size_t cur, size_t n, uint32_t forward);

size_t cyclist_rattle_format_options_base(
    const uint32_t *opts_ptr, size_t opts_len,
    uint32_t *out_ptr, size_t out_len);

size_t cyclist_rattle_activate_cached_opt(
    const uint32_t *opts_ptr, size_t opts_len,
    uint32_t cache_valid, size_t cached_len,
    uint32_t *cached_buf_ptr, size_t cached_buf_len);

#ifdef __cplusplus
}
#endif

#endif /* CYCLIST_RATTLE_H */
