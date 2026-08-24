class FakeLLM:

    def invoke(self, messages):

        last_message = messages[-1]

        # First interaction: decide which tool to call
        if last_message["role"] == "user":

            return {
                "type": "tool_call",
                "tool": "search_modules",
                "arguments": {
                    "query": "payment"
                }
            }

        # After receiving the tool result
        if last_message["role"] == "tool":

            return {
                "type": "final",
                "content": (
                    "I found the payment-service module "
                    "version 2.3.1."
                )
            }