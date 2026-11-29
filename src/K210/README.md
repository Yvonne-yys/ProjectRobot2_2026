# K210 setup

Obtain the Tiny:bit Pro face recognition example, `2.8_face_recog.py`, firmware and
TF card models from the [Yahboom course repository](https://github.com/YahboomTechnology/TinybitPro)
and its vendor download links. No redistribution permission for the adapted
vendor script was established. This directory contains the cumulative
enrollment-management changes as a patch.

1. Back up the original vendor script and copy it to a working directory as `main.py`.
2. Run `git apply --check /path/to/enrollment-management.patch` from that directory.
   The patch is cumulative and must be applied to the original vendor example,
   not to a script that already contains the earlier SHA-256-only patch.
3. If the check succeeds, run `git apply /path/to/enrollment-management.patch`.
4. Confirm your vendor example sends recognition IDs via UART as
   `$08Y00,#`, `$08Y01,#` or `$08Y02,#` for IDs 0 through 2,
   `$08N,#` for an unknown face and `#` when no face is detected.
   The micro:bit receiver expects 115200 baud and maps IDs 0 through 2 to 1 through 3.
5. Copy the resulting script to the TF card root as `main.py` and place the
   vendor models under `KPU`. Keep the generated `face_hashes.txt` local.

K1 uses a debounced release action. A short press enrolls one eligible face. A
long press of at least 1500 ms deletes the latest enrollment. Duplicate
detection uses the existing 80.5 similarity threshold, enrollment is limited to
three in-memory records, and the screen shows the active count and status. The
digest file is rewritten after enrollment or deletion so it represents the
current session. Deletion is last-in-first-out and does not select an arbitrary
record. Restarting clears all in-memory enrollments.

SHA-256 creates a digest; it does not encrypt biometric data. Do not publish
face images, embeddings or `face_hashes.txt`. The existing micro:bit receiver,
UART mapping and stationary operating mode remain unchanged.

Patch application and syntax can be checked against the original supplied
vendor source. These static checks do not establish physical hardware behavior.
