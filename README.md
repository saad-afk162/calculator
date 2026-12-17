# Calculator
A Python 3 calculator used from the Terminal, built step by step in SCCM4910.
## What it will do
Add, subtract, multiply and divide two numbers; display the result.
## How to run it
Run: python3 calculator.py
Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer.

## Running the calculator

Python 3 is required.

Run the calculator using:

./run.sh

Example test:
First number: 6
Operator: *
Second number: 7
Expected result: Result: 42.0

Press Ctrl+C to stop the calculator.

## Testing the calculator

Python 3.12 is required.

The testing dependency is pytest, listed in requirements-dev.txt.

Activate the SCCM4910 environment:

source /opt/python-venv/sccm-4910/bin/activate

Run the quality gate:

bash ./check.sh

Expected result: 19 passed and QUALITY GATE PASSED.

Exit status 0 means all tests passed.
A non-zero exit status means the quality gate failed.

Check the exit status immediately after running:

echo $?

The existing ./run.sh command can still be used
to run the calculator.

## Coursework extension 
I am extending my calculator to process any calculations from CSV files

## Acceptance Criteria 
The calculator must be able to successfully perform addition, subtraction, multiplication and division.
The calculator must accept positive numbers, negative numbers, decimals and zero when valid.
Any unsupported operations and invalid numbers should be handled without the calculator crashing.
Division by 0 must return a valid error.
Unnecessary whitespace around inputs should be removed.
THe calculator must continue processing calculations even after finding an invalid calculation.
The calculator must remain functional.

## Reused material
The original calculator.py and test_calculator.py files have been reused.
Any current shell scripts and GitHub Actions workflows will be adapted to meet the requirements of the coursework.
The supplied coursework scaffold, including batch_calculator.py, batch_runner.py and the data folder has been taken from the student pack.
The EVIDENCE.md template will be used to record development, testing and verification evidence..

## Fresh checkout setup

Python 3.12, Git, Bash and pytest are required to run the
calculator and its automated tests.

After cloning the repository, open a terminal in the
calculator repository and create a Python virtual environment:


python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-dev.txt


Alternatively, on the university Linux computers, activate
the existing SCCM4910 Python environment:


source /opt/python-venv/sccm-4910/bin/activate


Run the quality gate using:


bash ./check.sh


The expected result is 19 passed tests and QUALITY GATE PASSED.
An exit status of 0 means success, while a non zero exit
status means failure.


## Pre-commit hook installation

To install and enable the pre commit hook after cloning
the repository, run the following commands from the
repository's root directory:

cp hooks/pre-commit .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit

The first command copies the tracked hook into Git's local
hooks directory. The second command gives the hook executable
permission.

The pre-commit hook automatically runs the quality gate before
a commit is created. If all tests pass, the commit is allowed.
If any tests fail, the commit is blocked.

The hook must be installed again after cloning the repository
because Git does not automatically copy locally installed hooks.

## Running the calculator in a container

Build the container image:

docker build -t calculator-coursework:1.0 .

Create a folder to store the output files:

mkdir -p container-output

Run the normal batch:

docker run --rm -v "$PWD/data:/data:ro" -v "$PWD/container-output:/output" calculator-coursework:1.0 /data/normal.csv /output/normal-results.csv

Run the mixed batch:

docker run --rm -v "$PWD/data:/data:ro" -v "$PWD/container-output:/output" calculator-coursework:1.0 /data/mixed.csv /output/mixed-results.csv

View the output files:

cat container-output/normal-results.csv
cat container-output/mixed-results.csv

The container uses Python 3.12 and was tested using Podman 4.9.3 through Docker CLI emulation.

The input directory is read only and the output files are saved in the container output directory. The output files remain accessible after the container is removed.

The normal batch produced 6 successful calculations. The mixed batch produced 4 successful calculations and 4 expected errors. Both container outputs matched the native outputs.

## Container smoke check

Build the image used for the smoke check:

docker build -t calculator:ci .

Run the smoke-check script:

bash ./smoke_check.sh

The smoke check runs a small batch inside the container and compares the generated CSV with the expected results.

GitHub Actions runs the tests, builds the container image and runs the smoke check in the same job.

