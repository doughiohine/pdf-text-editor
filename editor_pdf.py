import fitz  # PyMuPDF

def editar_pdf(pdf_entrada, pdf_saida, texto_antigo, texto_novo):
    try:
        doc = fitz.open(pdf_entrada)
        print(f"📄 Abrindo: {pdf_entrada}")

        contador = 0 

        for pagina in doc:
            # Busca todas as ocorrências do texto
            areas = pagina.search_for(texto_antigo)

            for area in areas:
                contador += 1

                # 1. Apaga o texto antigo (Redação)
                pagina.add_redact_annot(area)
                pagina.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE)

                # 2. CALCULA A POSIÇÃO DO NOVO TEXTO
                # ====================================================
                # ÁREA DE CALIBRAGEM (Ajuste Fino)
                # ====================================================
                
                # Tamanho da fonte (Ajuste conforme o documento original)
                tamanho_fonte = 9 
                
                # Ajuste Vertical (Y):
                # Controle de linha de base (baseline).
                # Valores negativos sobem o texto, positivos descem.
                ajuste_vertical = -2
                
                # Ajuste Horizontal (X):
                # Deslocamento lateral se necessário.
                ajuste_horizontal = 0
                
                # ====================================================

                # Define o ponto de partida usando o canto inferior esquerdo da área original
                ponto_x = area.x0 + ajuste_horizontal
                ponto_y = area.y1 + ajuste_vertical
                
                ponto_final = fitz.Point(ponto_x, ponto_y)

                # Insere o novo texto
                pagina.insert_text(
                    ponto_final, 
                    texto_novo, 
                    fontsize=tamanho_fonte, 
                    fontname="helv", # Fonte padrão (Helvética)
                    color=(0, 0, 0)
                )

     
        if contador > 0:
            doc.save(pdf_saida)
            print(f"✅ Sucesso! {contador} trocas realizadas.")
            print(f"💾 Arquivo salvo em: {pdf_saida}")
        else:
            print("⚠️ Texto antigo não encontrado no documento.")

    except Exception as e:
        print(f"❌ Erro ao processar: {e}")

# --- CONFIGURAÇÃO DE EXEMPLO ---
# Para testar, substitua os valores abaixo pelos seus dados ou arquivos de teste.

arquivo_original = "documento_exemplo.pdf"
arquivo_novo = "documento_editado.pdf"

# O script buscará EXATAMENTE este texto para substituir
texto_alvo = "(00) 00000-0000" 
texto_substituto = "(11) 99999-9999"

if __name__ == "__main__":
    editar_pdf(arquivo_original, arquivo_novo, texto_alvo, texto_substituto)