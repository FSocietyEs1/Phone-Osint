import phonenumbers
from phonenumbers import carrier, geocoder
import  requests
from bs4 import BeautifulSoup
from pystyle import Colors, Colorate

def phone_search(phone_number):
    try:
        parsed_number = phonenumbers.parse(phone_number)

        country = geocoder.region_code_for_number(parsed_number)
        country_name = geocoder.description_for_number(parsed_number, "ru")
        phone_carrier = carrier.name_for_number(parsed_number, "ru")
        is_valid = phonenumbers.is_valid_number(parsed_number)
        number_type = phonenumbers.number_type(parsed_number)
        formatted_number = phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.INTERNATIONAL)
        if number_type == phonenumbers.PhoneNumberType.MOBILE:
            number_type_str = "Мобильный"
        elif number_type == phonenumbers.PhoneNumberType.FIXED_LINE:
            number_type_str = "Стационарный"
        elif number_type == phonenumbers.PhoneNumberType.FIXED_LINE_OR_MOBILE:
            number_type_str = "Стационарный или мобильный"
        elif number_type == phonenumbers.PhoneNumberType.TOLL_FREE:
            number_type_str = "Бесплатный"
        elif number_type == phonenumbers.PhoneNumberType.PREMIUM_RATE:
            number_type_str = "Премиум-номер"
        elif number_type == phonenumbers.PhoneNumberType.SHARED_COST:
            number_type_str = "Общие затраты"
        elif number_type == phonenumbers.PhoneNumberType.VOIP:
            number_type_str = "VoIP"
        elif number_type == phonenumbers.PhoneNumberType.UNKNOWN:
            number_type_str = "Неизвестный тип"
        else:
            number_type_str = "Неопределенный тип"

        num = phone_number.replace(" ", "")
        url = "https://phoneradar.ru/phone/?number=%2B" + num
        response = requests.get(url)
        messangers = phone_number.replace("-", "").replace(" ", "").replace("(", "").replace(")", "")

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            paragraphs = soup.find_all("p")

            if paragraphs:

                city_info = paragraphs[1].get_text()
            else:
                return "Информация о городе не найдена."
        else:
            return "Ошибка при запросе к сайту."

        is_valid_text = "Сущевствует" if is_valid else "Не сущевствует"
        print(Colorate.Horizontal(Colors.white_to_green, f'[+] Информация с PhoneRadar: {city_info}\n'
              f'[+] Валидность: {is_valid_text}\n'
              f'[+] Код страны: {country}\n'
              f'[+] Имя страны: {country_name}\n'
              f'[+] Оператор: {phone_carrier}\n'
              f'[+] Тип номера: {number_type_str}\n'
              f'[+] Отформатированный номер: {formatted_number}\n'
              f'[+] WhatsApp: https://wa.me/{messangers}\n'
              f'[+] Telegram: https://t.me/{messangers}\n'
              f'[+] Viber: https://viber.click/{messangers}'))
    except phonenumbers.NumberParseException as e:
        print(f'Ошибка парсинга номера: {str(e)}')
    except Exception as e:
        print(f'Произошла ошибка: {str(e)}')


__add__ = ['phone_search']