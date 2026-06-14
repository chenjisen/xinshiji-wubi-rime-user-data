# %%
from collections import defaultdict

# %%


def read_chars(file_path: str, expected_count: int) -> set[str]:
    with open(file_path, encoding="u8") as file:
        chars = file.read().splitlines()
    char_set = set(chars)
    assert len(chars) == expected_count
    assert len(char_set) == expected_count
    return char_set


gb2312_char_set = read_chars("./source/gb2312.txt", 6763)
standard_char_set = read_chars("./source/standard.txt", 8105)
final_char_set = gb2312_char_set.union(standard_char_set)
print(f"Total unique characters: {len(final_char_set)}")

gb2312_not_in_standard_chars = [c for c in gb2312_char_set if c not in standard_char_set]
print(f"Characters in GB2312 but not in standard: {len(gb2312_not_in_standard_chars)}")

standard_chars_not_in_gb2312 = [c for c in standard_char_set if c not in gb2312_char_set]
print(f"Characters in standard but not in GB2312: {len(standard_chars_not_in_gb2312)}")


# %%
with open("./source/xsj.txt", encoding="u8") as f:
    lines = f.readlines()
    original_code = {}
    for line in lines:
        code_list = line.split()
        original_code[code_list[0]] = code_list[1:]
# %%

char_to_code_list = defaultdict(list)
for code, words in original_code.items():
    for word in words:
        if all(c in gb2312_char_set for c in word):
            char_to_code_list[word].append(code)

# %%
# 一二简置后，词语置后
char_to_weights = defaultdict(dict)
for word, code_list in char_to_code_list.items():
    if len(word) <= 1:
        # 单字
        assert 1 <= len(code_list) <= 4

        len_codes = [len(c) for c in code_list]
        assert len(len_codes) == len(set(len_codes))

        min_len = min(len_codes)
        if min_len == 1:
            weights_d = (0, 4000, 1, 1, 1)
        elif min_len == 2:
            weights_d = (0, 0, 3000, 1, 1)
        else:
            weights_d = (0, 0, 0, 200, 200)
        char_to_weights[word] = {c: weights_d[len(c)] for c in code_list}

    else:
        # 词组
        assert len(code_list) == 1
        assert len(word) < 19
        code = code_list[0]
        char_to_weights[word] = {code: 20 - len(word)}

# %%

HEAD = """# Rime字典: cjs_wbxsj
# 编码: utf-8
#
---
name: cjs_wbxsj
version: "0.1"
...

"""


with open("./cjs_wbxsj.dict.yaml", "w", encoding="u8") as f:
    f.write(HEAD)
    for char, weights in char_to_weights.items():
        for code, weight in weights.items():
            f.write(f"{char}\t{code}\t{weight}\n")
# %%
