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
- Reused lab files, tests and examples: Record calculator.py, test_calculator.py and any other lab files being reused.
- Feature branch and PR: Coursework
- Self-review: Unchanged for now.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R number, test file/function]
- Expected result and actual failure: [your explanation]
- Before/fix commits: [hashes]
- Failing/passing local runs: [commands, outcomes and saved log paths]
- Failing/passing CI runs: [URLs, matching commit hashes and saved files in evidence/]
- CI diagnosis: [event, runner, job, failed step and useful log message]
- Cause and implementation fix: [explain what changed and why]

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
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

- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
