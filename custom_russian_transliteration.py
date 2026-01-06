#Custom Russian Transliteration Package
#Samantha Katcher

from transliterate import translit, get_available_language_codes, get_translit_function
from transliterate.discover import autodiscover
from transliterate.base import TranslitLanguagePack, registry

class SKLanguagePack(TranslitLanguagePack):
    language_code = "sk"
    language_name = "Modified Russian"
    
    mapping = (
        "АБВГДЕЗИЙКЛМНОПРСТУФЫЭабвгдезийклмнопрстуфыэ",
        "ABVGDEZIYKLMNOPRSTUFYEabvgdeziyklmnoprstufye"
    )
    
    pre_processor_mapping = {
        "Ё":"YO",
        "Ж":"ZH",
        "Х":"KH",
        "Ц":"TS",
        "Ч":"CH",
        "Ш":"SH",
        "Щ":"SCH",
        "Ъ":"",
        "Ь":"",
        "Ю": "YU",
        "Я":"YA",
        "ё":"yo",
        "ж":"zh",
        "х":"kh",
        "ц":"ts",
        "ч":"ch",
        "ш":"sh",
        "щ":"sch",
        "ъ":"",
        "ь":"",
        "ю": "yu",
        "я":"ya"
    }

print(registry.register(SKLanguagePack))
print(get_available_language_codes())

autodiscover()
#Working with larger data, transliteration function
translit_sk = get_translit_function('sk')
