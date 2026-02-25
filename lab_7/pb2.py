def este_telefon_valid(numar):
    if not (numar.startswith('+') or numar.startswith('0')):
        return False

    cifre_de_verificat = numar[1:] if numar.startswith('+') else numar
    if not cifre_de_verificat.isdigit():
        return False

    if numar.startswith('+407'):
        return len(numar) == 12
    elif numar.startswith('07'):
        return len(numar) == 10

    return False