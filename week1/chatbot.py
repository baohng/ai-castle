from anthropic import Anthropic
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key= os.getenv("DEEPSEEK_API_KEY")
ant_api_key = os.getenv("ANTHROPHIC_API_KEY")

# MODEL= 'deepseek-flash'
# SYSTEM_PROMPT1= 'Bạn là trợ lí ngắn gọn, luôn trả lời bằng tiếng Việt. Tối đa 3 câu.'
SYSTEM_PROMPT2= 'Bạn là senior engineer khó tính, trả lời 1 câu.'
SYSTEM_PROMPT3= 'Bạn là mentor cho người chuyển qua AI Engineer. Trả lời dạng 3 gạch đầu dòng.'
# openAiClient = OpenAI(
#     api_key=api_key,
#     base_url="https://api.deepseek.com"
# )
history = []
anthrophicClient = Anthropic(
    api_key=ant_api_key
)

while True:
    userInput = input("User: ").strip()
    if userInput.lower() in {"quit", "exit"}:
        break

    history.append({"role": "user", "content": userInput})

    resp = anthrophicClient.messages.create(
        max_tokens=100,
        model='claude-haiku-5-5',
        system=SYSTEM_PROMPT3,
        messages=history
    )
    print(resp.model_dump_json(indent=2))
    # history.append()


# while True:
#     userInput = input("User: ").strip()
#     if userInput.lower() in {"quit", "exit"}:
#         break
    
#     if userInput.lower() in {"reset"}:
#         history.clear()
#     history.append({"role":"user", "content": userInput})

#     response = openAiClient.responses.create(
#         model=MODEL,
#         input=history
#     )
#     text = response.output_text
#     history.append({"role": "assistant", "content":text})

#     print(f"DeepSeek:", text)
#     # print(f"Raw data:", response.model_dump_json(indent=2))
#     print(f"input token: {response.usage.input_tokens} output token {response.usage.output_tokens}")

