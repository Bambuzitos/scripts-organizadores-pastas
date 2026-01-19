import os
import shutil

# Definir o alvo
diretorio_script = os.path.dirname(os.path.abspath(__file__))
pasta_alvo = os.path.join(diretorio_script, "Downloads_Bagunça")

# Criar novas pastas
pasta_docs = os.path.join(pasta_alvo, "Documentos")
pasta_imgs = os.path.join(pasta_alvo, "Imagens")
pasta_plan = os.path.join(pasta_alvo, "Planilhas")
pasta_outros = os.path.join(pasta_alvo, "Outros")

print(f"--- Criando pastas em: {pasta_alvo} ---")
os.makedirs(pasta_docs, exist_ok=True)
os.makedirs(pasta_imgs, exist_ok=True)
os.makedirs(pasta_plan, exist_ok=True)
os.makedirs(pasta_outros, exist_ok=True)
print("Pastas criadas com sucesso!")

print(f"--- Organizando arquivos em: {pasta_alvo} ---")
arquivos = os.listdir(pasta_alvo)

for arquivo in arquivos:
    if arquivo in ["Documentos", "Imagens", "Planilhas", "Outros"]:
        continue
    caminho_origem = os.path.join(pasta_alvo, arquivo)
    
    if os.path.isfile(caminho_origem):
        
        if arquivo.lower().endswith(".pdf") or arquivo.lower().endswith(".docx"):
            shutil.move(caminho_origem, os.path.join(pasta_docs, arquivo))
            print(f"✅ Movido para Docs: {arquivo}")
            
        elif arquivo.lower().endswith(".xlsx"):
            shutil.move(caminho_origem, os.path.join(pasta_plan, arquivo))
            print(f"✅ Movido para Planilhas: {arquivo}")
            
        elif arquivo.lower().endswith(".png") or arquivo.lower().endswith(".jpg") or arquivo.lower().endswith(".jpeg"):
            shutil.move(caminho_origem, os.path.join(pasta_imgs, arquivo))
            print(f"✅ Movido para Imagens: {arquivo}")
            
        else:
       
            shutil.move(caminho_origem, os.path.join(pasta_outros, arquivo))
            print(f"✅ Movido para Outros: {arquivo}")
print("--- Organização concluída! ---")
