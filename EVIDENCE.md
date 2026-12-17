# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: b9c3648a3ae4f794f3222fdc813cbbd3d909a6db
- Reused lab files: calculator.py, test_calculator.py,
  check.sh and .github/workflows/ci.yml. The original
  calculator functions and tests were retained, while
  the CI workflow was adapted to run the common check
  script for the coursework extension.
- Feature branch and PR: coursework
Target branch: main
Pull request: https://github.com/saad-afk162/calculator/pull/8
Title: Extend calculator with CSV batch processing
Evidence: evidence/18-pull-request.png
- Self-review: 
I reviewed the changed files using GitHub's files changed tab. In there i had checked the batch calculator implementation, additional tests, CI workflow, pre commit hook and 
documentation which confirmed all 19 tests had passed. There was no issues identified during the self review. Evidence: evidence/19-pull-request-review.png

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R1 and R5 — test_batch_calculator.py::test_batch_addition

- Expected result and actual failure: 
Expected Result: ("OK", 9, "")

Actual Result: NotImplementedError

- Before/fix commits: 
Before: ff8faeaeab09c9d5c4c221065e1bd46c68b5b7a4
After: bdb4cc87b4ae987605241e73436c0a690f52eb5c

- Failing/passing local runs: 
Command: python3 -m pytest -v

Before: 1 Failed 6 Passed
Evidence: evidence/local-before.txt

After: 0 Failed 7 Passed
Evidence: evidence/local-after.txt

- Failing/passing CI runs: 
Failing CI run #16:
https://github.com/saad-afk162/calculator/actions/runs/49049670801

Commit: ff8faeaeab09c9d5c4c221065e1bd46c68b5b7a4
Evidence:
evidence/05-ci-failure.png
evidence/06-failure-log.png
evidence/ci-before.txt

Passing CI run #17:
https://github.com/saad-afk162/calculator/actions/runs/49070267181

Commit: bdb4cc87b4ae987605241e73436c0a690f52eb5c
Evidence:
evidence/12-ci-success.png
evidence/13-ci-success-log.png
evidence/ci-after.txt

- CI diagnosis: 
The CI workflow was triggered when the changes were pushed to the coursework branch. The tests job was done on a GitHub Linux runner. At first the run tests step failed because
of the NotImplementedError as i had not completed the batch calculation which led to 1 failed test and 6 passed tests. After i implemented the missing function, the CI workflow was 
triggered again and the 7 tests passed which proved that the first test failure had been resolved.

- Cause and implementation fix:
The process_calculation was incomplete which led to a NotImplementedError which meant the addition test failed. To fix this issue, i removed unnecessary white space, the function 
was made to validate the operations and convert the operands into numerical values. Error handling was also implemented to manage unsupported operations, invalid numbers and
division by zero. After this the function called the arithmetic function and returned the correct result. After the changes were made, all 7 tests passed which meant the 
original issue had been solved.

## 3. Repeatable checks and local hook

- Common check script: 
Script: check.sh
Local invocation: bash ./check.sh
CI invocation: bash ./check.sh
CI workflow: .github/workflows/ci.yml
Tracked hook: hooks/pre-commit

- Prerequisites and hook installation: 
Python version: 3.12.3
Testing dependency: pytest
Dependency file: requirements-dev.txt
Hook installation and setup: See README.md.

- Blocked commit attempt: 
### Blocked commit attempt

Commit hash before attempt:
ff8faeaeab09c9d5c4c221065e1bd46c68b5b7a4

Commands and output:

```
$ git rev-parse HEAD
ff8faeaeab09c9d5c4c221065e1bd46c68b5b7a4

$ git status --short
A  evidence/05-ci-failure.png
A  evidence/06-failure-log.png
A  evidence/before-commit.txt
A  evidence/ci-before.txt
A  hooks/pre-commit
?? YAML_Reader.py
?? hearth.yml
?? watch_deployment.py

$ git commit -m "Add pre-commit hook and CI failure evidence"

FAILED test_batch_calculator.py::test_batch_addition
NotImplementedError
1 failed, 6 passed in 0.10s

$ echo $?
1

$ git rev-parse HEAD
ff8faeaeab09c9d5c4c221065e1bd46c68b5b7a4
```

Evidence screenshots:
- evidence/07-hook-blocked-commit.png
- evidence/08-hook-failure-result.png

The hook automatically runs check.sh.
The addition test failed as the function for the calculation was not complete. 
The exit status of "1" prevented the commit.
The unchanged commit hash confirms that no new commits were made.

- Permitted commit after the fix:
### Permitted commit after the fix

```
$ git commit -m "Implement batch calculation and pass quality gate"

7 passed in 0.07s
QUALITY GATE PASSED
[coursework bdb4cc8] Implement batch calculation and pass quality gate

$ echo $?
0

$ git rev-parse HEAD
bdb4cc87b4ae987605241e73436c0a690f52eb5c
```

Evidence screenshots:
- evidence/10-hook-passed-commit.png
- evidence/11-hook-success-result.png

