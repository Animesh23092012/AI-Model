"""Terminal chat interface."""
from . import config
from .assistant import Assistant


def main() -> None:
    bot = Assistant()
    print("\n=== ZERO LIMITS AI ===")
    print(f"Mode: {config.AI_MODE} | Type /reset to clear chat or /exit to quit.\n")
    while True:
        try:
            prompt = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if prompt.lower() in {"/exit", "exit", "quit"}:
            print("Goodbye!")
            break
        if prompt.lower() == "/reset":
            bot.reset()
            print("Conversation cleared.\n")
            continue
        answer = bot.reply(prompt)
        print(f"ZERO LIMITS AI ({bot.last_provider}): {answer}\n")


if __name__ == "__main__":
    main()
