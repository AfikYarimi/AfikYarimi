heb_dict = {'א': 1, 'ב': 2, 'ג': 3, 'ד': 4, 'ה': 5, 'ו': 6, 'ז': 7, 'ח': 8, 'ט': 9, 'י': 10, 'כ': 20, 'ל': 30,
            'מ': 40, 'נ': 50, 'ס': 60, 'ע': 70, 'פ': 80, 'צ': 90, 'ק': 100, 'ר': 200, 'ש': 300, 'ת': 400, 'ך': 500, 'ם'
            : 600, 'ן': 700, 'ף': 800, 'ץ': 900}

def gematria(phrase):
    val_list = [heb_dict[c] for c in phrase if heb_dict.get(c) is not None]
    return sum(val_list)


print(gematria("שלום"))
print(gematria("אינפיניטי לאבס"))