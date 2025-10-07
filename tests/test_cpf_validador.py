import pytest
from src.cpf_validador import validate_cpf

# Testes para CPFs válidos conhecidos
@pytest.mark.parametrize("cpf", [
    "012.345.678-90",
    "987.654.321-00",
    "48836893449",
    "80491742126",
])
def test_valid_cpf(cpf):
    assert validate_cpf(cpf)

# Testes para CPFs inválidos conhecidos
@pytest.mark.parametrize("cpf", [
    "123.456.789-10",
    "111.111.111-11",
    "000.000.000-00",
    "222.222.222-22",
    "12345",
    "123456789012",
    "abc.def.ghi-jk",
    "12345678900",
])
def test_invalid_cpf(cpf):
    assert not validate_cpf(cpf)

def test_cpf_ten_digits():
    assert not validate_cpf("1234567890")

def test_cpf_twelve_digits():
    assert not validate_cpf("123456789012")

def test_empty_cpf():
    assert not validate_cpf("")

def test_cpf_with_spaces():
    assert not validate_cpf(" 123.456.789-00 ")

def test_cpf_special_chars():
    assert not validate_cpf("123@456#789$")

def generate_cpf(valid=True):
    import random

    def calculate_verifier_digit(base_cpf_str):
        if len(base_cpf_str) == 9:
            weights = range(10, 1, -1)
        else:
            weights = range(11, 1, -1)
        total = sum(int(digit) * weight for digit, weight in zip(base_cpf_str, weights))
        remainder = total % 11
        return 0 if remainder < 2 else 11 - remainder

    while True:
        nine_digits = [str(random.randint(0, 9)) for _ in range(9)]
        base_cpf = "".join(nine_digits)

        d1 = str(calculate_verifier_digit(base_cpf))
        d2 = str(calculate_verifier_digit(base_cpf + d1))
        generated_cpf = base_cpf + d1 + d2

        if valid:
            if generated_cpf != generated_cpf[0] * 11:
                return generated_cpf
        else:
            invalid_cpf = list(generated_cpf)
            invalid_cpf[10] = str((int(invalid_cpf[10]) + 1) % 10)
            return "".join(invalid_cpf)

@pytest.mark.parametrize("_", range(100))
def test_random_valid_cpf(_):
    cpf = generate_cpf(valid=True)
    assert validate_cpf(cpf)

@pytest.mark.parametrize("_", range(100))
def test_random_invalid_cpf(_):
    cpf = generate_cpf(valid=False)
    assert not validate_cpf(cpf)
