from mlx_vlm import load, generate
from config.model_config import MODEL_11B

class Llama11B:

    def __init__(self):

        self.model = None
        self.processor = None

    def load_model(self):

        if self.model is not None:
            return

        print("[11B Vision] Loading model...")

        self.model, self.processor = load(
            MODEL_11B["path"]
        )

        print("[11B Vision] Loaded")



    def generate(
        self,
        prompt,
        image=None
    ):

        self.load_model()


        response = generate(
            self.model,
            self.processor,
            prompt,
            image=image,
            max_tokens=MODEL_11B["max_tokens"],
            temperature=MODEL_11B["temperature"]
        )


        return response.text