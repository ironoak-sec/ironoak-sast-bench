#!/usr/bin/env bash
run_hook() {
  case "$1" in
    build) make build ;;
    test)  make test ;;
    *)     exit 1 ;;
  esac
}
run_hook "$1"
