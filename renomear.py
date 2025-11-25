import os

# Caminho da pasta com os arquivos
pasta = r"D:\arquivos_bioinfo"  # altere para sua pasta

# Listar todos os arquivos da pasta
arquivos = os.listdir(pasta)
print("Arquivos originais:", arquivos)

# Renomear arquivos
for i, nome_antigo in enumerate(arquivos, start=1):
    # Pega extensão (.fastq, .fasta, etc.)
    extensao = os.path.splitext(nome_antigo)[1]
    novo_nome = f"sample_{i:02d}{extensao}"

    # Caminho completo (necessário no rename)
    caminho_antigo = os.path.join(pasta, nome_antigo)
    caminho_novo = os.path.join(pasta, novo_nome)

    os.rename(caminho_antigo, caminho_novo)
    print(f"Renomeado: {nome_antigo} -> {novo_nome}")

print("Renomeação concluída!")