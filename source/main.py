# %%
with open('6763.txt', encoding='u8') as f:
    line = f.readline().strip()

frequent_chars = [c for c in line]

# %%
with open('xsj.txt', encoding='u8') as f:
    lines = f.readlines()
    original_code = {}
    for line in lines:
        code_list = line.split()
        original_code[code_list[0]] = code_list[1:]

# %%

original_code_by_len = [{}, {}, {}, {}, {}]
for code, chars in original_code.items():
    original_code_by_len[len(code)][code] = chars
# %%


char_to_code = {}
for i in range(5):
    for code, chars in original_code_by_len[i].items():
        for char in chars:
            if len(char) > 1:
                continue
            if char not in char_to_code:
                char_to_code[char] = code

            else:
                assert len(char_to_code[char]) < len(code)

code_to_char = {}
for char, code in char_to_code.items():
    if char not in frequent_chars:
        continue
    if code in code_to_char:
        code_to_char[code].append(char)
    else:
        code_to_char[code] = [char]

with open('result.txt', 'w', encoding='u8') as f:
    for code, chars in code_to_char.items():
        if len(chars) == 1:
            f.write(f'{chars[0]}\t{code}\n')
        else:
            f.write(f'{chars[0]}\t{code}#固\n')
            for char in chars[1:]:
                f.write(f'{char}\t{code}\n')

