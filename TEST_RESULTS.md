# Test results — tiny-lis
Verified 2026-12-10 08:10 WIB.
- main.py size: 207 bytes (bounty ranks passing solutions by fewest bytes)
- Public sample: input 3 cases (6 / 10 9 2 5 3 7; 5 / 7 7 7 7 7; 8 / 0 1 0 3 2 3 8 4) -> output 3 / 1 / 5, exact match with expected. PASS
- Cross-check: 207 random cases (N 1-40, values -100..100) plus edge cases (empty case, single element, all equal, strictly decreasing, strictly increasing, int32 extremes) vs brute-force O(n^2) DP — all matched. PASS
- Performance: 10 cases x N=50000 random signed 32-bit ints in 0.43 s total, exit 0. PASS
- Exit code: 0 on all runs.
- Result: PASS

## Verifikasi 2026-12-10 malam (harness file resmi)
- main.py ditulis ulang ringkas (454 byte): bila stdin ada data -> solve ke stdout; bila stdin kosong/tertutup (sys.stdin None saat fd 0 ditutup) -> membaca tiap /input/<id>.in dan menulis /output/<id>.out. Inti algoritma bisect_left dipertahankan.
- LICENSE: baris pertama kini `SPDX-License-Identifier: MIT`; README memuat 3 badge live make.fun (kompetisi, rank.svg, reward.svg) untuk slug kompetisi + repo hassh353/makefun-tiny-lis, dan ukuran main.py diperbarui.
- Sampel publik via stdin: 3 kasus (6 / 10 9 2 5 3 7; 5 / 7 7 7 7 7; 8 / 0 1 0 3 2 3 8 4) -> `3` / `1` / `5`, exit 0. Kasus [3,1,2] -> `2`, exit 0.
- Cross-check brute-force O(n^2) DP: 65 kasus (60 acak N 1-25 nilai -5..5 seed 20261210 + menurun, menaik, semua sama, ekstrem int32, elemen tunggal) dalam satu batch stdin — cocok persis, exit 0.
- Mode file disimulasikan (salinan sumber yang sama, /input dan /output dialihkan ke folder temp): dijalankan dengan stdin TERTUTUP (`<&-`) -> a.out berisi `3/1/5`, b.out berisi `2`, exit 0; stdin kosong (pipe) juga memicu mode file dan menimpa a.out dengan benar.
- Result: PASS
