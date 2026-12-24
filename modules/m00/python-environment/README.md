# Virtual Environment and Pinned Dependencies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Create a virtual environment and install pytest from the hashed lock

## Prerequisites

[Why Test Software](../why-test/README.md), Git, Python 3.12 and an internet connection to download the packages.

## Concepts

A virtual environment is a folder with its own Python packages. What you install there does not change your system or your other projects.

A pinned dependency has an exact version. This guide goes one step further: the file `requirements/runtime.txt` is a lock. It lists every package, including the ones that pytest needs, with an exact version and the hashes of the files. A hash is a fingerprint: if the downloaded file is not the one that was recorded, pip refuses to install it.

This matters for tests because a result should change only when your code changes, not because a tool was updated overnight.

## Examples

Download the guide and enter its folder:

```bash
git clone https://github.com/RamonRDR/software-testing-study-guide.git
cd software-testing-study-guide
```

Create and activate the environment on Linux:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

On Windows, in PowerShell:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the lock, enter the project folder and run the tests of its rules. From here on, every command of the guide runs in the `stockroom` folder, with the environment active:

```bash
python -m pip install --require-hashes --only-binary :all: -r requirements/runtime.txt
cd stockroom
python -m pytest --version
python -m pytest -q tests/test_rules.py
```

## Expected results

The version is the one in the lock, and the 28 tests of the stock rules pass. The time changes on each run:

```text
$ python -m pytest --version
pytest 9.2.0
```

```text
$ python -m pytest -q tests/test_rules.py
............................                                             [100%]
28 passed in 0.03s
```

## Common errors

"No module named pytest": the environment is not active, or the installation did not finish. Activate it again in each new terminal. Using another Python version: the guide is tested with Python 3.12. "Activate.ps1 cannot be loaded": PowerShell blocks scripts; run `Set-ExecutionPolicy -Scope Process RemoteSigned` and try again, which is valid only for that window. Writing `pytest` alone may start another installation; `python -m pytest` always uses the active environment.

## Safety

Installing a package runs other people's work on your machine. The hashes guarantee that you receive the same files that this guide recorded, not that those files are free of defects. Never use `sudo` to install packages.

## Guided activity

Ask pip to install pytest without giving its hash. The option `--dry-run` only simulates, so nothing changes in your environment:

```bash
python -m pip install --dry-run --force-reinstall --no-deps --require-hashes "pytest==9.2.0"
```

Did pip accept it? What does the message suggest, and why would copying that suggestion without checking be a bad habit? Compare with the [answer](../answers/README.md#virtual-environment-and-pinned-dependencies).

## Summary

One environment per project, exact versions and hashes: that way a test result depends on your code. Activate the environment, enter `stockroom` and run `python -m pytest -q`.

## Navigation

[Guide](../../../README.md) · [Previous: Why Test Software](../why-test/README.md) · [Next: The Stockroom Project](../the-stockroom-project/README.md)
