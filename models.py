from pydantic import BaseModel, ConfigDict, Field


class InfrastructureRequest(BaseModel):
    #Pydantic may convert some input types automatically rather than reject them, depending on the type and configuration.So make the model to use strict types.
    #Doesnt made sense . so removing strict=True.
    #model_config = ConfigDict(strict=True) 

    #empty values are allowed because missing information is expected during the conversation.
    resource_type: str = ""
    count: int = 1
    service_name: str = ""
    instance_type: str = ""
    ami: str = ""
    environment: str = ""
    subnet_id: str = ""
    security_group_ids: list[str] = Field(default_factory=list)
    tags: dict[str, str] = Field(default_factory=dict)