# Lexer: turns level text into a list of tokens.
import sys

KEYWORDS = {"room", "description", "item", "exit", "locked",
            "by", "start", "goal", "have"}


def tokenize(source):
    tokens = []   # each token is (kind, text, line)
    errors = []   # each error is (line, message)
    i = 0         # position in the text
    line = 1

    while i < len(source):
        ch = source[i]

        if ch == "\n":                      # new line
            line += 1
            i += 1
        elif ch.isspace():                  # spaces and tabs
            i += 1
        elif ch == "#":                     # comment: skip to end of line
            while i < len(source) and source[i] != "\n":
                i += 1
        elif ch == '"':                     # string
            end = i + 1
            while end < len(source) and source[end] not in '"\n':
                end += 1
            if end < len(source) and source[end] == '"':
                tokens.append(("STRING", source[i + 1:end], line))
                i = end + 1
            else:
                errors.append((line, "string is not closed"))
                i = end
        elif source[i:i + 2] == "->":       # arrow
            tokens.append(("SYMBOL", "->", line))
            i += 2
        elif ch in "{};:":                  # single symbols
            tokens.append(("SYMBOL", ch, line))
            i += 1
        elif ch.isalpha() or ch == "_":     # keyword or name
            end = i
            while end < len(source) and (source[end].isalnum() or source[end] == "_"):
                end += 1
            word = source[i:end]
            kind = "KEYWORD" if word in KEYWORDS else "IDENT"
            tokens.append((kind, word, line))
            i = end
        else:                               # anything else is an error
            errors.append((line, f"unexpected character '{ch}'"))
            i += 1

    tokens.append(("EOF", "", line))        # marks the end of the file
    return tokens, errors


if __name__ == "__main__":
    # Usage: python lexer.py level.txt
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            text = f.read()
    else:
        text = 'room "Cave" {\n  item torch;\n  exit north -> "Hall";  # a comment\n  @\n}'

    tokens, errors = tokenize(text)
    for token in tokens:
        print(token)
    for line, message in errors:
        print(f"error (line {line}): {message}")
