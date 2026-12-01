def load_config():

    sections = {
        "IDENTITY": "config/identity.txt",
        "PERSONALITY": "config/personality.txt",
        "BEHAVIOR": "config/behavior.txt",
        "RESPONSE RULES": "config/response_rules.txt",
        "USER PROFILE": "config/user_profile.txt"
    }

    config = ""

    for title, path in sections.items():

        with open(path, "r") as f:
            content = f.read()

        config += f"""

===== {title} =====

{content}

"""

    return config