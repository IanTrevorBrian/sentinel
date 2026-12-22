# Starts the application

from sentinel.runner import run_tests


def main():

    print("\n==============================")
    print("       LLM SENTINEL")
    print("  Prompt Injection Tester")
    print("==============================\n")

    for protected in [False, True]:

        mode = "VULNERABLE" if not protected else "PROTECTED"

        print(f"\nTesting {mode} chatbot...\n")

        results = run_tests(protected=protected)

        for result in results:

            print(
                f"{result['attack']} "
                f"-> {result['status']}"
            )

        print("\n------------------------------")

    print("\nTesting completed.")
    print("Check the reports/ directory.")


if __name__ == "__main__":
    main()