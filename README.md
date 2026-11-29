# ProjectRobot2_2026
An Agile-based face recognition robot using micro:bit, Tiny:bit Pro and K210 vision module with face data protection.

## Setup

Use the compatible Yahboom K210 firmware and TF card models. Follow the
[K210 setup instructions](src/K210/README.md) to prepare the startup script.
Connect the vendor UART cable with power off. Use the [micro:bit Python editor](https://python.microbit.org/)
to flash the independent LED test, then the recognition receiver. Apply the
[cumulative K210 patch](src/K210/enrollment-management.patch) to the original
vendor example. IDs 0 through 2 map to display numbers 1 through 3.

K1 uses button debouncing and acts on release. A short press enrolls one
eligible face. A long press of at least 1500 ms deletes the latest record.
Threshold-based duplicate detection uses the existing 80.5 score, enrollment is
limited to three records, and the display shows the active count and status.
Enrollment and deletion rewrite the current session's SHA-256 digest record.
Deletion is last-in-first-out, and restarting clears the in-memory enrollment.

## Source attribution and privacy

The K210 enrollment changes are supplied as a patch for the Yahboom
`2.8_face_recog.py` example. The vendor firmware and models are external
dependencies. Keep face images, embeddings and digest logs local.
SHA-256 provides a digest, not encryption. Recognition and duplicate detection
still use similarity matching. The robot operates while stationary. Do not
publish face images, embeddings or `face_hashes.txt`.

## Development status

- Day 1: Robot assembly and environment setup.
- Day 2: Face recognition.
- Day 3: UART communication, face-to-number mapping and SHA-256 hashing.
- Day 4: Face enrollment management, individual deletion of the latest record and integrated system testing (reported complete).

The student reports that the system-testing stage was completed. Individual
observed results were not supplied, so acceptance statuses remain not
documented. See [Integrated System Testing](tests/System_Testing.md).
