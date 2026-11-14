from anthropic import Anthropic
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
ant_api_key = os.getenv("ANTHROPIC_API_KEY")

# SYSTEM_PROMPT1= 'Bạn là trợ lí ngắn gọn, luôn trả lời bằng tiếng Việt. Tối đa 3 câu.'
SYSTEM_PROMPT2= 'Bạn là senior engineer khó tính, trả lời 1 câu.'
SYSTEM_PROMPT3= 'Bạn là mentor cho người chuyển qua AI Engineer. Trả lời dạng 3 gạch đầu dòng.'
MODEL = 'claude-haiku-5-5'
history = []
client = Anthropic(
    api_key=ant_api_key
)

def stream_reply(messages):
    with client.messages.stream(
        model=MODEL,
        max_tokens=220,
        messages=messages,
        thinking={"type":"adaptive", "display": "summarized"}
    ) as stream:
        for event in stream:
            if event.type == 'content_block_delta' and event.delta.type == 'text_delta':
                print(event.delta.text, end="", flush=True)
        final = stream.get_final_message()
    print()
    return final

while True:
    userInput = input("User: ").strip()
    print()
    if userInput.lower() in {"quit", "exit"}:
        break

    history.append({"role": "user", "content": userInput})

    resp = stream_reply(history)
    if resp.stop_reason == 'refusal':
        print("Câu hỏi bị từ chối, vui lòng hỏi câu khác.")
        history.pop()
        continue
    if resp.stop_reason == 'max_tokens':
        text = "".join(b.text for b in resp.content if b.type == 'text')
        if not text:
            print("Hết thinking tokens, hãy tăng max token hoặc hỏi 1 câu hỏi khác.")
            history.pop()
            continue
        print("Câu trả lời đã bị ngắt. Gõ 'Tiếp tục' để model viết nốt")
    # print(resp.model_dump_json(indent=2))
    print(resp)
    history.append({"role":"assistant", "content": resp.content})
