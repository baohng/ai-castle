import time

def fake_reply():
    for word in ["Hello", " there", " I", " am", " a", " stream"]:
        time.sleep(0.5)
        print(f"    [inside] yielding {word!r}")
        yield word

print(f"1. Calling fake_reply()")
gen = fake_reply()
print(f"2. Got:", gen)

print(f"3. First next():")
first = next(gen)
print(" -> ", repr(first))

print(f"4. list() on the reset:")
rest = list(gen)
print(" -> ", rest)

print(f"5. list() again:")
print(" -> ", list(gen))

