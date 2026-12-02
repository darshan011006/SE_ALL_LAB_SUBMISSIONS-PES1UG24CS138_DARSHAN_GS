# Lab 5: Static Code Analysis — Room Scheduler

**Student:** Darshan GS  
**SRN:** PES1UG24CS138  
**Section:** C

## Project

This command-line program schedules conference rooms, checks for overlapping reservations, allocates shared equipment, and writes the schedule and detected conflicts to local files.

The completed version validates time slots and equipment before changing inventory, uses instance-owned state, and handles missing cancellations without hiding errors. Room conflicts are recorded and rejected. The program uses only the Python standard library at runtime.

## Run the program

Python 3.10 or newer is required.

```bash
python3 scheduler_system.py
```

Press Enter at the prompt to use the default `10-12` slot for Board-2. The demo also attempts an overlapping Board-1 booking to show the conflict handling. Successful bookings are written to `schedule.json`; detected room conflicts are appended to `conflicts.log`.

## Static analysis

Install the analysis tools in a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

Run the tools against the final source:

```bash
pylint --persistent=n scheduler_system.py
bandit -r scheduler_system.py
flake8 scheduler_system.py
```

The baseline reports are in `analysis/before/`; final reports are in `analysis/after/`. Tool versions and score summaries are recorded in [`analysis/README.md`](analysis/README.md). The final code scored 10.00/10 with Pylint and produced no Bandit findings or Flake8 diagnostics.

## Submission files

- `scheduler_system.py` — corrected program.
- `issues.md` — findings and their fixes, including the required minimum of four issues.
- `reflection.md` — four responses about static analysis and this task.
- `analysis/before/` and `analysis/after/` — reports from all three tools.
- `requirements-dev.txt` — pinned analysis-tool versions.
