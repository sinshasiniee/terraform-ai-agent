import hcl2


def parse_variables(file_path):

    with open(file_path, "r") as file:
        terraform = hcl2.load(file)

    variables = {}

    for variable in terraform.get("variable", []):

        for name, config in variable.items():

            name = name.strip('"')

            variable_type = config.get("type")

            if isinstance(variable_type, str):
                variable_type = variable_type.strip('"')

                if variable_type.startswith("${") and variable_type.endswith("}"):
                    variable_type = variable_type[2:-1]

            description = config.get("description")

            if isinstance(description, str):
                description = description.strip('"')

            variables[name] = {
                "type": variable_type,
                "description": description,
                "default": config.get("default"),
                "required": "default" not in config
            }

    return variables