import os
import shutil

caminho = input("Qual o caminho completo que voce quer organizar? ")

for file in os.listdir(caminho):

    filename, file_extencion = os.path.splitext(file)
    file_extencion = file_extencion[1:]


    caminhos_organizadas = f"{caminho}/{file_extencion}"

    if not os.path.isdir(caminhos_organizadas):
        os.mkdir(caminhos_organizadas)

    shutil.move(f"{caminho}/{file}", f"{caminhos_organizadas}/{file}")

print("caminho organizada com sucesso!!")