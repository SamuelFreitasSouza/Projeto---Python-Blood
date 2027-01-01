# 🎓 Analisador Híbrido de Notas (Python + Blood)

Um projeto prático de integração entre duas linguagens de paradigmas diferentes: **Python** (para interação com o usuário, validação de dados e orquestração) e **Blood** (como motor de cálculo tipado, com sistema explícito de efeitos e falhas).

Desenvolvido com foco em portfólio e boas práticas de engenharia de software (modularização, separação de responsabilidades e comunicação entre processos).

---

## 🏗️ Como funciona a arquitetura

O projeto separa a interface de quem faz o cálculo:

```text
Usuário (Terminal)
   │  digita nota1 e nota2
   ▼
app.py (Python)
   │  valida entradas (0 a 10) e invoca subprocess.run(["blood", "run", "motor.blood"])
   ▼
motor.blood (Blood 0.0.30)
   │  calcula a média em função pura e escreve em stdout (needs { std.sys.Stdio } fails { std.sys.IoError })
   ▼
app.py (Python)
   │  lê o stdout, converte para float e classifica o status
   ▼
Resultado formatado no terminal (APROVADO / RECUPERAÇÃO / REPROVADO)    