def generate_report(grouped, output_path):
    with open(output_path, "w") as f:
        for r in grouped:
            dur = r['fim'] - r['inicio']

            text = f"""
Trilha: {r['trilha']}
Início: {r['inicio']:.2f}s
Fim: {r['fim']:.2f}s
Duração: {dur:.2f}s
Confiança: {'Alta' if r['similaridade'] > 0.9 else 'Média'}
---------------------------
"""
            print(text)
            f.write(text)