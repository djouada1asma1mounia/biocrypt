import unicodedata

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def normalize_keep_punctuation(text):
    """Uppercase, remove accents, keep spaces/digits/punctuation as-is."""
    no_accents = unicodedata.normalize("NFD", text)
    without_marks = ""
    for ch in no_accents:
        if unicodedata.category(ch) != "Mn":
            without_marks += ch
    return without_marks.upper()


def clean_key(key):
    """Keep only A-Z letters for the key."""
    key = normalize_keep_punctuation(key)
    cleaned = ""
    for ch in key:
        if ch in ALPHABET:
            cleaned += ch
    return cleaned


def only_letters(text):
    """Keep only A-Z letters (used by the breaker)."""
    text = normalize_keep_punctuation(text)
    letters = ""
    for ch in text:
        if ch in ALPHABET:
            letters += ch
    return letters


# --- PARTIE A : VIGENERE ---

def vigenere_encrypt(text, key):
    text = normalize_keep_punctuation(text)
    key = clean_key(key)
    if not key:
        return text

    result = ""
    key_index = 0

    for ch in text:
        if ch in ALPHABET:
            msg_pos = ALPHABET.index(ch)
            k_pos = ALPHABET.index(key[key_index % len(key)])
            new_pos = (msg_pos + k_pos) % 26
            result += ALPHABET[new_pos]
            key_index += 1
        else:
            # Spaces, numbers, punctuation are copied unchanged without advancing key
            result += ch

    return result


def vigenere_decrypt(text, key):
    text = normalize_keep_punctuation(text)
    key = clean_key(key)
    if not key:
        return text

    result = ""
    key_index = 0

    for ch in text:
        if ch in ALPHABET:
            msg_pos = ALPHABET.index(ch)
            k_pos = ALPHABET.index(key[key_index % len(key)])
            new_pos = (msg_pos - k_pos) % 26
            result += ALPHABET[new_pos]
            key_index += 1
        else:
            result += ch

    return result


# --- PARTIE B : CASSEUR DE VIGENERE ---

def most_frequent_letter(text):
    counts = {}
    for ch in text:
        if ch in ALPHABET:
            counts[ch] = counts.get(ch, 0) + 1

    best_letter = "A"
    best_count = -1
    for ch in ALPHABET:
        c = counts.get(ch, 0)
        if c > best_count:
            best_count = c
            best_letter = ch
    return best_letter


def find_vigenere_key(ciphertext, key_length):
    letters = only_letters(ciphertext)
    if key_length <= 0 or not letters:
        return ""

    key = ""
    e_pos = ALPHABET.index("E")

    for col in range(key_length):
        column_chars = letters[col::key_length]
        top_letter = most_frequent_letter(column_chars)
        top_pos = ALPHABET.index(top_letter)
        shift = (top_pos - e_pos) % 26
        key += ALPHABET[shift]

    return key


def break_vigenere(ciphertext, key_length):
    key = find_vigenere_key(ciphertext, key_length)
    decrypted = vigenere_decrypt(ciphertext, key)
    return key, decrypted


def run_examples():
    ex1 = vigenere_encrypt("ATTAQUE A L'AUBE", "CLE")
    ex2 = vigenere_encrypt("LA CLE, 14H", "TP")
    print("Exemple 1 (CLE):", ex1 == "CEXCBYG L P'CFFG", "->", ex1)
    print("Exemple 2 (TP): ", ex2 == "EP VAX, 14W", "->", ex2)


def main():
    run_examples()
    while True:
        print("\n=== CRYPTOBOX - TP2 VIGENERE ===")
        print("1. Chiffrer Vigenere")
        print("2. Dechiffrer Vigenere (cle connue)")
        print("3. Casser Vigenere (longueur L connue)")
        print("4. Tester longueurs L = 2 a 10 (Bonus)")
        print("5. Quitter")
        choice = input("Choix: ").strip()

        if choice == "1":
            msg = input("Message: ")
            key = input("Cle: ")
            print("Resultat:", vigenere_encrypt(msg, key))

        elif choice == "2":
            msg = input("Texte chiffre: ")
            key = input("Cle: ")
            print("Resultat:", vigenere_decrypt(msg, key))

        elif choice == "3":
            msg = input("Texte chiffre: ")
            length = int(input("Longueur L de la cle: "))
            key, plain = break_vigenere(msg, length)
            print("Cle trouvee:", key)
            print("Apercu texte:", plain[:250])

        elif choice == "4":
            msg = input("Texte chiffre: ")
            for length in range(2, 11):
                key, plain = break_vigenere(msg, length)
                print(f"\n--- L = {length} | Cle = {key} ---")
                print(plain[:180])

        elif choice == "5":
            break


if __name__ == "__main__":
    main()