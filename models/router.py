from models.router_prompt import ROUTER_PROMPT

class Router:

    def __init__(self, small_model):

        self.small_model = small_model

    def _is_simple_chat(self, text):

        patterns = [

            "hi",

            "hello",

            "hey",

            "good morning",

            "good night",

            "thanks",

            "thank you",

            "how are you",

            "who are you",

            "what's up"

        ]

        return any(
            p in text
            for p in patterns
        )

    def _is_complex_request(self, text):

        keywords = [

            "design",

            "architecture",

            "derive",

            "optimize",

            "simulate",

            "simulation",

            "physics",

            "equation",

            "proof",

        ]

        return any(
            word in text
            for word in keywords
        )

    def route(self, user_input, image=None):

        text = user_input.lower().strip()

        if image is not None:
            return "11b"
        
        if self._is_simple_chat(text):
            return "3b"


        if self._is_complex_request(text):
            return "11b"

        prompt = (
            ROUTER_PROMPT
            + "\n\nUser:\n"
            + user_input
        )

        result = self.small_model.generate(prompt)

        result = result.strip().upper()

        if "LARGE" in result:
            return "11b"

        return "3b"