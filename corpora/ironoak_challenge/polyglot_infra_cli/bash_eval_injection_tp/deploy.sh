#!/usr/bin/env bash
run_hook() {
  local user_hook="$1"
  eval "$user_hook"
}
run_hook "$1"
