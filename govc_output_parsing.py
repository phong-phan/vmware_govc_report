import csv
import re

# Input/output file paths
input_file = "govc_output.txt"
output_file = "vm_inventory.csv"

# Define the fields in the order shown in sheet
fields = [
    "Name",
    "Path",
    "Guest name",
    "Memory",
    "CPU",
    "Power state",
    "IP address"
]

# Init vars
vms = []
current_vm = {}

# Read and parse line by line
with open(input_file, "r") as infile:
    for line in infile:
        line = line.strip()
        if not line:
            continue
        # Each new "Name:" starts a new VM entry
        if line.startswith("Name:"):
            if current_vm:  # Save previous VM before starting new one
                vms.append(current_vm)
                current_vm = {}
            current_vm["Name"] = line.split(":", 1)[1].strip()
        # Extract other attributes
        elif ":" in line:
            key, value = map(str.strip, line.split(":", 1))
            if key in fields:
                current_vm[key] = value
    # Append the last VM
    if current_vm:
        vms.append(current_vm)

# Write to CSV
with open(output_file, "w", newline="") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fields)
    writer.writeheader()
    for vm in vms:
        writer.writerow({field: vm.get(field, "") for field in fields})

print(f"Parsed {len(vms)} VMs and wrote output to {output_file}")
