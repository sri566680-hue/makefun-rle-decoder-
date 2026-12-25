import os

LETTERS = [
    b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i", b"j", b"k", b"l",
    b"m", b"n", b"o", b"p", b"q", b"r", b"s", b"t", b"u", b"v", b"w", b"x",
    b"y", b"z",
]
TO_SPACE = bytes.maketrans(
    b"abcdefghijklmnopqrstuvwxyz", b"                          "
)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = ""
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    letters = data.translate(None, b"0123456789\n")
    counts = map(int, data.translate(TO_SPACE).split())
    answer = b"".join(
        [LETTERS[letter - 97] * count for letter, count in zip(letters, counts)]
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
        f.write(answer)
        f.write(b"\n")


main()
