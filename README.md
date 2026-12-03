Solving advent of code 2026 as in good old days using python

## Setup

Setup requires uv installed on your machine

```sh
uv tool install copier
uv venv && source .venv/bin/activate && uv pip install advent-of-code-data
# Place your advent of code session token from browser cookies to ~/.config/aocd/token
```

## Init new day puzzle template

```sh
copier copy template ./  && uv pip install -U advent-of-code-data
```
