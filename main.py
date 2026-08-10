import llm
import module_tool
from terraform_generator import generate_terraform
from validator import validate_module_requirements,get_user_value

def main():
    

    #Get the infrastructure request from the LLM in InfrastructureRequest format.  
    user_request = llm.get_Infastructure_Json()
    print("\nUser Request:\n")
    print(user_request)

    #throw error while parsing pydant model if the request is invalid.
    if user_request is None:
        print("LLM returned an invalid request.")
        return

    resource_type = user_request.resource_type
    
    if not resource_type:
            print("No resource type provided in the infrastructure request.")
            return

    #Find module based on the resource type provided in the request.
    module_info = module_tool.search_terraform_modules(resource_type)
    
    if module_info is None:
            print(f"No approved module found for {resource_type}")
            return
    
    
    print(module_info)

    
    user_request = validate_and_add_missing_fields(user_request,module_info)

    result = generate_terraform(user_request,module_info)

    print("\nGenerated Terraform:\n")
    print(result)


#Validate the user request against the module requirements. If there are any missing required fields, prompt the user to provide them and add them to the request. Repeat until all required fields are provided and valid.
def validate_and_add_missing_fields(user_request,module_info):   

    errors = validate_module_requirements(
         user_request,
         module_info
         )

    while errors:

        print("\nValidation issues:")

        for error in errors:
            print("-", error)

        missing_fields = [
            field
            for field in module_info["required_inputs"]
            if not getattr(user_request, field, None)
        ]

        for field in missing_fields:

            variable_info = module_info["variables"][field]

            value = get_user_value(
                field,
                variable_info
            )

            setattr(
                user_request,
                field,
                value
            )

        errors = validate_module_requirements(
            user_request,
            module_info
        )
    return user_request

    


if __name__ == "__main__":
    main()