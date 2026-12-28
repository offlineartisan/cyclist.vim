# Flow Ledger — `tjdevries/cyclist.vim`

## License & Policy Gate
- Root license: MIT; target file (`autoload/cyclist.vim`): MIT, zero copyleft headers.
- AI policy: none declared.
- Open PRs: #4 touches `echo "Listchar set: " . a:opt_name` (left untouched by our diff); #5 touches `README.md`.

## Proved Rattle Crates (x86-64 Linux)
- `//base:cyclist_base` (`cyclist_base_test`): `#![total]`, `proved = True`, **0 axioms**, **0 `unproved`**, PASSED.
- `//opt:cyclist_opt` (`cyclist_opt_test`): `#![total]`, `proved = True`, **0 axioms**, **0 `unproved`**, PASSED.
- `//:cyclist_bridge` + `//:libcyclist_rattle.so`: built (`-O3`, whole-program), 4 exported C ABI symbols.
- Planted-bug check on Rattle `cyclist_opt`: changing backward wrap `n - 1` to `0` rejected by proof checker; restored to GREEN.

## Direct Python `ctypes` FFI Parity
- `FFI_PARITY`: PASS (`cycle_index & cached format_options base == opt == reference`).

## Optimization Branch (`opt/cache-listchars-and-index`)
- Native tests: 2/2 Vader cases (8/8 assertions) PASSED.
- Pinned CPU-0 (`flock /tmp/rattlecage-bench-cpu0.lock taskset -c 0`, AMD Ryzen 9 7900X3D, Neovim v0.12.6, 25 interleaved rounds after 20 warm-up calls):

| Workload | Upstream (`d611ea3`) | Native Backport | Speedup |
|---|---:|---:|---:|
| `cyclist#next_listchar()` (3 option sets) | 20.71 us | 9.30 us | 2.23x |
