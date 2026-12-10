from pathlib import Path
import shutil

print("=" * 35)
print("       SMART ORGANIZER")
print("=" * 35)

# Remove espaços e aspas extras caso você use "Copiar como caminho"
caminho = input("\nDigite o caminho da pasta: ").strip().strip('"').strip("'")
pasta = Path(caminho)

if not pasta.exists() or not pasta.is_dir():
    print(f"\nCaminho inválido: '{pasta}'. Verifique se digitou corretamente.")
else:
    print("\nPasta encontrada! Iniciando análise...\n")

    tipos_arquivos = {
        "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".jfif", ".webp"],
        "Documentos": [".pdf", ".docx", ".txt"],
        "Planilhas": [".xlsx", ".csv"],
        "Áudio": [".mp3", ".wav", ".flac"],
        "Vídeos": [".mp4", ".avi", ".mkv"],
        "Arquivos Compactados": [".zip", ".rar", ".tar.gz"]
    }
    

    organizados = 0
    ignorados = 0

    for arquivo in pasta.iterdir():
        if not arquivo.is_file():
            continue

        categoria_encontrada = None
        nome = arquivo.name.lower()

        for categoria, extensoes in tipos_arquivos.items():
            if any(nome.endswith(ext) for ext in extensoes):
                categoria_encontrada = categoria
                break

        if categoria_encontrada is None:
            print(f"[IGNORADO] {arquivo.name}")
            ignorados += 1
            continue

        # Usa explicitamente categoria_encontrada
        pasta_destino = pasta / categoria_encontrada
        pasta_destino.mkdir(exist_ok=True)

        destino = pasta_destino / arquivo.name
        contador = 1

        while destino.exists():
            # Garante que extensões duplas como .tar.gz não quebrem
            extensao_completa = "".join(arquivo.suffixes)
            nome_base = arquivo.name[:-len(extensao_completa)] if extensao_completa else arquivo.stem
            
            novo_nome = f"{nome_base}_{contador}{extensao_completa}"
            destino = pasta_destino / novo_nome
            contador += 1

        shutil.move(str(arquivo), str(destino))
        print(f"[ORGANIZADO] {arquivo.name} -> {categoria_encontrada}")
        organizados += 1

    print("\n" + "=" * 35)
    print("       ORGANIZAÇÃO CONCLUÍDA")
    print("=" * 35)
    print(f"Arquivos organizados: {organizados}")
    print(f"Arquivos ignorados: {ignorados}")