# terraform-ai-agent
Create AI agent for creating and validating terraform
We will use :
LLM → interpretation
Python/Pydantic → structure
HCL parser → Terraform contract
Deterministic validation → rules
Generator → Terraform


we have added  validation for pydant and mmodule level
Why we need both?

Suppose the user says:

Create payment EC2 using t3.large.

LLM returns:

{
  "resource_type": "ec2",
  "service_name": "payment",
  "instance_type": "t3.large"
}

Pydantic

Checks:

resource_type → string ✅
service_name → string ✅
instance_type → string ✅
security_group_ids → list ✅ (default empty)
tags → map ✅ (default empty)

So:

Pydantic = structurally valid.

Then module validation:

ami                  ❌ missing
subnet_id            ❌ missing
security_group_ids   ❌ missing
environment          ❌ missing

So:

Module validation = not ready to generate infrastructure.

Architecture till now:
                 USER
                   │
                   ▼
              ┌─────────┐
              │   LLM   │
              └────┬────┘
                   │
                   ▼
             JSON response
                   │
                   ▼
          ┌─────────────────┐
          │    Pydantic     │
          │ Schema/Type     │
          │ Validation      │
          └────────┬────────┘
                   │
                   ▼
          InfrastructureRequest
                   │
                   ▼
          ┌─────────────────┐
          │ Module Discovery│
          └────────┬────────┘
                   │
                   ▼
              variables.tf
                   │
                   ▼
          ┌─────────────────┐
          │ Module Contract │
          │   Validation    │
          └────────┬────────┘
                   │
             ┌─────┴─────┐
             │           │
          Invalid       Valid
             │           │
             ▼           ▼
         Ask user    Generate HCL
                         │
                         ▼
                  terraform validate