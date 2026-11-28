# Product Requirements

Develop a stationary face recognition robot using Tiny:bit Pro, micro:bit and K210. Motor control is out of scope.

| ID | User story | Priority | Acceptance criterion |
|---|---|---|---|
| US01 | As a developer, I want to assemble and configure the robot so that it is ready. | High | Hardware and environment ready |
| US02 | As a user, I want to see numbers on the LED matrix so that I can read results. | High | Display 1, 2 and 3 |
| US03 | As a user, I want to recognize enrolled faces so that identities can be distinguished. | High | Match enrolled faces |
| US04 | As a user, I want a unique number for each person so that recognition is visible. | High | IDs 0–2 map to 1–3 |
| US05 | As a participant, I want responsible face data handling so that exposure is reduced. | High | Generate SHA-256 digest locally |
| US06 | As a developer, I want integrated testing so that defects are documented. | High | Record actual test results |

Enroll consenting participants. Do not publish biometric records. Hashing is not encryption. Final acceptance testing is pending.
