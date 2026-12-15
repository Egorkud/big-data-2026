import re
import unicodedata

LETTERS = "abcdefghijklmnopqrstuvwxyzабвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
VOWELS = set("aeiouyаеєиіїоуюя")
NEUTRAL = set("ь")  # м'який знак не голосна і не приголосна

# Слово: літери, всередині можуть бути апостроф або дефіс
WORD_RE = re.compile(rf"[{LETTERS}]+(?:['-][{LETTERS}]+)*")
APOSTROPHES = str.maketrans({"’": "'", "ʼ": "'", "`": "'"})


def tokenize(text):
    text = unicodedata.normalize("NFC", str(text)).lower().translate(APOSTROPHES)
    return WORD_RE.findall(text)


def letters_only(word):
    return [ch for ch in word if ch in LETTERS]
