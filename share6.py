
CIPHER = "71%779<<5=;5;<<799=55<>6;7696:959;888>8;<:"  # thay bằng ciphertext của bạn

PRINTABLE_START = 32
PRINTABLE_END = 126
PRINTABLE_COUNT = PRINTABLE_END - PRINTABLE_START + 1

COMMON_MARKERS = ["flag", "ctf", "the", "and", "admin", "password", "user", "hello", "xin", "chao"]

def shift_char(ch, shift):
    code = ord(ch)
    if PRINTABLE_START <= code <= PRINTABLE_END:
        # dịch trong khoảng ký tự in được
        offset = code - PRINTABLE_START
        new_offset = (offset + shift) % PRINTABLE_COUNT
        return chr(PRINTABLE_START + new_offset)
    else:
        # giữ nguyên (nếu có newline, tab, v.v.)
        return ch

def shift_text(text, shift):
    return "".join(shift_char(c, shift) for c in text)

def looks_promising(s):
    sl = s.lower()
    for m in COMMON_MARKERS:
        if m in sl:
            return True
    # điểm phụ: nhiều chữ cái (so với punctuation)
    letters = sum(1 for ch in s if ch.isalpha())
    if letters >= max(6, len(s) // 3):
        return True
    return False

def main():
    print("Ciphertext:", CIPHER)
    print("="*60)
    results = []
    for shift in range(PRINTABLE_COUNT):  # thử shift = 0..94
        plain = shift_text(CIPHER, shift)
        marker = " " 
        if looks_promising(plain):
            marker = ">>"  # đánh dấu candidate
        results.append((shift, marker, plain))

    # In tất cả kết quả, nhưng các candidate khả nghi in đầu
    # In candidates trước
    print("Candidates (đánh dấu >>):")
    for shift, marker, plain in results:
        if marker == ">>":
            print(f"{shift:02d}: {plain}")
    print("-"*60)
    print("All shifts:")
    for shift, marker, plain in results:
        print(f"{shift:02d}{marker}: {plain}")

if __name__ == "__main__":
    main()
