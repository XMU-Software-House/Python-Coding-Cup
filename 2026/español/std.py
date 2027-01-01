try:
    while True:
        print(input().translate({
            ord('Á'): 'A',
            ord('á'): 'a',
            ord('É'): 'E',
            ord('é'): 'e',
            ord('Í'): 'I',
            ord('í'): 'i',
            ord('Ó'): 'O',
            ord('ó'): 'o',
            ord('Ú'): 'U',
            ord('ú'): 'u',
            ord('Ü'): 'U',
            ord('ü'): 'u',
            ord('Ñ'): 'N',
            ord('ñ'): 'n',
            ord('«'): "'",
            ord('»'): "'",
            ord('¿'): None,
            ord('¡'): None
        }))
except:
    pass