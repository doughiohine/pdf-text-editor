#  PDF Text Replacer (Automated PDF Editor)

Este é um script em Python desenvolvido para automatizar a edição de textos específicos dentro de arquivos PDF, preservando ao máximo o layout original. 

O projeto surgiu da necessidade de atualizar informações de contato (como números de telefone) em currículos e documentos legados onde o arquivo editável original não estava disponível.

##  Funcionalidades

- **Busca e Substituição:** Localiza strings exatas dentro do PDF e as substitui.
- **Preservação de Layout:** Utiliza o método de "Redação" (Redaction) para limpar a área antiga antes de escrever a nova.
- **Ajuste Fino de Coordenadas:** Possui um sistema de calibragem (offset X/Y) para garantir que o novo texto fique perfeitamente alinhado com a linha base original.
- **Processamento em Lote:** O script varre todas as páginas do documento automaticamente.

##  Tecnologias Utilizadas

- **Python 3**
- **PyMuPDF (fitz):** Biblioteca robusta para renderização e manipulação de arquivos PDF.

## Como usar

### 1. Pré-requisitos

Certifique-se de ter o Python instalado. Em seguida, instale a biblioteca necessária:

pip install pymupdf

## 2. Configuração
Abra o arquivo editor_pdf.py e edite a seção de dados no final do arquivo:

arquivo_original = "seu_arquivo.pdf"
arquivo_novo = "arquivo_saida.pdf"

texto_alvo = "(00) 0000-0000"      # O que você quer apagar
texto_substituto = "(11) 91234-5678" # O que você quer escrever

## 3. Executando
Rode o script no terminal:

python editor_pdf.py

## Detalhes Técnicos
Um dos maiores desafios ao editar PDFs programaticamente é que eles não funcionam como arquivos de texto (.txt). Eles funcionam baseados em coordenadas absolutas.

Para resolver o problema de sobreposição de texto, implementei a seguinte lógica:

Identify: O script localiza a bounding box (caixa delimitadora) do texto antigo.

Redact: Aplica uma anotação de redação para "apagar" visualmente o conteúdo antigo.

Insert: Insere o novo texto calculando o Point (ponto de inserção) baseado nas coordenadas x0 e y1 da caixa antiga, com um ajuste vertical (ajuste_vertical) para corrigir diferenças de altura da fonte.

## Autor

Desenvolvido por Douglas Hiohine, estudante de Engenharia de Software focado em soluções Back-end.
Este projeto é parte do meu portfólio de estudos em automação com Python.