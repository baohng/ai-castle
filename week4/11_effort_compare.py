"""Compare effort levels on the same question, with a fresh conversation each time."""

from dotenv import load_dotenv
from anthropic import Anthropic
from tools import TOOL_SCHEMAS, run_tools
from usage import summarize
import tools

load_dotenv()
client = Anthropic()

tools.FIXED_RATES = {"USD": 25000, "EUR": 27500}

MAX_CALLS = 5

def ask(question, effort):
    """Run one question through the tool loop. Return (usage, answer text)."""
    messages = [{"role": "user", "content": question}]
    usages = []
    for _ in range(MAX_CALLS):
        final = client.messages.create(
            model = "claude-haiku-5-5",
            max_tokens = 2000,
            tools = TOOL_SCHEMAS,
            output_config = {
                "effort": effort
            },
            messages= messages
        )
        usages.append(final.usage)
        messages.append({"role": "assistant", "content": final.content})
        if final.stop_reason != "tool_use":
            break
        messages.append({"role": "user", "content": run_tools(final.content)})
    text = "".join(b.text for b in final.content if b.type == "text")
    return usages, text

QUESTIONS = {
    "greet": "Xin chào",
    "usd": "Hóa đơn HD-002 là bao nhiêu USD?",
    "compare": "Tổng hai hóa đơn HD-001 và HD-002 là bao nhiêu EUR? "
               "Hóa đơn nào lớn hơn, và lớn hơn bao nhiêu phần trăm?",
}
REPEATS = 2
EFFORT = ["low"]

for effort in EFFORT:
    for label, question in QUESTIONS.items():
        for run in range(1, REPEATS + 1):
            usages, text = ask(question, effort)
            print(f"{effort:<6} {label:<7} #{run}  {summarize(usages)}")
            if label == "compare":
                print(f"    {text}")