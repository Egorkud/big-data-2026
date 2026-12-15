from src.core.job.reducer import Reducer


class VowelRatioReducer(Reducer):
    def reduce(self, key, values, emit):
        words = vowels = consonants = 0
        for w, v, c in values:
            words += w
            vowels += v
            consonants += c
        avg_v = vowels / words
        avg_c = consonants / words
        share_v = 100 * vowels / (vowels + consonants)
        emit(
            key,
            f"words={words}\tavg_vowels={avg_v:.2f}\tavg_consonants={avg_c:.2f}\t"
            f"vowels={share_v:.1f}%\tconsonants={100 - share_v:.1f}%",
        )
