entry = "I promised Mum I'd call more. I called so often she changed her voicemail to 'He's fine, he's just like this now' — and my sister plays it at dinner."
assert len(entry) <= 160

print(entry)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
