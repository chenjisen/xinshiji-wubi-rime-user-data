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

gb2312_not_in_standard_chars = [
    c for c in gb2312_char_set if c not in standard_char_set
]
print(f"Characters in GB2312 but not in standard: {len(gb2312_not_in_standard_chars)}")

standard_chars_not_in_gb2312 = [
    c for c in standard_char_set if c not in gb2312_char_set
]
print(f"Characters in standard but not in GB2312: {len(standard_chars_not_in_gb2312)}")


# %%
with open("./source/xsj.txt", encoding="u8") as f:
    lines = f.readlines()
    original_code = {}
    for line in lines:
        code_list = line.split()
        original_code[code_list[0]] = code_list[1:]
# %%

word_to_code_list = defaultdict(list)
for code, words in original_code.items():
    for word in words:
        if all(c in final_char_set for c in word):
            word_to_code_list[word].append(code)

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
    for word, code_list in word_to_code_list.items():
        for code in code_list:
            f.write(f"{word}\t{code}\t200\n")
