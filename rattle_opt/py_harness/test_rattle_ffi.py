#!/usr/bin/env python3
"""Direct Python ctypes parity harness for cyclist.vim."""

import ctypes
import os

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SO_PATH = os.path.join(REPO_ROOT, "rattle_opt", "build", "libcyclist_rattle.so")


def load_lib():
    lib = ctypes.CDLL(SO_PATH)
    u32_p = ctypes.POINTER(ctypes.c_uint32)
    for name in ("cyclist_rattle_cycle_index_base", "cyclist_rattle_cycle_index_opt"):
        fn = getattr(lib, name)
        fn.argtypes = [ctypes.c_size_t, ctypes.c_size_t, ctypes.c_uint32]
        fn.restype = ctypes.c_size_t
    lib.cyclist_rattle_format_options_base.argtypes = [u32_p, ctypes.c_size_t, u32_p, ctypes.c_size_t]
    lib.cyclist_rattle_format_options_base.restype = ctypes.c_size_t
    lib.cyclist_rattle_activate_cached_opt.argtypes = [
        u32_p, ctypes.c_size_t, ctypes.c_uint32, ctypes.c_size_t, u32_p, ctypes.c_size_t
    ]
    lib.cyclist_rattle_activate_cached_opt.restype = ctypes.c_size_t
    return lib


def check_parity(lib):
    for n in (1, 2, 3, 8):
        for cur in range(n):
            for fwd in (0, 1):
                rb = lib.cyclist_rattle_cycle_index_base(cur, n, fwd)
                ro = lib.cyclist_rattle_cycle_index_opt(cur, n, fwd)
                exp = (cur + 1) % n if fwd else (cur - 1) % n
                assert rb == ro == exp

    opts = (ctypes.c_uint32 * 8)(1, 2, 0, 4, 5, 6, 7, 8)
    ob = (ctypes.c_uint32 * 8)()
    oo = (ctypes.c_uint32 * 8)()
    nb = lib.cyclist_rattle_format_options_base(opts, 8, ob, 8)
    no1 = lib.cyclist_rattle_activate_cached_opt(opts, 8, 0, 0, oo, 8)
    no2 = lib.cyclist_rattle_activate_cached_opt(opts, 8, 1, no1, oo, 8)
    assert nb == no1 == no2 == 7
    assert list(ob)[:nb] == list(oo)[:no2] == [1, 2, 4, 5, 6, 7, 8]
    print("FFI_PARITY: PASS (cycle_index & cached format_options base == opt == reference)")


if __name__ == "__main__":
    check_parity(load_lib())
