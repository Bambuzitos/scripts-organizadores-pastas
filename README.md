# 🐍 Python Automation Toolkit

Este repositório contém uma coleção de scripts em Python desenvolvidos para automatizar a organização de arquivos em ambientes corporativos e pessoais. O objetivo é eliminar tarefas repetitivas de triagem manual, aumentando a produtividade.

## 📂 Projetos Incluídos

### 1. Organizador Downloads (`organizador_downloads.py`)
Um script clássico que limpa pastas de downloads bagunçadas.
- **Funcionalidade:** Escaneia uma pasta alvo e distribui os arquivos baseados em seu formato.
- **Categorias Automáticas:**
  - 📄 **Documentos:** `.pdf`, `.docx`
  - 📊 **Planilhas:** `.xlsx`
  - 🖼️ **Imagens:** `.jpg`, `.png`, `.jpeg`
  - 📂 **Outros:** Arquivos não mapeados.

### 2. Organizador Semântico (`organizador_semantico.py`)
Um classificador inteligente focado em **regras de negócio**. Diferente do organizador comum, este script lê o **nome** do arquivo para entender o contexto, independente da extensão.
- **Funcionalidade:** Utiliza palavras-chave para categorizar documentos de diferentes setores.
- **Regras de Negócio:**
  - 💰 **Financeiro:** Detecta termos como "boleto", "nfe", "fatura", "pagamento".
  - 👥 **RH:** Detecta termos como "contrato", "cv", "holerite", "demissão".
- **Tecnologia:** Utiliza a função `any()` para varredura otimizada de listas de palavras-chave.

## 🚀 Sobre

### Pré-requisitos
- Python 3.x instalado.
- Bibliotecas nativas (não é necessário `pip install`).

### 🛠️ Tecnologias Utilizadas
- os: Manipulação de sistema de arquivos e caminhos.

- shutil: Operações de alto nível (mover arquivos).

Desenvolvido por Arthur 🚀