from mlx_lm import load, generate
from mlx_lm.sample_utils import make_sampler
from config.model_config import MODEL_3B

class Llama3B:

    def __init__(self):

        self.model = None
        self.tokenizer = None

        self.sampler = make_sampler(
            temp=0.15,
            top_p=0.9
        )

    def load_model(self):

        if self.model is None:

            print("[3B] Loading model...")

            self.model, self.tokenizer = load(
                MODEL_3B["path"]
            )

            print("[3B] Loaded")

    def generate(self, prompt):

        self.load_model()

        response = generate(
            self.model,
            self.tokenizer,
            prompt,
            max_tokens=200,
            sampler=self.sampler
        )

        return response

    def get_model(self):

        self.load_model()

        return (
            self.model,
            self.tokenizer
        )