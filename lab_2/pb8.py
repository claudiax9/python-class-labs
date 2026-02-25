# Write a function that converts a number from Arabic numerals to Roman numerals.

def arabic_to_roman(number):
    roman_map = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
        (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
    ]

    result = ""

    for value, symbol in roman_map:
        while number >= value:
            result += symbol
            number -= value

    return result

print(arabic_to_roman(2026))  # output: MMXXVI
print(arabic_to_roman(444))  # output: CDXLIV