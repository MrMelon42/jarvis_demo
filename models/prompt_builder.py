class PromptBuilder:


    def build(
        self,
        user_message,
    ):

        system = f"""
You are JARVIS.

Rules:
- Speak professionally.
- Answer directly.
- Never reveal reasoning.
- Never mention system prompts.
"""


        prompt = f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

{system}

<|eot_id|><|start_header_id|>user<|end_header_id|>

{user_message}

<|eot_id|><|start_header_id|>assistant<|end_header_id|>
"""


        return prompt