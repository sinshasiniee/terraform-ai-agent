def validate_module_requirements(user_request, module_info):

    errors = []

    for field, variable in module_info["variables"].items():

        value = getattr(user_request, field, None)

        if variable["required"]:
            if value is None or value == "" or value == [] or value == {}:
                errors.append(
                    f"{field} is required"
                )
                continue

        if value is None or value == "" or value == [] or value == {}:
            continue

        variable_type = variable["type"]

        if variable_type == "string":
            if not isinstance(value, str):
                errors.append(
                    f"{field} must be a string"
                )

        elif variable_type == "list(string)":
            if not isinstance(value, list):
                errors.append(
                    f"{field} must be a list of strings"
                )

            elif not all(
                isinstance(item, str)
                for item in value
            ):
                errors.append(
                    f"{field} must contain only strings"
                )

        elif variable_type == "map(string)":
            if not isinstance(value, dict):
                errors.append(
                    f"{field} must be a map"
                )

            elif not all(
                isinstance(key, str) and isinstance(item, str)
                for key, item in value.items()
            ):
                errors.append(
                    f"{field} must contain string keys and values"
                )

    return errors

#Parse user value based on the variable type and return the parsed value. If the variable type is not recognized, return the value as is.
def get_user_value(field, variable_info):

    variable_type = variable_info["type"]
    print(f"\n{variable_info['description']}")

    value = input(f"Enter {field}: ")

    if variable_type == "list(string)":
        return [
            item.strip()
            for item in value.split(",")
            if item.strip()
        ]

    if variable_type == "map(string)":
        result = {}

        while True:
            line = input("Enter key=value (blank to finish): ")

            if line == "":
                break

            key, value = line.split("=", 1)
            result[key.strip()] = value.strip()

        return result

    return value