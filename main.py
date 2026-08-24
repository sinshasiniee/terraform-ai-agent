

from agent import Agent


def main():

    agent = Agent()

    user_input = input("What infrastructure do you want to create? ")

    result = agent.run(user_input)


    print("\nFinal result:")
    print(result)
# orchestrator = TerraformOrchestrator()

# result = orchestrator.run()

# print("\nResult:\n")
# print(result)


if __name__ == "__main__":
    main()
