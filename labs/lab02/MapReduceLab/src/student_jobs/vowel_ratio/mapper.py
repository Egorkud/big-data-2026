from src.core.job.mapper import Mapper
from src.student_jobs.text_utils import NEUTRAL, VOWELS, letters_only, tokenize


class VowelRatioMapper(Mapper):
    def map(self, record, emit):
        for word in tokenize(record):
            letters = letters_only(word)
            vowels = sum(ch in VOWELS for ch in letters)
            consonants = sum(ch not in VOWELS and ch not in NEUTRAL for ch in letters)
            # ключ з нулями попереду, щоб у вихідному файлі 2 стояло перед 10
            emit(f"{len(letters):02d}", (1, vowels, consonants))
