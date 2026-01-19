import os
import shutil  

# Definir o alvo
diretorio_script = os.path.dirname(os.path.abspath(__file__))
pasta_alvo = os.path.join(diretorio_script, "Inbox_Empresa")

# Criar novas pastas
pasta_financeiro = os.path.join(pasta_alvo, "Financeiro")
pasta_rh = os.path.join(pasta_alvo, "RH")
pasta_diversos = os.path.join(pasta_alvo, "Diversos")

print(f"--- Criando pastas em: {pasta_alvo} ---")
os.makedirs(pasta_financeiro, exist_ok=True)
os.makedirs(pasta_rh, exist_ok=True)
os.makedirs(pasta_diversos, exist_ok=True)
print("Pastas criadas com sucesso!")

# Lista de palavras-chave para cada categoria
ARQUIVOS_FINANCEIROS = ["boleto", "fatura", "nota fiscal", "recibo", "nfe", "nf-e","pagamento","comprovante", "vendas", "orcamento","financeiro"]
ARQUIVOS_RH = ["curriculo", "cv", "contrato", "admissao", "demissao", "folha de pagamento", "beneficios", "funcionario", "colaborador", "rh"]

print(f"--- Organizando arquivos em: {pasta_alvo} ---")
arquivos = os.listdir(pasta_alvo)
for arquivo in arquivos:
    if arquivo in ["Financeiro", "RH", "Diversos"]:
        continue

    caminho_origem = os.path.join(pasta_alvo, arquivo)
    if os.path.isfile(caminho_origem):

        if any(palavra in arquivo.lower() for palavra in ARQUIVOS_FINANCEIROS):
            shutil.move(caminho_origem, os.path.join(pasta_financeiro, arquivo))
            print(f"✅ Movido para Financeiro: {arquivo}")
            
        elif any(palavra in arquivo.lower() for palavra in ARQUIVOS_RH):
            shutil.move(caminho_origem, os.path.join(pasta_rh, arquivo))
            print(f"✅ Movido para RH: {arquivo}")
            
        else:
            shutil.move(caminho_origem, os.path.join(pasta_diversos, arquivo))
            print(f"✅ Movido para Diversos: {arquivo}")
print("--- Organização concluída! ---")



