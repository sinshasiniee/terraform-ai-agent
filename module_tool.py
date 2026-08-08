import os

from module_parser import parse_variables


MODULES_PATH = "company_modules"

#Find module path based on resource type, finds required Inputs and also creates a dictionary of variables with their details which is then used as moduleInfo in main.py
def search_terraform_modules(resource_type):

    module_path = os.path.join(
        MODULES_PATH,
        resource_type
    )

    variables_file = os.path.join(
        module_path,
        "variables.tf"
    )

    if not os.path.exists(variables_file):
        return None

    variables = parse_variables(variables_file)

    required_inputs = [
        name
        for name, details in variables.items()
        if details["required"]
    ]

    return {
        "module": f"company-{resource_type}",
        "source": f"git::https://company-git/terraform-aws-{resource_type}.git",
        "variables": variables,
        "required_inputs": required_inputs
    }