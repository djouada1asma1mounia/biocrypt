# BioCrypt — CryptoBox (TP1 & TP2)

## Structure du dépôt

```text
biocrypt/
├── README.md
├── tp1_cryptobox/
│   ├── cryptobox.py
│   └── francais.txt
└── tp2_vigenere/
    ├── vigenere.py
    └── solve_tp2.py
```

- **`tp1_cryptobox/cryptobox.py`** : Chiffrement et déchiffrement par César, Substitution et Transposition par colonnes, avec force brute César et filtrage optionnel via `francais.txt`.
- **`tp1_cryptobox/francais.txt`** : Liste de mots français utilisée pour filtrer les résultats de force brute.
- **`tp2_vigenere/vigenere.py`** : Module Vigenère (Partie A) et casseur automatique par fréquence de la lettre `E` (Partie B), accompagné d'un menu interactif.
- **`tp2_vigenere/solve_tp2.py`** : Script exécutant la résolution des trois textes du Groupe 13 pour le TP2.

## Comment lancer les outils

Depuis la racine du dépôt (`biocrypt/`) dans un terminal :

### TP1 — CryptoBox

```bash
python tp1_cryptobox/cryptobox.py
```

### TP2 — Vigenère et Casseur (menu interactif)

```bash
python tp2_vigenere/vigenere.py
```

### TP2 — Résolution automatique (Groupe 13)

```bash
python tp2_vigenere/solve_tp2.py
```

## Fonctionnement des algorithmes

### TP1 · Brique 1

- **César** : Nettoie le texte en majuscules `A-Z` puis décale chaque lettre de `k` positions modulo 26 (`(pos + k) % 26` pour chiffrer, `(pos - k) % 26` pour déchiffrer). La force brute teste `k` de `1` à `25` et peut filtrer les candidats selon une zone (`full`, `start`, `middle`, `end`) à l'aide de `francais.txt`.
- **Substitution** : Associe chaque lettre de l'alphabet `A-Z` à la lettre correspondante d'une clé de 26 lettres unique.
- **Transposition par colonnes** : Écrit le texte en lignes de la longueur du mot-clé (complétées par `X` si nécessaire), ordonne les colonnes selon l'ordre alphabétique des lettres du mot-clé, et lit le texte colonne par colonne.

### TP2 · Partie A — Module Vigenère

- **Normalisation** : Le texte est mis en majuscules et les accents sont retirés, tout en conservant les espaces, chiffres et signes de ponctuation tels quels.
- **Décalage conditionnel** : Chaque lettre `A-Z` est décalée selon la lettre courante de la clé (`A = 0` à `Z = 25`) : `(pos + cle_pos) % 26` au chiffrement et `(pos - cle_pos) % 26` au déchiffrement. Les caractères hors `A-Z` sont recopiés sans faire avancer l'index de la clé.

### TP2 · Partie B — Casseur de Vigenère

1. **Extraction des lettres** : Seules les lettres `A-Z` du texte chiffré sont conservées.
2. **Découpage en colonnes** : Les lettres sont réparties dans `L` colonnes selon leur position modulo `L`.
3. **Fréquence du `E`** : Dans chaque colonne, la lettre la plus fréquente est repérée en supposant qu'elle correspond à un `E` chiffré.
4. **Calcul de la clé** : Pour chaque colonne, le décalage est calculé par `(pos_lettre - pos_E) % 26`, donnant la lettre correspondante de la clé de longueur `L`.
5. **Vérification** : La clé assemblée est passée au déchiffrement Vigenère pour vérifier que le texte clair est lisible en français.

## Captures d'écran
![Capture TP2 2](capture3_tp2.png)
![Capture TP2 2](capture_tp2.png)
![Capture TP2 3](capture2_tp2.png)
