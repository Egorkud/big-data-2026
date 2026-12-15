from src.core.job.mapper import Mapper
from src.student_jobs.text_utils import letters_only, tokenize

MIN_LENGTH = 6  # довжина більша за 5 символів


class LongWordsMapper(Mapper):
    def map(self, record, emit):
        for word in tokenize(record):
            if len(letters_only(word)) >= MIN_LENGTH:
                emit(word, 1)
