# K210 setup

Obtain the Tiny:bit Pro face recognition example, `2.8_face_recog.py`, firmware and
TF card models from the [Yahboom course repository](https://github.com/YahboomTechnology/TinybitPro)
and its vendor download links. No redistribution permission for the adapted
vendor script was established. This directory contains the project SHA-256
enrollment changes as a patch.

1. Back up the vendor script and copy it to a working directory as `main.py`.
2. Run `git apply --check /path/to/sha256-enrollment.patch` from that directory.
   If the context differs, use the added lines as a guide to insert the hash
   helper before hardware setup, append the digest after successful enrollment,
   and draw the hash status before displaying the image.
3. If the check succeeds, run `git apply /path/to/sha256-enrollment.patch`.
4. Confirm your vendor example sends recognition IDs via UART as
   `$08Y00,#`, `$08Y01,#` or `$08Y02,#` for IDs 0 through 2,
   `$08N,#` for an unknown face and `#` when no face is detected.
   The micro:bit receiver expects 115200 baud and maps IDs 0 through 2 to 1 through 3.
5. Copy the resulting script to the TF card root as `main.py` and place the
   vendor models under `KPU`. Keep the generated `face_hashes.txt` local.

The patch was generated from the supplied adaptation. Compatibility with an
independently obtained vendor script and physical hardware remains pending.
