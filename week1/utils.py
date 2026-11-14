def handle_stop_reason(r) -> str:
    text = "".join(b.text for b in r.content if b.type == "text")
    match r.stop_reason:
        case "end_turn" | "stop_sequence":
            return text
        case "max_tokens":
            return print("run out of token when thinking")
        case "refusal":
            # TODO: vẫn HTTP 200, vẫn tính tiền -> trả thông báo thân thiện
            ...
        case "model_context_window_exceeded":
            # TODO: hội thoại quá dài
            ...
        case _:
            raise ValueError(f"stop_reason lạ: {r.stop_reason}")
