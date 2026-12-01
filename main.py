from mlx_vlm import load, generate
from mlx_vlm.prompt_utils import apply_chat_template
from models.model_manager import ModelManager

from utility.clean_responses import clean_response
from utility.config_loader import load_config

personality = load_config()

def main():

    print("Initializing JARVIS Mk3...")

    manager = ModelManager()

    print("JARVIS: Good day, sir. How may I assist you?")

    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("\nJARVIS: Goodbye, sir.")
            break

        answer = manager.generate(
            prompt=user_input,
        )

        answer = clean_response(answer)

        print(f"\nJARVIS: {answer}")

if __name__ == "__main__":
    main()