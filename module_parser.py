import re

#read all info from variables.tf
def parse_variables(file_path):

    with open(file_path, "r") as file:
        content = file.read()

#Using regex to find all variable blocks and extract their names, types, descriptions, and whether they are required (i.e., do not have a default value).
#Not a best practice to use regex for parsing complex languages like HCL
    blocks = re.findall(
        r'variable\s+"([^"]+)"\s*\{(.*?)\}',
        content,
        re.DOTALL
    )

    variables = {}

    for name, body in blocks:

        type_match = re.search(
            r'type\s*=\s*([^\n]+)',
            body
        )

        description_match = re.search(
            r'description\s*=\s*"([^"]*)"',
            body
        )

        has_default = re.search(
            r'default\s*=',
            body
        )

        variables[name] = {
            "type": type_match.group(1).strip()
                if type_match else None,

            "description": description_match.group(1)
                if description_match else None,

            "required": not bool(has_default)
        }

    return variables


# def get_required_variables(file_path):

#     with open(file_path, "r") as file:
#         content = file.read()

#     blocks = re.findall(
#         r'variable\s+"([^"]+)"\s*\{(.*?)\}',
#         content,
#         re.DOTALL
#     )

#     required_variables = []

#     for name, body in blocks:

#         if "default" not in body:
#             required_variables.append(name)

#     return required_variables




if __name__ == "__main__":

    variables = get_required_variables(
        "company_modules/ec2/variables.tf"
    )

    print(variables)