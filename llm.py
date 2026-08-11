import json
import os


from dotenv import load_dotenv
from google import genai
from pydantic_core import ValidationError
from models import InfrastructureRequest

def get_infrastructure_json():
    print("Fetching infrastructure JSON from LLM...")
    try:
        with open("sample_response.json", "r") as file:
            data = json.load(file)
        
        return InfrastructureRequest(**data)
    except (json.JSONDecodeError, ValidationError) as e:
        print(f"Error occurred while fetching infrastructure JSON: {e}")
        return None

    

    # with open("sample_response.json", "r") as file:
    #     return json.load(file)
#     load_dotenv()

#     infrastructure = input("Describe your Infrastructure:")
#     prompt = get_prompt(infrastructure)
#     print("\nInfra req:\n")
#     print(get_infrastructure_request (prompt)
# )
#     return get_infrastructure_request (prompt)


def get_infrastructure_request(prompt):
    
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )
    return json.loads(response.text)


def get_prompt(infrastructure):

    json_format = """
{
  "resource_type": "",
  "service_name": "",
  "instance_type": "",
  "ami": "",
  "environment": "",
  "tags": {}
}
"""

    prompt = f"""
You are an infrastructure request parser.

Extract ONLY information explicitly provided by the user.

IMPORTANT RULES:
1. Never invent values.
2. Never guess missing values.
3. If a value is not explicitly provided, return an empty string.
4. Do not use the resource type as the service name.
5. "EC2" means the AWS resource type, NOT an instance type.
6. Do not infer AMI, instance type, environment, service name, or tags.
7. Return ONLY valid JSON.

Expected JSON format:
{json_format}

User request:
{infrastructure}
"""

    return prompt


if __name__ == "__main__":
    get_infrastructure_json()
