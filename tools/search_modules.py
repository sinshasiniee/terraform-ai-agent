MODULES = [
    {
        "name": "payment-service",
        "version": "2.3.1",
        "description": "Standard payment service infrastructure"
    },
    {
        "name": "kafka-service",
        "version": "1.4.0",
        "description": "Standard Kafka infrastructure"
    },
    {
        "name": "dynamodb-table",
        "version": "3.1.0",
        "description": "Standard DynamoDB table infrastructure"
    }
]


def search_modules(query: str):
    query = query.lower()

    results = []

    for module in MODULES:
        if (
            query in module["name"].lower()
            or query in module["description"].lower()
        ):
            results.append(module)

    return {
        "modules": results
    }