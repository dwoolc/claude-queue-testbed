# claude-queue-testbed

A minimal Python project used for smoke-testing ClaudeQueue. Contains a simple calculator module with intentional bugs that ClaudeQueue's automated Claude Code invocation should detect and fix.

## Usage

```bash
pytest test_calculator.py
```

## Purpose

This repo exists solely as a target for ClaudeQueue integration testing. It should always have a known, fixable bug on `main` so that ClaudeQueue can exercise its full pipeline: detect → investigate → fix → branch → PR.
