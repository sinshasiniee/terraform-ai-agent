#Generate Terraform based on User request and type from variable.tf which is passed as module_info
def generate_terraform(user_request, module_info):

    module_name = user_request.service_name
    source = module_info["source"]
    variables = module_info["variables"]

    lines = [
        f'module "{module_name}" {{',
        f'  source = "{source}"'
    ]

    for field in variables:

        value = getattr(user_request, field, None)

        if value is None or value == "" or value == [] or value == {}:
            continue

        if isinstance(value, str):
            lines.append(f'  {field} = "{value}"')

        elif isinstance(value, list):
            values = ", ".join(
                f'"{item}"'
                for item in value
            )
            lines.append(f'  {field} = [{values}]')

        elif isinstance(value, dict):
            lines.append(f'  {field} = {{')

            for key, item in value.items():
                lines.append(
                    f'    {key} = "{item}"'
                )

            lines.append('  }')

    lines.append('}')

    return "\n".join(lines)