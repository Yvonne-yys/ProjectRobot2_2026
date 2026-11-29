# Integrated System Testing

The student reports that Day 4 integrated testing was completed. Individual
observations were not supplied, so execution-stage completion is recorded
separately from acceptance status. No test is marked as passed without evidence.

| ID | Test case | Expected result | Actual result | Status |
|---|---|---|---|---|
| TC01 | LED display | Display 1, 2, 3 | Not recorded | Not documented |
| TC02 | Person 1 | Display 1 | Not recorded | Not documented |
| TC03 | Person 2 | Display 2 | Not recorded | Not documented |
| TC04 | Person 3 | Display 3 | Not recorded | Not documented |
| TC05 | Unknown face | Display X | Not recorded | Not documented |
| TC06 | No face | Clear matrix | Not recorded | Not documented |
| TC07 | Hash generation | SHA256: Saved; 64 hexadecimal characters in local log | Not recorded | Not documented |
| TC08 | Restart | K210 starts; re-enrollment required | Not recorded | Not documented |
| TC09 | Duplicate enrollment | Short press on an already enrolled face does not add a record | Not recorded | Not documented |
| TC10 | Capacity limit | No more than three face records can be enrolled | Not recorded | Not documented |
| TC11 | Delete latest enrollment | Long press of at least 1500 ms deletes the latest record on release | Not recorded | Not documented |
| TC12 | Re-enrollment | A deleted face can be enrolled again with a short press | Not recorded | Not documented |
| TC13 | Digest record update | Digest file is rewritten to match active records after enrollment or deletion | Not recorded | Not documented |
