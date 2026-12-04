#!/bin/sh
# Sourced by every script in bin/.

log() {
    printf '%s %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$*" >&2
}

require_dir() {
    if [ ! -d "$1" ]; then
        log "missing directory: $1"
        exit 1
    fi
}
