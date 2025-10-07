def validate_cpf(cpf: str) -> bool:

    cpf = ''.join(filter(str.isdigit, cpf))

    if len(cpf) != 11:
        return False

    if cpf == cpf[0] * 11:
        return False

    sum_digits = 0
    for i in range(9):
        sum_digits += int(cpf[i]) * (10 - i)
    first_verifier_digit = 11 - (sum_digits % 11)
    if first_verifier_digit > 9:
        first_verifier_digit = 0

    if int(cpf[9]) != first_verifier_digit:
        return False

    sum_digits = 0
    for i in range(10):
        sum_digits += int(cpf[i]) * (11 - i)
    second_verifier_digit = 11 - (sum_digits % 11)
    if second_verifier_digit > 9:
        second_verifier_digit = 0

    if int(cpf[10]) != second_verifier_digit:
        return False

    return True
