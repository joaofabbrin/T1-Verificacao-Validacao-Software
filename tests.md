# Casos de Teste – Validação de CPF

Este documento descreve os casos de teste projetados para o kata de Validação de CPF, relacionando-os às técnicas utilizadas (Testes Baseados em Propriedades e Testes de Mutação).

## 1. Testes Unitários Determinísticos

### CPFs válidos conhecidos

- Entrada: "48836893449", "80491742126", "012.345.678-90"
- Saída esperada: `True`

### CPFs inválidos conhecidos

- Entrada: "123.456.789-10", "111.111.111-11", "000.000.000-00"
- Saída esperada: `False`

### Tamanho incorreto

- Entrada: "12345", "123456789012"
- Saída esperada: `False`

### Caracteres não numéricos

- Entrada: "abc.def.ghi-jk", "123@456#789$"
- Saída esperada: `False`

---

## 2. Testes de Fronteira

- CPF com 10 dígitos → inválido
- CPF com 12 dígitos → inválido
- CPF vazio → inválido
- CPF com espaços extras → inválido

---

## 3. Testes Baseados em Propriedades (Property-Based Testing)

- Gerador de CPFs válidos: cria CPFs aleatórios respeitando o algoritmo da Receita Federal.

  - Propriedade: todo CPF gerado deve ser aceito pelo validador (`validate_cpf(cpf) == True`).

- Gerador de CPFs inválidos: altera dígitos verificadores propositalmente.
  - Propriedade: nenhum CPF gerado deve ser aceito pelo validador (`validate_cpf(cpf) == False`).

---

## 4. Testes de Mutação

- Técnica: MutMut
- Objetivo: avaliar se os testes existentes são capazes de detectar mutações no código `validate_cpf`.
- Resultado: alta taxa de mutantes mortos (robustez da suíte confirmada).

---

## 5. Rastreamento Técnica → Teste

- Unitários: Casos válidos/ inválidos específicos.
- Fronteira: Testes de tamanho, vazio e caracteres inválidos.
- Propriedades: Geração aleatória de CPFs válidos e inválidos.
- Mutação: Avaliação de eficácia da suíte de testes.
