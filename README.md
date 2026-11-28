# ProjectRobot2_2026
An Agile-based face recognition robot using micro:bit, Tiny:bit Pro and K210 vision module with face data protection.

## Setup

Use the compatible Yahboom K210 firmware and TF card models. Follow the
[K210 setup instructions](src/K210/README.md) to prepare the startup script.
Connect the vendor UART cable with power off. Use the [micro:bit Python editor](https://python.microbit.org/)
to flash the independent LED test, then the recognition receiver. Enroll each
consenting participant once using K1. IDs 0 through 2 map to display numbers
1 through 3. Restarting clears the in-memory enrollment.

## Source attribution and privacy

The K210 enrollment changes are supplied as a patch for the Yahboom
`2.8_face_recog.py` example. The vendor firmware and models are external
dependencies. Keep face images, embeddings and digest logs local.
SHA-256 provides a digest. Recognition still uses similarity matching.
The robot operates while stationary.

## Development status

- Day 1: Robot assembly and environment setup.
- Day 2: Face recognition.
- Day 3: UART communication, face-to-number mapping and SHA-256 hashing implementation.
- Day 4: Integrated system testing (Pending).

See the [integrated test plan](tests/System_Testing.md) for expected outcomes.
