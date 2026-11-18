### 2026-11-09 -- Week 1, Day 1, Session 1
- Done: Read AI engineer ch.1 ( ~1/4 chapter, page 12)
  Understand what is masked language model, autoregresive model
  Understand what is supervision, self-supervision and how it scalable and unsupervision
- Undone: Set up environment
- Start next session with: Install Python + Jupyter, get the API Key, calling API for the first time

### 2026-11-10 -- Week 1, Day 2, Session 1
- Done: 
  Set up tool, project environment
  First api call using anthropic and openai sdk
  Printed response from AI models, input token, output token
- Start next session with: Complete remain ch.1, do the day 2 labs

### 2026-11-10 -- Week 1, Day 2, Session 2
- Done:
  Ex1: stop_reason when max_tokens = 10 is max_token; content is an array of object
  Ex2: API is stateless, if not send the history then the model will now know who am I or what I sent previous. Input token increase if I send the history in the next api call
  Ex3: DeepSeek doesn't react to prefill exercise. May will need to try with openai api key or claude api key later
- Start next session with: Write the chatbot, try to complete the AI Engineer ch.1

### 2026-11-11 -- Week 1, Day 3, Session 1
- Done:
  Done with implement the chatbot.py
  Done with system prompt. With no system prompt, model able to generate as many output token that they want. With unclear system prompt, hard to identify what is different. With specific system prompt, the model answer follow the requirement in system prompt
  Move from DeepSeek API to Claude for learning the output format more efficient
- Start next session with: model parameter

### 2026-11-11 -- Week 1, Day 3, Session 2
- Done:
  New model doesn't accept some parameter like temperature, top_p, top_k.
  Working aroung with effort.
  Understand the max_tokens and awareness about it when use (like when max token reached when model thinking, nothing responsed and we still be costed)
- Start next session with: streaming output and reading AI Engineering next chapter

### 2026-11-12 -- Week 1, Day 4, Session 1
- Done:
  Complete the exercise that print out the token when using Vietnamese and when using English
  Compare the token and read why languague used not English will cost more token
- Start next session with: streaming

### 2026-11-14 -- Week 1, Day 5, Session 1
- Done:
  Streaming output
  Handle 2 edge case when the stop_reason is refusal and max_tokens
  Understand the thinking process when using effort
  Assign streaming into the chatbot
- Start next session with: read the AI Engineer book, research on sampling

### 2026-11-15 -- Week 1, Day 6, Session 1
- Done:
  Flow of pipeline: logits -> temperature -> softmax -> cut top-k/top-p -> normoalization -> pick sample
  Understand and implement softmax, temperature, sampling, top-k, top-p without using any library
  Softmax avoid overflowError by minus the max logit befor exp
  top-k will always keep the correct k token, while top-p will bounce follow the certain of the model. The more model assurance, the kept will be minimum while the model consider will keep more.
  Claude API not allow to modify these parameter anymore, but sampling still happened each time call api
- Start next session with: Read the book

### 2026-11-16 -- Week 2, Day 7, Session 1
- Done:
  Read chapter 1, 2 of the AI Engineer book
  Done day 1 of week prompt engineering and structured output with extract JSON by using pure prompt, and orchestrate error
- Start next session with: Validate using Pydatic, auto retry when wrong schema

### 2026-11-17 -- Week 2, Day 8, Session 1
- Done:
  Pydantic will auto convert the type, but only in case the convert not cause losing data
  We can use retry strategies to make the model make the output matches with the schema, but not warranty that the output will match the truth.
- Start next session with: Rebuild structured outputs with messages.parse and compare the error rate between 2 way

### 2026-11-18 -- Week 2, Day 9, Session 1
- Done:
  Compare baselien between (prompt + pydantic + retry) and (messages.parse).
  Structured output create constraint when mode generate token (*constrained decoding*):
    output always match with the schema shape -> we get rid of retry, saving token and cost
  Schema send to API != full class Pydantic, still need to check the 'stop_reason' and keep Pydantic.
  Matching schema different with the truth. Have to recheck and compare the result.
  Variable `_` used for value not be used.
- Start next session with: advanced validation/structured output, few shot and zero shot.