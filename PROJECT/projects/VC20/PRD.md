# 03 · Release QA dashboard
Impor larik JSON berisi ID unik. Tahan keputusan bila satu uji gagal, duplikat atau belum berjalan.

Import a JSON array with unique IDs. Hold for any failure, duplicate or unrun test.

Scope · import fixture test results, recompute GO/HOLD, no fabricated tests. Local browser state. No production data, authentication or remote writes. Use text nodes. Keyboard, empty, boundary and primary flows must be checked. See the executable probe in test.py.