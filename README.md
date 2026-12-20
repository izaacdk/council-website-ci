# Council Website CI

[![Council Website CI](https://github.com/izaacdk/council-website-ci/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/izaacdk/council-website-ci/actions)

## Overview

A practical DevOps learning project demonstrating continuous 
integration through automated testing of a fictional local 
council housing repairs webpage.

The project uses Python and GitHub Actions to detect unintended 
changes to important webpage content.

## Technologies

- Python 3.13
- Git and GitHub
- GitHub Actions
- YAML
- HTML
- Ubuntu Linux

## How it works

1. A code change is pushed to the repository.
2. GitHub Actions starts an Ubuntu runner.
3. The repository is checked out.
4. Python is configured.
5. The automated validation script runs.
6. The workflow reports whether the checks passed or failed.

## Automated checks

The Python script validates the presence of:

- The expected webpage title.
- The expected primary heading.

If either is missing, the script returns exit code 1, 
causing the CI workflow to fail.

## Troubleshooting exercise

I deliberately introduced an incorrect webpage heading 
to verify that the automated checks could detect errors.

I then:

- Investigated the failed GitHub Actions workflow.
- Reviewed the logs to identify the missing heading.
- Created a separate branch to implement the fix.
- Opened a pull request.
- Verified that automated checks passed.
- Merged the fix into the main branch.
- Confirmed that the subsequent workflow passed.

## Running locally

From the repository directory, with Python installed:

```bash
python check.py
```

## Limitations and future improvements

The current checks validate exact HTML strings. Future
improvements could include:

- HTML parsing and validation.
- Automated accessibility testing.
- Broken link detection.
- Automated deployment after successful testing.

## Project purpose

I created this project with AI assistance to develop my 
understanding of continuous integration, version control, 
automated testing and troubleshooting within a DevOps workflow.
