import llm
import module_tool

from validator import get_user_value, validate_module_requirements
from terraform_generator import generate_terraform
from terraform_validator import validate_terraform


class TerraformOrchestrator:

    def run(self):

        # 1. Understand user request
        user_request = llm.get_infrastructure_json()

        if user_request is None:
            return "Invalid infrastructure request."

        # 2. Find approved company module
        module_info = module_tool.search_terraform_modules(
            user_request.resource_type
        )

        if module_info is None:
            return (
                f"No approved Terraform module found for "
                f"{user_request.resource_type}"
            )

        # 3. Validate against company module
        while True:

            errors = validate_module_requirements(
            user_request,
            module_info
        )

            if not errors:
                break

            print("\nMissing information:")

            for error in errors:
                    print("-", error)

            for field in module_info["required_inputs"]:

                value = getattr(
                user_request,
                field,
                None
            )

                if value:
                    continue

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

        # 4. Generate Terraform
        terraform_code = generate_terraform(
            user_request,
            module_info
        )

        # 5. Validate Terraform
        validation = validate_terraform(
            terraform_code
        )

        if not validation["valid"]:
            return {
                "status": "INVALID_TERRAFORM",
                "terraform": terraform_code,
                "error": validation["error"]
            }

        # 6. Everything passed
        return {
            "status": "SUCCESS",
            "terraform": terraform_code
        }