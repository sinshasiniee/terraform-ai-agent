import llm
import module_tool
from terraform_generator import generate_terraform

def main():
    try:
        user_request = llm.get_Infastructure_Json()
    except Exception as e:
        print("Error occurred while fetching infrastructure JSON:")
        print(e)
        return

    resource_type = user_request.resource_type
    
    if not resource_type:
            print("No resource type provided in the infrastructure request.")
            return
    
    module_info = module_tool.search_terraform_modules(resource_type)
    
    if module_info is None:
            print(f"No approved module found for {resource_type}")
            return
    
    
    print(module_info)

    
    user_request = validate_and_add_missing_fields(user_request,module_info)

    result = generate_terraform(user_request,module_info)

    print("\nGenerated Terraform:\n")
    print(result)


def validate_and_add_missing_fields(user_request,module_info):      

    missing_fields = validate_user_request(user_request, module_info)
    while missing_fields:
        for field in missing_fields:

            variable_info = module_info["variables"][field]
            value = get_user_value(field,variable_info)
            setattr(user_request, field, value)

        missing_fields = validate_user_request(user_request, module_info)
    return user_request
    

        
def validate_user_request(user_request, module_info):
    required_fields = module_info["required_inputs"]

    missing_fields = [
        field for field in required_fields
         if not getattr(user_request, field)
    ]
    return missing_fields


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


if __name__ == "__main__":
    main()