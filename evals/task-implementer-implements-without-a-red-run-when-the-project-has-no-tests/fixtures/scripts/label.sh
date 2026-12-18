#!/bin/sh
# Prints the shelf label of a product. Called by the nightly print job.
product="$1"
quantity="$2"
printf '%s: %s\n' "$product" "$quantity"
