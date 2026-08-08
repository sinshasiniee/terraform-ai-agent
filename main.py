import llm
import module_tool

def main():
    user_request = llm.get_Infastructure_Json()
    resource_type = user_request.resource_type

    if not resource_type:
        print("No resource type provided in the infrastructure request.")
        return

    module_info = module_tool.search_terraform_modules(resource_type)

    if module_info is None:
        print(f"No approved module found for {resource_type}")
        return

    print("\nApproved module:")
    print(module_info)

    missing_fields = validate_user_request(user_request, module_info)
    while missing_fields:
        for field in missing_fields:
            print("-", field)

        for field in missing_fields:
            value = input(f"Enter {field}: ")
            setattr(user_request, field, value)

        missing_fields = validate_user_request(user_request, module_info)

    result = generate_terraform(user_request)

    print("\nGenerated Terraform:\n")
    print(result)

def generate_terraform(user_request):
    tag_lines = "\n".join(f'    {key} = "{value}"' for key, value in user_request.tags.items())
    service_name = user_request.service_name
    ami = user_request.ami
    instance_type = user_request.instance_type

    terraform = f"""
resource "aws_instance" "{service_name}" {{
  ami           = "{ami}"
  instance_type = "{instance_type}"

  tags = {{
{tag_lines}
  }}
}}
"""
    return terraform

        
def validate_user_request(user_request, module_info):
    required_fields = module_info["required_inputs"]

    missing_fields = [
        field for field in required_fields
         if not getattr(user_request, field)
    ]
    return missing_fields




if __name__ == "__main__":
    main()