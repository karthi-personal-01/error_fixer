import argparse

from error_fixer.llm import explain_error


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Ask an AI to explain an application error."
    )
    parser.add_argument(
        "error",
        nargs="*",
        help="The error message to explain. If omitted, you will be prompted.",
    )
    args = parser.parse_args()

    error_text = " ".join(args.error).strip()
    if not error_text:
        error_text = input("Paste the error message: ").strip()
    if not error_text:
        parser.error("Please provide a non-empty error message.")

    print("\nAnalyzing error...\n")
    print(explain_error(error_text))


if __name__ == "__main__":
    main()
