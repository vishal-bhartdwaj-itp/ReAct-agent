from agent.prompt import SYSTEM_PROMPT
from agent.parser import parse_response
from agent.memory import AgentMemory

from llm.openai_client import get_completion
from tools.tool_registry import TOOLS

from utils.logger import log_step


class ReActAgent:
    def __init__(self, max_iterations=5):
        self.max_iterations = max_iterations
        self.memory = AgentMemory()

    def run(self, user_query: str):

        context = f"Question: {user_query}\n"

        for step in range(self.max_iterations):

            full_prompt = (
                SYSTEM_PROMPT
                + "\n\n"
                + self.memory.get_context()
                + "\n"
                + context
            )

            response = get_completion(full_prompt)

            log_step("LLM Response", response)

            parsed = parse_response(response)

            if parsed["final_answer"]:
                return parsed["final_answer"]

            action = parsed["action"]
            action_input = parsed["action_input"]

            if action not in TOOLS:
                return f"Unknown Tool: {action}"

            tool_function = TOOLS[action]

            observation = tool_function(action_input)

            log_step("Observation", observation)

            self.memory.add("assistant", response)
            self.memory.add("observation", observation)

            context += f"Observation: {observation}\n"

        return "Max iterations reached"