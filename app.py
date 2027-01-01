import subprocess


def pedir_nota(mensagem: str) -> float:
    """Pede uma nota válida ao usuário (entre 0.0 e 10.0)."""
    while True:
        try:
            # Aceita tanto vírgula quanto ponto (ex: "8,5" ou "8.5")
            entrada = input(mensagem).replace(",", ".").strip()
            nota = float(entrada)
            if 0.0 <= nota <= 10.0:
                return nota
            print("⚠️ Digite um valor entre 0 e 10.")
        except ValueError:
            print("⚠️ Entrada inválida. Digite apenas números.")


def executar_motor_blood(n1: float, n2: float) -> float:
    """Executa o motor Blood com as duas notas e retorna a média como float."""
    codigo_blood = f"""
fn calcular_media(nota1: f64, nota2: f64) -> f64 {{
    (nota1 + nota2) / 2.0
}}

fn main() -> u8 needs {{ std.sys.Stdio }} fails {{ std.sys.IoError }} {{
    let n1: f64 = {n1};
    let n2: f64 = {n2};
    let media: f64 = calcular_media(n1, n2);
    std.sys.Stdio.write_out("${{media}}\\n")?;
    0
}}
"""
    # Atualiza o arquivo motor.blood com os valores recebidos do usuário
    with open("motor.blood", "w", encoding="utf-8") as arquivo:
        arquivo.write(codigo_blood)

    try:
        resultado = subprocess.run(
            ["blood", "run", "motor.blood"],
            capture_output=True,
            text=True,
            check=True,
        )
        return float(resultado.stdout.strip())
    except FileNotFoundError:
        raise RuntimeError("O comando 'blood' não foi encontrado no PATH.")
    except subprocess.CalledProcessError as erro:
        raise RuntimeError(f"Erro ao executar o motor Blood:\n{erro.stderr}")


def classificar_status(media: float) -> str:
    """Define a situação final do aluno com base na média."""
    if media >= 7.0:
        return "APROVADO ✅"
    elif media >= 5.0:
        return "RECUPERAÇÃO 🟡"
    else:
        return "REPROVADO ❌"


def main():
    print("🎓 Analisador Híbrido de Notas (Python + Blood)")
    print("-" * 46)

    nota1 = pedir_nota("Digite a primeira nota (0 a 10): ")
    nota2 = pedir_nota("Digite a segunda nota (0 a 10): ")

    print("\n⚙️ Enviando notas para o motor Blood...")
    media = executar_motor_blood(nota1, nota2)
    status = classificar_status(media)

    print(f"Média calculada pelo Blood: {media:.2f}")
    print(f"Status final: {status}")


if __name__ == "__main__":
    main()