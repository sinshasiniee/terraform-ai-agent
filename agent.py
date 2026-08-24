from fake_llm import FakeLLM
from tools import TOOLS


class Agent:

    def __init__(self):
        self.fake_llm = FakeLLM()

    def run(self, user_input: str):

        messages = [
            {
                "role": "user",
                "content": user_input
            }
        ]

        while True:

            response = self.fake_llm.invoke(messages)

            # LLM wants to use a tool
            if response["type"] == "tool_call":

                tool_name = response["tool"]
                arguments = response["arguments"]

                print(f"\nLLM wants to call: {tool_name}")
                print(f"Arguments: {arguments}")

                tool = TOOLS.get(tool_name)

                if not tool:
                    raise ValueError(
                        f"Unknown tool: {tool_name}"
                    )

                result = tool(**arguments)

                print(f"\nTool returned: {result}")

                # Add tool result to conversation
                messages.append({
                    "role": "tool",
                    "name": tool_name,
                    "content": result
                })

                # Go back to LLM
                continue

            # LLM has finished
            if response["type"] == "final":

                return response["content"]

    