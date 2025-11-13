from enum import Enum

class Reason(str, Enum):
    NO_INTERNET = "нет доступа к сети"
    NO_PHONE = "не работает телефон"
    NO_EMAIL = "не приходят письма"