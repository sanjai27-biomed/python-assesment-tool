def compress(s):
    compressed = ""
    count = 1
    for i in range(len(s)):
        if i < len(s) - 1 and s[i] == s[i + 1]:
            count += 1
        else:
            compressed += s[i] + str(count)
            count = 1
    if len(compressed) >= len(s):
        return s
    return compressed
def decompress(s):
    decompressed = ""
    i = 0

    while i < len(s):
        char = s[i]
        i += 1

        num = ""
        while i < len(s) and s[i].isdigit():
            num += s[i]
            i += 1

        if num:
            decompressed += char * int(num)
        else:
            decompressed += char

    return decompressed
text = "aaabbccccdd"

compressed_text = compress(text)
print("Compressed:", compressed_text)

decompressed_text = decompress(compressed_text)
print("Decompressed:", decompressed_text)