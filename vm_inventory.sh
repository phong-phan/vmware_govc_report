#!/bin/bash

# Configuration Variables
DATACENTER_NAME="ILTS"
VCENTER_PATH="/$DATACENTER_NAME/vm"
OUTPUT_FILE="govc_output.txt"
GREP_PATTERN='Name:\|Path\|Guest name\|Memory\|CPU:\|Power state\|IP address'

echo "Starting VM inventory collection..."
echo "Searching path: ${VCENTER_PATH}"
echo "Saving output to: ${OUTPUT_FILE}"

govc find "${VCENTER_PATH}" -type m | \
    # Gather information about VM
    xargs -I{} govc vm.info {} | \
    grep "${GREP_PATTERN}" > "${OUTPUT_FILE}"

if [ $? -eq 0 ]; then
    echo "Collection complete! VM information is saved in ${OUTPUT_FILE}"
else
    echo "An error occurred during the collection process."
fi
