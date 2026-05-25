import re


def clean_text(text: str):
    text = text.strip()
    text = re.sub(r"\s+", " ", text)
    return text


# Optional helper

def safe_eval(expression: str):
    try:
        return eval(expression)
    except Exception as e:
        return str(e)