from orchestrator import TerraformOrchestrator


def main():

    orchestrator = TerraformOrchestrator()

    result = orchestrator.run()

    print("\nResult:\n")
    print(result)


if __name__ == "__main__":
    main()