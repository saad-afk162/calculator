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

Python 3 is required.

The testing dependency is pytest, listed in requirements-dev.txt.

Activate the SCCM4910 environment:

source /opt/python-venv/sccm-4910/bin/activate

Run the quality gate:

./check.sh

Expected result: 5 passed and QUALITY GATE PASSED.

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
