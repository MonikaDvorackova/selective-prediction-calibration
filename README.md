# Selective Prediction and Calibration

[![CI](https://github.com/MonikaDvorackova/selective-prediction-calibration/actions/workflows/ci.yml/badge.svg)](https://github.com/MonikaDvorackova/selective-prediction-calibration/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey.svg)](LICENSE)

## Overview

Reports Brier score, 10-bin expected calibration error, and risk at multiple coverage thresholds. Useful for deciding when a model should abstain or defer to a human.

## Quickstart

```sh
python3 main.py
```

## Verification

```sh
python3 -m unittest discover -v
```

## Scope and limitations

Descriptive metrics; no confidence intervals or independent calibration protocol.

## Portfolio

Part of the [engineering prototype collection](https://github.com/MonikaDvorackova/MonikaDvorackova/blob/main/ENGINEERING.md).
