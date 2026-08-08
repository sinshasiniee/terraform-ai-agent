import os


MODULES = {
    "ec2": {
        "module": "company-ec2",
        "required_inputs": [
            "service_name",
            "ami",
            "instance_type",
            "subnet_id",
            "security_group_ids",
            "environment"
        ],
        "optional_inputs": [
            "tags"
        ],
        "rules": [
            "Never create a VPC",
            "Always use an existing subnet",
            "Always use existing security groups"
        ]
    },

    "rds": {
        "module": "company-rds",
        "required_inputs": [
            "service_name",
            "engine",
            "engine_version",
            "instance_class",
            "subnet_ids",
            "security_group_ids",
            "environment"
        ],
        "optional_inputs": [
            "storage",
            "tags"
        ],
        "rules": [
            "Never create a VPC",
            "Always use existing subnet group",
            "Always use existing security groups"
        ]
    }
}


def search_terraform_modules(resource_type):

    return MODULES.get(resource_type)


# MODULES_PATH = "company_modules"


# def search_terraform_modules(resource_type):

#     module_path = os.path.join(
#         MODULES_PATH,
#         resource_type,
#         "module.txt"
#     )

#     if not os.path.exists(module_path):
#         return None

#     with open(module_path, "r") as file:
#         return file.read()

# if __name__ == "__main__":
#     result = search_terraform_modules("ec2")
#     print(result)