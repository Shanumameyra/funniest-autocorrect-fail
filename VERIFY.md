# VERIFY — Funniest Autocorrect Fail (Batch 13, 27 Nov 2026)

## Entry
- Teks (142 karakter, 144 byte, UTF-8, tanpa trailing newline):
  `I texted my date 'I had a great time last night' — autocorrect sent 'I had a great thyme last night.' She brought rosemary to our second date.`
- Gate: 1–199 karakter → LULUS (142).

## Fresh run (27 Nov 2026 ~11:42 WIB)
- `MAKEFUN_OUTPUT_DIR=/tmp/mf-verify-fresh python3 main.py` → exit 0
- `cmp entry.txt /tmp/mf-verify-fresh/entry.txt` → byte-identik
- Output: 144 byte, 142 karakter.

## Simulasi read-only (27 Nov 2026 ~11:42 WIB)
- `MAKEFUN_OUTPUT_DIR=/proc/readonly-test` (filesystem read-only, makedirs gagal OSError) → exit 0, fallback `output/entry.txt` byte-identik dengan entry.txt.
- `MAKEFUN_OUTPUT_DIR=/tmp/mf-verify-ro/blocker` (path sudah berupa file, makedirs gagal OSError) → exit 0, fallback `output/entry.txt` byte-identik dengan entry.txt.
- Tidak ada file `output/` nyasar di entry dir.

## Repo checks
- README: 3 badge make.fun ter-link (Markdown link) ke halaman bounty.
- GitHub About: homepage https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154, topic makefun (diatur setelah repo dibuat).
- LICENSE: MIT, berisi SPDX-License-Identifier: MIT.
- .makefun/owner.json: {"wallet":"8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr"}.
- Kit tarball sha256: b20cf07d68f48251bc84da39b8cc8445e5529460c703e63285d25fc42fac7ce2
- Kit bundle_sha256: a77b91741de15a424494a188d43997589722b547ed6ba946fb600317cb72df86
