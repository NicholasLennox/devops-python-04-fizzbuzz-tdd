# FizzBuzz Test-Driven Development Example

This repository demonstrates a small example of **Test-Driven Development (TDD)** using Python and pytest.

The goal is not the FizzBuzz problem itself. Instead, the repository illustrates how tests can guide the development of behaviour step by step.

Unlike the previous validation example, where tests verified existing functions, this project shows how tests can be written **before the implementation** and used to drive the design of the code.

## The FizzBuzz Rules

The program follows the classic FizzBuzz rules:

* If a number is divisible by **3**, return `"Fizz"`
* If a number is divisible by **5**, return `"Buzz"`
* If a number is divisible by **both 3 and 5**, return `"FizzBuzz"`
* Otherwise return the **number as a string**

This example also introduces a small validation rule:

* The input must be a **positive integer**
* Invalid inputs should raise a `ValueError`

## What This Repository Demonstrates

This project illustrates the **Red–Green–Refactor workflow** used in Test-Driven Development.

### Red

Write a test that describes a new behaviour.

Since the code does not yet implement that behaviour, the test fails.

### Green

Write the simplest possible code that makes the test pass.

### Refactor

Improve the implementation while keeping all tests passing.

This cycle repeats as new rules are introduced.

## Development Flow

The implementation grows incrementally through a sequence of tests.

Typical progression:

1. Return a number as a string
2. Add the **Fizz** rule
3. Add the **Buzz** rule
4. Add the **FizzBuzz** rule
5. Add **input validation**

Each step introduces a new test and then updates the implementation to satisfy that test.

By the end of the process, the behaviour of the function is fully described by the test suite.

## Why This Example Matters

Test-Driven Development encourages developers to think about behaviour before implementation.

Instead of writing a large block of code and testing afterward, behaviour is introduced gradually and verified continuously.

This approach provides several benefits:

* Smaller, safer changes
* Clear behavioural specifications
* Immediate feedback when something breaks

For these reasons, many teams use TDD or similar workflows when developing critical parts of a system.
