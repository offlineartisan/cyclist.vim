# Target Sheet — `tjdevries/cyclist.vim`

## 1. Repository & Upstream Policy
- **Upstream:** `https://github.com/tjdevries/cyclist.vim` (default branch: `master`, base commit `d611ea3`)
- **Fork:** `https://github.com/offlineartisan/cyclist.vim`
- **License:** MIT (`LICENSE` root file, Copyright (c) 2020 TJ DeVries; zero copyleft headers)
- **AI policy / CONTRIBUTING:** None declared
- **Open PRs:** #4 (`Move echo into DEBUG block`, touches line 35 of `autoload/cyclist.vim`), #5 (`Fix typo`, `README.md`). Our patch leaves line 35 (`echo "Listchar set: " . a:opt_name`) untouched so #4 merges without conflict.

## 2. Intended Execution Environments & Build Matrix
| Target | Hot-Path Backend | Runtime / Arch | Verification Method |
|---|---|---|---|
| Neovim / Vim (`autoload/cyclist.vim`) | Vimscript interpreter | Neovim v0.12.6 on x86-64 Linux (AMD Ryzen 9 7900X3D) | Native (`run`, Vader suite) |
| Rattle x86-64 reference | Compiled `libcyclist_rattle.so` (`-O3`, whole-program) | x86-64 Linux via `ctypes` | Native (`run`) |

## 3. Shipped-Build Impact Truth Table
- `autoload/cyclist.vim`: `cyclist#add_listchar_option_set`, `cyclist#activate_listchars`, `cyclist#next_listchar`, `cyclist#prev_listchar`, `cyclist#set_*`.

## 4. Exactness Contract
- **Regime A (Exact discrete cycling & option formatting semantics):** Produces the exact same `&listchars` string and cycling order while avoiding in-place `filter()` mutation of `s:listchar_opts`.

## 5. Role of Rattle
- `cyclist_base` and `cyclist_opt` (`#![total]`, `proved = True`, 0 axioms, 0 `unproved`) prove cyclic index step equivalence and cached non-empty option formatting equivalence.
