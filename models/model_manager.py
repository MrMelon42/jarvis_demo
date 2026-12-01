from models.router import Router
from models.llama_3b import Llama3B
from models.llama_11b import Llama11B
from models.prompt_builder import PromptBuilder


class ModelManager:


    def __init__(self):

        print("[Model Manager] Initializing...")

        self.prompt_builder = PromptBuilder()

        self.small_model = Llama3B()

        self.router = Router(
            self.small_model
        )

        self.large_model = Llama11B()

        print("[Model Manager] Ready")

    def generate(
        self,
        prompt,
        image=None
    ):

        model_choice = self.router.route(
            prompt,
            image
        )

        print(
            f"[Router] Selected {model_choice}"
        )

        full_prompt = self.prompt_builder.build(
            user_message=prompt,
        )

        if model_choice == "11b":

            response = self.large_model.generate(
                full_prompt,
                image
            )

        else:

            response = self.small_model.generate(
                full_prompt
            )

        return response