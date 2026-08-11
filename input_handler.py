def get_user_value(field, variable_info):

    variable_type = variable_info["type"]
    description = variable_info.get("description")

    if description:
        print(f"\n{description}")

    if variable_type == "list(string)":

        value = input(
            f"Enter {field} (comma separated): "
        )

        return [
            item.strip()
            for item in value.split(",")
            if item.strip()
        ]

    if variable_type == "map(string)":

        result = {}

        print(f"Enter {field} as key=value")
        print("Press Enter on an empty line when finished.")

        while True:

            line = input()

            if not line:
                break

            key, value = line.split("=", 1)

            result[key.strip()] = value.strip()

        return result

    return input(f"Enter {field}: ")