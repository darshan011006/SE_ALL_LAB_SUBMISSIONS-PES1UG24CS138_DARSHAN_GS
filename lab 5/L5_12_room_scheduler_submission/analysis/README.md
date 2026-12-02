# Static Analysis Reports

**Student:** Darshan GS  
**SRN:** PES1UG24CS138  
**Section:** C

The `before/` reports were generated from the assigned starter script at upstream commit `6bce27513c75c5750f1f907e90a97c9ed7907418`. The `after/` reports were generated from the completed `scheduler_system.py`.

## Toolchain

- Python 3.11.7
- Pylint 4.1.3
- Bandit 1.9.4
- Flake8 7.5.0

## Results

| Tool | Before | After |
|---|---|---|
| Pylint | 5.60/10 | 10.00/10 |
| Bandit | One High and one Low finding | No issues identified |
| Flake8 | 13 diagnostics | No diagnostics |

To regenerate reports from the project directory:

```bash
pylint --persistent=n scheduler_system.py
bandit -r scheduler_system.py
flake8 scheduler_system.py
```

`--persistent=n` keeps Pylint from writing cache files outside the project.
