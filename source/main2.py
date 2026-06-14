# %%
from collections import defaultdict

# %%
with open('./source/6763.txt', encoding='u8') as f:
    line = f.readline().strip()

frequent_chars = [c for c in line]

# %%
with open('./source/xsj.txt', encoding='u8') as f:
    lines = f.readlines()
    original_code = {}
    for line in lines:
        code_list = line.split()
        original_code[code_list[0]] = code_list[1:]
# %%

char_to_code = defaultdict(list)
for code, words in original_code.items():
    for word in words:
        if all(c in frequent_chars for c in word):
            char_to_code[word].append(code)

# %%
# 一二简置后，词语置后
char_to_weights = defaultdict(dict)
for word, codes in char_to_code.items():
    if len(word) <= 1:
        assert 1 <= len(codes) <= 4

        len_codes = [len(c) for c in codes]
        assert len(len_codes) == len(set(len_codes))

        min_len = min(len_codes)
        if min_len == 1:
            weights_d = (888888, 4000, 1, 1, 1)
        elif min_len == 2:
            weights_d = (888888, 888888, 3000, 1, 1)
        else:
            weights_d = (888888, 888888, 888888, 200, 200)
        char_to_weights[word] = {c: weights_d[len(c)] for c in codes}

    else:
        assert len(codes) == 1
        assert len(word) < 19
        code = codes[0]
        char_to_weights[word] = {code: 20 - len(word)}

# %%

HEAD = '''# Rime字典: cjs_wbxsj
# 编码: utf-8
#
---
name: cjs_wbxsj
version: "0.1"
...

'''


with open('./cjs_wbxsj.dict.yaml', 'w', encoding='u8') as f:
    f.write(HEAD)
    for char, weights in char_to_weights.items():
        for code, weight in weights.items():
            f.write(f'{char}\t{code}\t{weight}\n')
# %%
