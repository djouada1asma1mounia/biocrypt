import math

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def clean_text(text):
    text = text.upper()
    cleaned = ""
    for letter in text:
        if letter in ALPHABET:
            cleaned += letter
    return cleaned


# --- CESAR ---

def load_french_words(filename="francais.txt"):
    words = set()
    file = open(filename, "r", encoding="utf-8")
    for line in file:
        word = clean_text(line)
        if word:
            words.add(word)
    file.close()
    return words


def cesar_encrypt(text, k):
    text = clean_text(text)
    result = ""
    for letter in text:
        pos = ALPHABET.index(letter)
        new_pos = (pos + k) % 26
        result += ALPHABET[new_pos]
    return result


def cesar_decrypt(text, k):
    return cesar_encrypt(text, -k)


def cesar_bruteforce(text, filename="francais.txt", prefix_length=None):
    words = load_french_words(filename)
    results = {}
    matches = []

    for k in range(1, 26):
        candidate = cesar_decrypt(text, k)
        results[k] = candidate

        if prefix_length is not None and prefix_length > 0:
            part_to_check = candidate[:prefix_length]
        else:
            part_to_check = candidate

        if part_to_check in words:
            matches.append((k, candidate, part_to_check))

    if matches:
        for k, full_word, matched_part in matches:
            print("k =", k, "->", full_word, "| match:", matched_part)
    else:
        for k in results:
            print("k =", k, "->", results[k])

    return results

# --- SUBSTITUTION ---

def substitution_encrypt(text, key):
    text = clean_text(text)
    key = clean_text(key)
    result = ""
    for letter in text:
        pos = ALPHABET.index(letter)
        result += key[pos]
    return result


def substitution_decrypt(text, key):
    text = clean_text(text)
    key = clean_text(key)
    result = ""
    for letter in text:
        pos = key.index(letter)
        result += ALPHABET[pos]
    return result


# --- TRANSPOSITION PAR COLONNES ---

def get_column_order(keyword):
    keyword = clean_text(keyword)
    # Pair each letter with its column index: [(letter, index), ...]
    pairs = []
    for i in range(len(keyword)):
        pairs.append((keyword[i], i))

    # Sort alphabetically by letter (Python keeps original order if letters repeat)
    pairs.sort()

    order = []
    for letter, col_index in pairs:
        order.append(col_index)
    return order


def transposition_encrypt(text, keyword):
    text = clean_text(text)
    keyword = clean_text(keyword)
    cols = len(keyword)
    rows = math.ceil(len(text) / cols)

    # Pad with X so the grid is full
    while len(text) < rows * cols:
        text += "X"

    # Build grid row by row
    grid = []
    index = 0
    for r in range(rows):
        row = []
        for c in range(cols):
            row.append(text[index])
            index += 1
        grid.append(row)

    # Read columns in alphabetical order of the keyword
    order = get_column_order(keyword)
    result = ""
    for col in order:
        for r in range(rows):
            result += grid[r][col]
    return result


def transposition_decrypt(ciphertext, keyword):
    ciphertext = clean_text(ciphertext)
    keyword = clean_text(keyword)
    cols = len(keyword)
    rows = math.ceil(len(ciphertext) / cols)

    # Create an empty grid
    grid = []
    for r in range(rows):
        grid.append([""] * cols)

    # Fill columns in alphabetical order of the keyword
    order = get_column_order(keyword)
    index = 0
    for col in order:
        for r in range(rows):
            if index < len(ciphertext):
                grid[r][col] = ciphertext[index]
                index += 1

    # Read row by row
    result = ""
    for r in range(rows):
        for c in range(cols):
            result += grid[r][c]
    return result


def test_examples():
    print("Test Cesar:", cesar_encrypt("BONJOUR", 3) == "ERQMRXU")
    print("Test Substitution:", substitution_encrypt("ATTAQUE", "QWERTYUIOPASDFGHJKLZXCVBNM") == "QZZQJXT")
    print("Test Transposition:", transposition_encrypt("RENDEZVOUSAMIDI", "PORTE") == "ESIEVMRZANOIDUD")


def main():
    test_examples()
    while True:
        print("\n1. Cesar")
        print("2. Substitution")
        print("3. Transposition")
        print("4. Quitter")
        choice = input("Choix: ").strip()

        if choice == "1":
            mode = input("c = chiffrer, d = dechiffrer, b = force brute: ").strip().lower()
            msg = input("Message: ")
            if mode == "b":
                use_prefix = input("Chercher sur un nombre exact de premieres lettres ? (o/n): ").strip().lower()
                if use_prefix == "o":
                    nb_letters = int(input("Combien de lettres au debut ? "))
                    cesar_bruteforce(msg, prefix_length=nb_letters)
                else:
                    cesar_bruteforce(msg)
            elif mode == "c":
                k = int(input("Cle k: "))
                print("Resultat:", cesar_encrypt(msg, k))
            elif mode == "d":
                k = int(input("Cle k: "))
                print("Resultat:", cesar_decrypt(msg, k))
        elif choice == "2":
            mode = input("c = chiffrer, d = dechiffrer: ").strip().lower()
            msg = input("Message: ")
            key = input("Cle (26 lettres): ")
            if mode == "c":
                print("Resultat:", substitution_encrypt(msg, key))
            elif mode == "d":
                print("Resultat:", substitution_decrypt(msg, key))

        elif choice == "3":
            mode = input("c = chiffrer, d = dechiffrer: ").strip().lower()
            msg = input("Message: ")
            kw = input("Mot-cle: ")
            if mode == "c":
                print("Resultat:", transposition_encrypt(msg, kw))
            elif mode == "d":
                print("Resultat:", transposition_decrypt(msg, kw))

        elif choice == "4":
            break


if __name__ == "__main__":
    main()