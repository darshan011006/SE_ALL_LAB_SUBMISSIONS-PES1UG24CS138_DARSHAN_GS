# Reflection

**Student:** Darshan GS  
**SRN:** PES1UG24CS138  
**Section:** C

The supplied handout asks for reflection answers but does not include the exact question text. These four responses cover the learning outcomes described in the handout.

## 1. How does static code analysis help alongside running a program?

Static analysis checks source code without executing it. In this lab, Pylint highlighted maintainability and correctness risks, Flake8 identified style and unused-variable problems, and Bandit identified unsafe shell use. Running the starter exposed behavior that the tools did not fully describe: the scheduler accepted a reversed time slot and still stored a conflicting booking. I needed both approaches to understand the full set of problems.

## 2. Which finding was most important, and why?

The shell command in the conflict logger was the most serious security finding. It combined a file path with a shell command, so a crafted path could change what the shell executed. Writing to the log directly with Python removed the shell boundary and made the file handling easier to reason about.

## 3. How did the tools change the implementation?

The findings led me to remove the mutable default list and broad exception handler, manage files with context managers, and clean up naming, documentation, and unused variables. While reviewing the scheduler behavior, I also added validation that the tools did not fully capture: time slots must be ordered and within range, rooms cannot have overlapping bookings, and equipment must be available before stock is deducted. The state now belongs to a `RoomScheduler` instance instead of module-level globals.

## 4. What are the limits of static analysis, and what should happen next?

Static analysis cannot decide every business rule or prove that the scheduler behaves correctly for every input. For example, the original tools did not explain that a reversed slot produced a negative duration or that a detected room conflict was still accepted. Manual review and running the program were needed to see those behaviors. In a larger project, I would add automated tests for valid and invalid time slots, overlaps, equipment shortages, cancellation, and JSON export, and keep the three analyzers in the development workflow.
