#!/usr/bin/env bash

# Exit if any command fails
set -e  # Exit if any command fails

# Step1: Gathering data
bash ./vm_inventory.sh

# Step 2: Transforming data
python3 ./govc_output_parsing.py
