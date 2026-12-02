# Lab 6: Code and Branch Coverage (Cloud Storage Tier)

Line and branch coverage tests for `cloud_storage_tier.py`.

## Results

| Suite | Tests | Coverage of `cloud_storage_tier.py` |
|---|---:|---|
| Code coverage | 7 passed | 100% |
| Branch coverage | 8 passed | 100% |

## Files

- [Submission archive](L6_L7_12_cloud_storage_tier_submission.zip): source, test suites and coverage reports (also includes a Lab 7 folder).
- [Git history bundle](L6_L7_12_cloud_storage_tier_history.bundle)
- [Student handout](Lab_6_Code&BranchCoverage_Student_Handout.pdf)
- [Repository assignment list](Lab-6-7-Repo-Assignment-%20C-Sec.pdf)

## Run the tests

From this folder:

```bash
unzip L6_L7_12_cloud_storage_tier_submission.zip -d submission
cd submission
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
cd "Lab 6"
../.venv/bin/coverage run -m pytest CodeCoverageTest_cloud_storage_tier.py
../.venv/bin/coverage report -m --include=cloud_storage_tier.py
../.venv/bin/coverage run --branch -m pytest BranchCoverageTest_cloud_storage_tier.py
../.venv/bin/coverage report -m --include=cloud_storage_tier.py
```