The pre-committed hook allowed the commit as all 7 tests passed one the calculation function was fixed.
The quality checks were successful as shown by the exit status of 0. 
The new commit hash meant that Git created a new commi, which differs from the last blocked attempt where the hash stayed the same.

- Hook limitations and independent CI checks:
The hook provides early feedback by deteting failing tests before a commit is created. Hooks are local and so are not automatically downloaded when a repository is cloned.
A developer can also bypass or disabled a local hook. CI must independently run the same quality gate to detect failures regardless of whether the local hook was used.

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: 
  - Normal Command: python3 batch_runner.py data/normal.csv results.csv
  - Mixed Command: python3 batch_runner.py data/mixed.csv mixed-results.csv
  - Normal Output: evidence/normal-results.csv
  - Mixed Output: evidence/mixed-results.csv
  - Mixed summary: evidence/mixed-summary.txt 
  - Mixed diagnostics: evidence/mixed-errors.txt
  - Screenshots:
    evidence/15-normal-batch.png
    evidence/16-mixed-batch-results.png
    evidence/17-mixed-batch-diagnostics.png

- Container build/run commands and image tag: 
Image tag: calculator-coursework:1.0

Build command:
docker build -t calculator-coursework:1.0 .

Normal batch command:
docker run --rm -v "$PWD/data:/data:ro" -v "$PWD/container-output:/output" calculator-coursework:1.0 /data/normal.csv /output/normal-results.csv

Mixed batch command:
docker run --rm -v "$PWD/data:/data:ro" -v "$PWD/container-output:/output" calculator-coursework:1.0 /data/mixed.csv /output/mixed-results.csv

Container evidence:
evidence/23-container-build.png
evidence/24-container-normal.png
evidence/25-container-mixed.png
evidence/26-container-verification.png
evidence/container-normal-results.csv
evidence/container-mixed-results.csv
evidence/container-mixed-summary.txt
evidence/container-mixed-errors.txt

- Input/output transfer: 
The host data directory is mounted as /data inside the container which allows the calculator to access the input CSV files. The :ro option makes the directory read only which prevents 
modifications to the original input files. The container-output directory is mounted as /output which allowed the generated CSV files to remain accessible on the host after the
container is removed.

- Mixed-run interpretation: 
8 records had been processed with 4 failing and 4 succeeding. Record 2 failed as it tried to divide by 0 for which the calculator correctly returned DIVISION_BY_ZERO. Record 3 
succeeded by returning 20.0. Records 6 and 7 also succeeded. This demonstrates that invalid calculations do not interrupt the remaining batch processing and 
all three expected error codes were correctly reported.

The normal container batch successfully processed all six records with no errors. The mixed container batch processed eight records, with four successful calculations and four 
correctly handled errors. Both the native and container CSV outputs were compared using the diff command, which showed no differences. The mixed CSV comparison returned an exit
status of 0, confirming that the results were identical.

- Python version and Docker environment:
Native Python version: 3.12.3
Container Python version: 3.12.16
Base image: docker.io/library/python:3.12-slim
Container engine: Podman 4.9.3 using Docker CLI emulation
Operating system: Ubuntu 24.04 Linux (amd64)

## 5. Container checks in CI during development

- Checked-out source commit and CI run:
Commit hash: 46e8975b95747c45a8330083c3999a56ed2d5448
Branch: coursework-smoke
Workflow: Calculator CI #28
Trigger: Push
Job: tests
CI status: Success
CI URL:
https://github.com/saad-afk162/calculator/actions/runs/49972456095/job/154033764950

Evidence files:
evidence/29-ci-smoke-success.png
evidence/30-ci-smoke-steps.png
evidence/31-ci-smoke-log.png
evidence/ci-smoke-log.txt

- Test gate, image build and smoke-test outcomes:
Test gate: All 19 tests passed.
Image build: Successful.
Image tag: calculator:ci
Smoke test: 4 records processed, 4 succeeded, 0 failed.
The actual output matched the expected output.

- Smoke fixture and expected-output check:
Script: smoke_check.sh
Input: data/smoke.csv
Expected output: data/smoke-expected.csv
Actual output: container-output/smoke-results.csv
The diff command compares the actual and expected CSV files.

Local evidence:
evidence/27-local-smoke-test.png
evidence/28-smoke-script-passed.png

- Failure handling:
Any failed tests would prevent the container build from running. Any incorrect or missing CSV output causes the DIFF command to fail. set -e stops the smoke check script
when a command fails which causes CI to fail.

## 6. Reproduction notes

- Checkout tested during development: 43991367e85e0198fcaceb63a2178272476f46e8
- Documented setup and commands tried: README.md, university Python environment, bash ./check.sh and hook installation commands
- Outcome and any limitations: 	All 19 tests passed in 0.17 seconds. The installed hook also passed all 19 tests in 0.06 seconds. Both returned exit status 0. The university
 environment was used rather than a newly created virtual environment.

Evidence:
evidence/21-fresh-checkout-tests.png
evidence/22-fresh-checkout-hook.png

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.

