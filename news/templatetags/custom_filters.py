from django import template
from django.template.defaultfilters import stringfilter

register = template.Library()

BAD_WORDS = [
    'редиска', 'сосиска', 'плох', 'дурак', 'идиот',
    'тупой', 'урод', 'гад', 'сволочь'
]


@register.filter()
@stringfilter
def censor(value):
    if not isinstance(value, str):
        raise ValueError(f"Фильтр нельзя применять к {type(value)}")

    result = value

    for bad_word in BAD_WORDS:
        words_in_text = result.split()
        for i, text_word in enumerate(words_in_text):
            if bad_word.lower() in text_word.lower():
                first_letter = text_word[0]
                censored_word = first_letter + '*' * (len(text_word) - 1)
                words_in_text[i] = censored_word

        result = ' '.join(words_in_text)

    return result

@register.filter()
def hide_forbidden(value):
    if not isinstance(value, str):
        raise ValueError(f"Фильтр нельзя применять к {type(value)}")

    words = value.split()
    result = []

    for word in words:
        is_forbidden = False
        for bad_word in BAD_WORDS:
            if bad_word.lower() in word.lower():
                is_forbidden = True
                break

        if is_forbidden and len(word) > 1:
            new_word = word[0] + '*' * (len(word) - 2) + word[-1]
            result.append(new_word)
        else:
            result.append(word)

    return ' '.join(result)