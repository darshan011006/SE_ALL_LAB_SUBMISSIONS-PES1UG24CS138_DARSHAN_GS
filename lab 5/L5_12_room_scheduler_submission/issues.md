# Static Analysis Issue Log

**Student:** Darshan GS  
**SRN:** PES1UG24CS138  
**Section:** C

Line numbers below refer to the original `scheduler_system.py` from the assigned starter repository. The findings combine tool output with behavior observed when running the starter; static tools do not identify every scheduling rule violation.

| Issue | Type / severity | Original line(s) | Description | Fix approach |
|---|---|---:|---|---|
| Shell command built from a file path | Security — High; Bandit B605 | 43 | `os.system("cat " + file)` passed caller-controlled text to a shell, allowing shell injection. | Removed the shell call. Conflict logs are written directly with Python file I/O using a context manager. |
| Room conflicts were still booked | Functional bug — Medium; manual review | 13–18 | The starter noticed exact matches but only appended a message; it still created the second reservation and did not detect partially overlapping slots. | Added overlap detection before inventory or reservation changes. Conflicting bookings are recorded and rejected with a clear `ValueError`. |
| Invalid and reversed time slots | Input validation — Medium; manual review | 30–32, 49 | `slot_hours` accepted malformed values and returned negative durations for slots such as `14-12`; the demo also supplied an integer slot. | Added a single time-slot parser that validates text, hour bounds, format, and ordering. `slot_hours` now operates on validated values. |
| Equipment stock could become invalid | Resource handling — Medium; manual review | 16–18 | Requested equipment was deducted without checking whether the name existed or enough units remained, so requests could raise `KeyError` or drive stock below zero. | Count and validate every requested item before mutating inventory. Reject unknown or unavailable equipment and update stock only after all checks pass. |
| Mutable default argument | Correctness — Medium; Pylint W0102 | 11 | `equipment_list=[]` reused the same list as a default across calls, which can leak state if the list is changed. | Changed the default to `None` and create a fresh list for each reservation. |
| Broad exception suppressed failures | Reliability — Low; Bandit B110 and Pylint W0702 | 22–28 | A bare `except: pass` hid every error, including programming and data errors, and gave no indication when a cancellation ID was missing. | Use dictionary `pop(..., None)` to handle only the missing-reservation case and return `False`; successful cancellation returns `True`. |
| File handles were not managed safely | Reliability / maintainability — Low; Pylint W1514 and R1732 | 34–43 | Files were opened without context managers or explicit encoding. The conflict log was read through a shell before the open file had been closed, so buffered output could be missing. | Use `Path.open` in `with` blocks with UTF-8 encoding. Removed the unnecessary read-back command. |
| Style issues and unused variables | Style — Low; Flake8 and Pylint | 1–59 | The starter had missing blank lines, long lines, missing documentation, a non-snake-case function name, unused locals, and global mutable state. | Encapsulated scheduler state in `RoomScheduler`, documented public methods, used a `main` guard, removed unused locals, and formatted the code to pass Flake8. |

## Tool results

| Tool | Before | After |
|---|---|---|
| Pylint | 5.60/10 | 10.00/10 |
| Bandit | 2 findings: 1 High and 1 Low | No issues identified |
| Flake8 | 13 diagnostics | No diagnostics |

Full console output is preserved in `analysis/before/` and `analysis/after/`.
