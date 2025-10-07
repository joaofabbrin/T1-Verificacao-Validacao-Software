# Kata: Validação de CPF – Verificação e Validação de Software

## Descrição

Este projeto implementa um validador de CPF em Python e aplica múltiplas técnicas de teste de software (unitários, baseados em propriedades e mutação), conforme o Trabalho T1 da disciplina Verificação e Validação de Software.

## Funcionalidades

- Validação de CPF
- Remoção de caracteres não numéricos
- Verificação de tamanho (11 dígitos)
- Rejeição de CPFs com todos os dígitos iguais
- Cálculo e validação dos dois dígitos verificadores

---

## Técnicas de Teste Utilizadas

- Testes Unitários: com `pytest` para CPFs válidos/ inválidos conhecidos.
- Testes Baseados em Propriedades (PBT): geração de CPFs aleatórios válidos e inválidos.
- Testes de Mutação: com `mutmut`, avaliando robustez da suíte.
- Cobertura de Código: com `pytest-cov` (100% cobertura).

## Contribuições

- João: Implementação da função `validate_cpf` e documentação dos casos de teste (`tests.md`).
- Hélio: Implementação dos testes unitários e baseados em propriedades.
- Lucca: Configuração do MutMut, cobertura com pytest-cov e escrita da resenha crítica.

## Como Executar

### Instalar dependências

pip install -r requirements.txt
