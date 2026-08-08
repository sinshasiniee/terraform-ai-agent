from pydantic import BaseModel, Field


class InfrastructureRequest(BaseModel):
    resource_type: str = ""
    service_name: str = ""
    instance_type: str = ""
    ami: str = ""
    environment: str = ""
    subnet_id: str = ""
    security_group_ids: list[str] = Field(default_factory=list)
    tags: dict[str, str] = Field(default_factory=dict)