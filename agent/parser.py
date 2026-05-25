import re

def parse_response(text: str):
    final_answer = None
    action = None
    action_input = None

    final_match = re.search(r"Final Answer:(.*)", text, re.DOTALL)

    if final_match:
        final_answer = final_match.group(1).strip()

    action_match = re.search(r"Action:(.*)", text)

    if action_match:
        action = action_match.group(1).strip()

    input_match = re.search(r"Action Input:(.*)", text)

    if input_match:
        action_input = input_match.group(1).strip()

    return {
        "final_answer": final_answer,
        "action": action,
        "action_input": action_input
    }