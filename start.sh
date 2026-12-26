#!/usr/bin/env bash
cd "$(dirname "$0")" && python serve.py "${1:-8790}"
