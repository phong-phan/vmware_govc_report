# VM Status Report Generator:

This project helps to quickly create a **CSV report** about VM status in your VMware Cluster.

---

## Prerequisites:

* **`govc`** (a vSphere CLI built on top of govmomi)
* vSphere 7.0 and higher.

---

## Authentication Setup:

You must define authentication information directly in your running shell or in your `.bashrc`/`.zshrc` file.

```bash
export GOVC_URL="[https://yourvcenter.corp.com/sdk](https://yourvcenter.corp.com/sdk)"
export GOVC_USERNAME="account_id"
export GOVC_PASSWORD="account_password"
export GOVC_INSECURE=1 # Set this to 1 if you use a self-signed certificate
```


# Project structure:

```bash
.
├── govc_output_parsing.py : Parsing output of the govc_output.txt file into .csv format
├── run.sh                 : Run file for this project
└── vm_inventory.sh        : Bash script that use govc to connect to vCenter and get information, you can add or remove the fields you want to get by editing the grep command

```

# Usage:

```bash 
# This command will run the vm_inventory.sh and the govc_output_parsing.py files:
bash ./run.sh
```

# Output:
![govc_output](./readme_images/govc_output.png)

![vm_inventory](./readme_images/vm_inventory.png)
