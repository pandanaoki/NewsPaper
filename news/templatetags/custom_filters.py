import re

from django import template


register = template.Library()

BAD_WORDS = [
    'редиска',
    'дурак',
    'болван',
]


@register.filter()
def censor(value):
    if not isinstance(value, str):
        raise TypeError('Фильтр censor применяется только к строкам.')

    pattern = r'\b(' + '|'.join(BAD_WORDS) + r')\b'

    def replace_word(match):
        word = match.group()
        return word[0] + '*' * (len(word) - 1)

    return re.sub(pattern, replace_word, value, flags=re.IGNORECASE)