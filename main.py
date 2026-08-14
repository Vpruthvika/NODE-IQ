import sys

from openai import OpenAI, OpenAIError
from dotenv import load_dotenv

from nodeiq_agent import run_chat_loop

load_dotenv()

try:
    client = OpenAI()
except OpenAIError:
    print(" OPENAI_API_KEY is missing or invalid. Add it to your .env file and try again.")
    sys.exit(1)


def main():
    run_chat_loop(client)


if __name__ == "__main__":
    main()
