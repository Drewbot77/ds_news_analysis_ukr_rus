body_text = "Hellooo! Hello is anybody there?"
with open("test_file.txt", 'a', encoding="utf-8") as f:
    f.write(body_text)

print('My Work Here Is Done')   