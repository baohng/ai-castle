"""Token cost helpers for Claude Haiku 5.5."""

INPUT_PRICE = 0.10
OUTPUT_PRICE = 0.50

LONG_PROMPT_LIMIT = 100_000
LONG_PROMPT_MULTIPLIER = 5

def call_cost(usage):
    """Return the USD cost of one API call."""
    multiplier = LONG_PROMPT_MULTIPLIER if usage.input_tokens > LONG_PROMPT_LIMIT else 1
    input_cost = usage.input_tokens * INPUT_PRICE / 1_000_000
    output_cost = usage.output_tokens * OUTPUT_PRICE / 1_000_000
    return (input_cost + output_cost) * multiplier

def thinking_of(usage):
    """Report the thinking token, return 0 when the API did not report them"""
    details = usage.output_tokens_details
    if details is None or details.thinking_tokens is None:
        return 0
    return details.thinking_tokens

def summarize(usages):
    """Build a one-line summary of tokens and cost for one question."""
    input_tokens = sum(u.input_tokens for u in usages)
    output_tokens = sum(u.output_tokens for u in usages)
    thinking_tokens = sum(thinking_of(u) for u in usages)
    cost = sum(call_cost(u) for u in usages)
    return (
        f"{len(usages)} call(s): {input_tokens:,} in · "
        f"{output_tokens:,} out ({thinking_tokens:,} thinking) · ${cost:.6f}"
    )