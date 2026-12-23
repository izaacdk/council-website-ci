# Council Website CI

[![Council Website CI](https://github.com/izaacdk/council-website-ci/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/izaacdk/council-website-ci/actions)

I built a continuous integration (CI) workflow for a fictional council housing repairs page. On every push, GitHub Actions runs a Python script to catch changes to the page title, main heading and language declaration.

## What the script checks

[check.py](check.py) reads [index.html](index.html) and looks for these exact strings in order.

| Check | Expected HTML |
| --- | --- |
| Page title | `<title>Housing repairs</title>` |
| Main heading | `<h1>Report a repair</h1>` |
| Page language (British English) | `<html lang="en-GB">` |

The script stops at the first missing string, prints it and exits with code `1`. If all three strings are present, it prints `All checks passed` and exits with code `0`.

## How I tested the workflow

I used AI to draft the initial Python script and GitHub Actions workflow. I then tested the failure cases and extended the script myself.

- **[Heading check](https://github.com/izaacdk/council-website-ci/pull/1)** — I deliberately changed “Report a repair” to “Home”. The GitHub Actions log identified the missing heading. I restored it on a separate branch and verified that the checks passed before merging the fix.
- **[Language check](https://github.com/izaacdk/council-website-ci/pull/3)** — I added the `en-GB` requirement to the Python list. The existing loop picked it up and flagged the page’s original `lang="en"` declaration. I updated the HTML to `lang="en-GB"` and confirmed that the checks passed.

After accidentally pushing the incorrect heading directly to `main`, I set up branch protection. Changes to `main` now require a pull request and a passing `test` check.

## Running locally

The [GitHub Actions workflow](.github/workflows/ci.yml) uses Python 3.13 on Ubuntu. The script uses only the Python standard library. Run this command from the repository root.

```bash
python check.py
```

To reproduce the language failure, change `lang="en-GB"` to `lang="en"` in a local copy of `index.html` and run the script again. You should see the following message.

```text
Missing: <html lang="en-GB">
```

Restore `lang="en-GB"` and rerun the script to confirm that all three checks pass.

## Limitations and next steps

The script checks the HTML file in the repository. It does not monitor a live website or test whether a resident can submit a repair request.

Exact string matching can reject valid HTML. For example, adding another attribute to the opening `<html>` tag would cause the language check to fail. A useful next step would be to parse the HTML and check the `lang` attribute directly. Other improvements could include accessibility checks, broken link detection and automated deployment after the checks pass.
