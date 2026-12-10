# 📂 Smart Organizer

Automação em Python desenvolvida para organizar pastas desordenadas (como `Downloads` ou `Área de Trabalho`) categorizando arquivos automaticamente por extensão, sem risco de sobrescrever arquivos duplicados.

---

## 🎯 O Problema que Resolve
Com o tempo, pastas de uso diário acumulam dezenas de PDFs, imagens, planilhas e arquivos compactados misturados. Fazer essa triagem manualmente consome tempo e pode causar perda de arquivos se houver nomes repetidos.

O **Smart Organizer** resolve isso em segundos analisando qualquer diretório informado pelo usuário, criando subpastas por categoria e movendo cada arquivo com segurança.

---

## ✨ Funcionalidades
- **Seleção Dinâmica:** Funciona em qualquer diretório do sistema informado via terminal.
- **Categorização Automática:** Separa arquivos em *Imagens, Documentos, Planilhas, Áudio, Vídeos* e *Arquivos Compactados*.
- **Prevenção de Sobrescrita (Safe Rename):** Caso já exista um arquivo com o mesmo nome no destino, o script adiciona um sufixo incremental (`arquivo_1.pdf`, `arquivo_2.pdf`) automaticamente.
- **Relatório de Execução:** Exibe no terminal o status individual de cada arquivo e um resumo final de itens organizados e ignorados.

---

## 🛠️ Tecnologias Utilizadas
* **Python 3**
* **Pathlib** (manipulação moderna e multiplataforma de caminhos e diretórios)
* **Shutil** (movimentação segura de arquivos)
