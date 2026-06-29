import streamlit as st
import pandas as pd
import numpy as np
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from io import BytesIO

def cabeca ():
    """
    Renderiza o cabeçalho feito diretamente aqui da aplicação CINEUSP SÃO CARLOS.

    Utiliza componentes HTML e CSS via Streamlit para estilizar
    o fundo, a cor do texto, o alinhamento e as bordas da div.
    """

    cor_de_fundo = "#1E293B"  # Um azul escuro 
    cor_do_texto = "#F8FAFC"  # Um branco

    # O parâmetro unsafe_allow_html=True é necessário para que o Streamlit
    # renderize as tags HTML (div, h1) e os estilos CSS em vez de exibi-los como texto puro.

    st.markdown(
        f"""
        <div style="
            background-color: {cor_de_fundo}; 
            padding: 20px; 
            border-radius: 10px; 
            text-align: center;
            margin-bottom: 20px;
        ">
            <h1 style="color: {cor_do_texto}; margin: 0; font-family: sans-serif;">
                CINEUSP SÃO CARLOS
            </h1>
            
        </div>
        """, 
        unsafe_allow_html=True
    )

if "logado" not in st.session_state:
    st.session_state.logado = False
#Aqui ele vê e declara se ele não está logado

if "comprando" not in st.session_state:
    st.session_state.comprando = False
if "filme_selecionado" not in st.session_state:
    st.session_state.filme_selecionado = ""
if "horario_selecionado" not in st.session_state:
    st.session_state.horario_selecionado = ""

# ESTADOS PARA O "SAIBA MAIS"
if "vendo_detalhes" not in st.session_state:
    st.session_state.vendo_detalhes = False
if "filme_detalhe" not in st.session_state:
    st.session_state.filme_detalhe = ""

if "ocupados_por_filme" not in st.session_state:
    st.session_state.ocupados_por_filme = {
        "INTERESTELAR": [],
        "O AGENTE SECRETO": [],
        "BATMAN": [],
        "PARASITA": []
    }

if not st.session_state.logado:
    cabeca()
    
    st.markdown(
    '<p style="text-align: center;">Insira seu nome e seu CPF:</p>', #HTML pq nn tem como alinhar no st
    unsafe_allow_html=True
    )

    nome = st.text_input("Seu nome")
    cpf = st.text_input("Seu CPF")

    if st.button("Entrar"):
        if not nome.strip():
            st.error("Campo inválido")
        elif not cpf.strip():
            st.error("Campo inválido")
    
        else: #salva os dados e declara como logado
            st.session_state.logado = True
            st.session_state.nome_usuario = nome
            st.rerun()
else:
    #--------------------TELA DE COMPRA--------------------------------
    if st.session_state.comprando:
        cabeca() 

        

        
        st.markdown(f"<h2 style='text-align: center;'>Ingresso para: {st.session_state.filme_selecionado} ({st.session_state.horario_selecionado})</h2>", unsafe_allow_html=True)
        st.write("---")
        
        col_dados, col_assentos = st.columns([1, 1])
        
        with col_dados:
            st.subheader("1. Tipo de Ingresso")
            qtd_inteira = st.number_input("Quantidade de Inteiras (R$ 30,00):", min_value=0, max_value=10, value=0)
            qtd_meia = st.number_input("Quantidade de Meias (R$ 15,00):", min_value=0, max_value=10, value=0)
            
            total_ingressos = qtd_inteira + qtd_meia
            valor_total = (qtd_inteira * 30) + (qtd_meia * 15)
            
            st.write("---")
            st.write(f"**Total de Ingressos:** {total_ingressos}") # ** é para negrito
            st.write(f"### Valor a pagar: R$ {valor_total},00") #"#" é para deixar o texto maior
            
            
               # LÓGICA DE CONSTRUÇÃO DO MAPA VISUAL DA SALA:
               #  Este bloco funciona como uma varredura de matriz (linhas e colunas):
                # 1. 'mapa_visual' começa vazio e vai acumular o desenho de todas as fileiras.
                # 2. O primeiro laço (for letra in linhas) define qual fileira estamos desenhando (ex: 'A').
                # 3. Para cada fileira, iniciamos uma 'linha_texto' com a letra em negrito (ex: '**A** ').
                # 4. O segundo laço (for numero in range...) faz as colunas daquela fileira de 1 até o total.
                # 5. Juntamos a letra e o número para criar o identificador do assento (ex: 'A1', 'A2').
                # 6. Checamos se esse identificador está na lista/set de 'assentos_indisponiveis':
                # - Se sim: Adiciona o emoji vermelho (🟥) na 'linha_texto'.
                # - Se não: Adiciona o emoji verde (🟩) na 'linha_texto'.
                # 7. Ao terminar de preencher todas as colunas de uma fileira, adicionamos essa fileira 
                # ao 'mapa_visual' junto com duas quebras de linha ('\n\n') para separá-la da próxima.
                # 8. Por fim, o Streamlit renderiza a string gigante acumulada e a legenda formatada.

            
            
        with col_assentos:
            st.subheader("2. Escolha seus Assentos")
            
            filme_atual = st.session_state.filme_selecionado
            assentos_indisponiveis = st.session_state.ocupados_por_filme[filme_atual]

            # 1. MAPA VISUAL EM TEXTO DA MATRIZ 
            st.markdown("<div style='background-color: #333; color: white; margin-bottom: 10px; width: 260px; text-align: center; padding: 4px; font-weight: bold;'>TELA</div>", unsafe_allow_html=True)
            
            linhas = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
            total_colunas = 10
            
            # Montamos o desenho da sala linha por linha
            mapa_visual = ""
            for letra in linhas: #Para cada letra que estiver dentro da lista chamada linhas
                linha_texto = f"**{letra}** "
                for numero in range(1, total_colunas + 1):
                    codigo_assento = f"{letra}{numero}"
                    if codigo_assento in assentos_indisponiveis:
                        linha_texto = linha_texto + "🟥 " # Ocupado
                    else:
                        linha_texto = linha_texto + "🟩 " # Livre
                mapa_visual = mapa_visual + linha_texto + "\n\n"
            
            # Exibe o mapa na tela de forma compacta
            st.markdown(mapa_visual)
            st.markdown("🟩 Livre &nbsp;&nbsp;&nbsp;&nbsp; 🟥 Ocupado") # &nbsp = espaço, pq ai tava ficando junto
            st.write("---")

            # SELEÇÃO FILTRADA (Apenas o que está livre entra na lista)
            assentos_disponiveis_lista = []
            for letra in linhas:
                for numero in range(1, total_colunas + 1):
                    codigo_assento = f"{letra}{numero}"
                    if codigo_assento not in assentos_indisponiveis:
                        assentos_disponiveis_lista.append(codigo_assento)

            assentos_escolhidos = st.multiselect(
                "Selecione suas poltronas livres:",
                options=assentos_disponiveis_lista
            )
            
        c_voltar, c_confirmar = st.columns([1, 1])
        
        st.write("[Lei da Meia-entrada](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/lei/l12933.htm)")

        with c_voltar:
            if st.button("Cancelar e Voltar"):
                st.session_state.comprando = False
                st.rerun()
                
        with c_confirmar:
            if st.button("Confirmar Compra"):
                if total_ingressos == 0:
                    st.error("Selecione pelo menos 1 ingresso para continuar.")
                elif len(assentos_escolhidos) != total_ingressos:
                    st.warning(f"Você selecionou {total_ingressos} ingresso(s), mas escolheu {len(assentos_escolhidos)} assento(s). Ajuste para continuar!")
                else:
                    # Adiciona os assentos à lista de ocupados definitivamente após o sucesso da compra
                    st.session_state.ocupados_por_filme[st.session_state.filme_selecionado].extend(assentos_escolhidos)
                    st.success(f"Parabéns {st.session_state.nome_usuario}! Compra de {total_ingressos} ingresso(s) realizada com sucesso! Bom filme!")
        
                    
                    

                    
                    buffer = BytesIO()
                    pdf = canvas.Canvas(buffer)

                    
                    urlq = "https://img.freepik.com/vetores-premium/icone-de-qr-code-preto-de-amostra-quadrada-moderna-no-fundo-branco_131186-1528.jpg"
                    urldesenho = "https://img.freepik.com/vetores-premium/vetor-de-logotipo-de-cinema-em-rolo-de-filme-em-fundo-branco_472355-791.jpg"
                    urlb = "https://i.pinimg.com/736x/83/ba/85/83ba8513ddda93ee650f9639a069e259.jpg"
                    pdf.setFont('Helvetica-Bold', 22)
                    pdf.drawImage(urlq, 400, 620, width=120, height=120)
                    cor_texto = HexColor("#000DFF")
                    pdf.setFillColor(cor_texto)
                    pdf.drawString(200, 770, "CINEUSP SÃO CARLOS")
                    pdf.drawImage(urldesenho, 70, 760, width=120, height=90)
                    pdf.setFont('Helvetica', 15)
                    pdf.drawString(100, 740, f"Cliente: {st.session_state.nome_usuario}")
                    pdf.drawString(100, 720, f"Filme: {st.session_state.filme_selecionado}")
                    pdf.drawString(100, 700, f"Horário: {st.session_state.horario_selecionado}")
                    pdf.drawString(100, 680, f"Assentos: {', '.join(assentos_escolhidos)}")
                    if qtd_meia > 0:
                        pdf.setFont('Helvetica-Bold', 10)
                        pdf.drawString(100, 660, "Verificar comprovante de Meia")
                    pdf.setFont('Helvetica', 12)
                    pdf.drawString(100, 640, f"Total Pago: R$ {valor_total},00")
                    pdf.drawImage(urlb, 200, 520, width=200, height=100)
                    
                    pdf.showPage()
                    pdf.save()
                    
                    pdf_pronto = buffer.getvalue()
                    
                    st.download_button(
                        label="Baixar Ingresso em PDF",
                        data=pdf_pronto,
                        file_name="ingresso.pdf",
                        mime="application/pdf"
                    )

    #-------------------- TELA DE DETALHES DO FILME --------------------
    elif st.session_state.vendo_detalhes:
        cabeca()
        filme = st.session_state.filme_detalhe
        colunas = ["filme", "elenco", "direcao", "genero", "duracao", "ano", "url"]

        df = pd.DataFrame(columns=colunas)
        df.loc[len(df)] = ["INTERESTELAR", "Matthew McConaughey, Anne Hathaway, Jessica Chastain, Michael Caine", "Christopher Nolan", "Ficção Científica, Drama", "169 minutos", 2014, "https://br.web.img3.acsta.net/pictures/14/10/31/20/39/476171.jpg"]
        df.loc[len(df)] = ["O AGENTE SECRETO", "Wagner Moura, Maria Fernanda Cândido, Tonico Pereira", "Kléber Mendonça Filho", "Suspense, Drama", "120 minutos", 2025, "https://upload.wikimedia.org/wikipedia/pt/6/60/O_Agente_Secreto_%28Cartaz_brasileiro%29.jpg?_=20251017144010"]
        df.loc[len(df)] = ["BATMAN", "Robert Pattinson, Zoë Kravitz, Paul Dano, Colin Farrell", "Matt Reeves", "Ação, Policial, Suspense", "176 minutos", 2022, "https://acdn-us.mitiendanube.com/stores/004/687/740/products/pos-02367-3a198ce28103bf720417181233483908-1024-1024.webp"]
        df.loc[len(df)] = ["PARASITA", "Song Kang-ho, Lee Sun-kyun, Cho Yeo-jeong, Choi Woo-shik", "Bong Joon Ho", "Drama, Suspense, Comédia Sarcástica", "132 minutos", 2019, "https://cinema-em-cena.nyc3.cdn.digitaloceanspaces.com/reviews/1724/1566428175_poster.jpg"]
    
        df.to_csv("dados_filmes.csv", index=False) #Arquivo para dataframe - Dados do filme
                                                    #Index tira o numero da coluna
        
        info = df[df["filme"] == filme].iloc[0] #iloc pega o primeiro que aparece
        
        col_img, col_info = st.columns([1, 2])
        with col_img:
            st.image(info["url"], width=250)
            
        with col_info:
            st.title(info["filme"])
            st.write(f"**Direção:** {info['direcao']}")
            st.write(f"**Elenco Principal:** {info['elenco']}")
            st.write(f"**Gênero:** {info['genero']}")
            st.write(f"**Duração:** {info['duracao']}")
            st.write(f"**Ano de Lançamento:** {info['ano']}")
        
        if st.button("Voltar para os Filmes"):
            st.session_state.vendo_detalhes = False
            st.session_state.filme_detalhe = ""
            st.rerun()

    #-------------------- TELA PRINCIPAL (LISTA DE FILMES) --------------------
    else:
        cabeca()
        st.write("Filmes de hoje:")

        resenhas = {
                "Interestelar" : "Em um futuro onde a Terra está morrendo devido à escassez de alimentos e tempestades de poeira, um grupo de astronautas liderado pelo ex-piloto Cooper embarca em uma missão desesperada. Eles atravessam um buraco de minhoca no espaço à procura de um novo planeta habitável para garantir a sobrevivência da humanidade. ",
                "Agente" : "A trama acompanha Marcelo (Wagner Moura), um especialista em tecnologia que foge de um passado misterioso e activities subversivas em São Paulo para buscar refúgio no Recife. Ele logo percebe que está sob vigilância constante e precisa lutar pela sobrevivência. ",
                "Batman" : "A lenda do Cavaleiro das Trevas acompanha Bruce Wayne, um bilionário que, após o assassinato brutal de seus pais, dedica sua vida a combater o crime. Sem superpoderes, ele usa intelecto, artes marciais e muito dinheiro para aterrorizar o submundo de Gotham City.",
                "Parasita" : "Toda a família de Ki-taek está desempregada, vivendo em um porão sujo e apertado. Por obra do acaso, ele começa a dar aulas de inglês para uma garota de família rica. Fascinados com a vida luxuosa destas pessoas, pai, mãe e filhos bolam um plano para se infiltrar também na abastada família, um a um. No entanto, os segredos e mentiras necessários à ascensão social cobram o seu preço.",

        }
        # 1. Copia o link do poster do filme
        url_interestelar = "https://br.web.img3.acsta.net/pictures/14/10/31/20/39/476171.jpg"
        url_agentesecreto = "https://upload.wikimedia.org/wikipedia/pt/6/60/O_Agente_Secreto_%28Cartaz_brasileiro%29.jpg?_=20251017144010"
        url_batman = "https://acdn-us.mitiendanube.com/stores/004/687/740/products/pos-02367-3a198ce28103bf720417181233483908-1024-1024.webp"
        url_parasita = "https://cinema-em-cena.nyc3.cdn.digitaloceanspaces.com/reviews/1724/1566428175_poster.jpg"

        c1, t1 = st.columns([1,2]) #Separar uma linha em 2 colunas
        c2, t2 = st.columns([1,2])
        c3, t3 = st.columns([1,2])
        c4, t4 = st.columns([1,2])

        with c1:
            # 2. Mostra a imagem na tela (com largura de 300 pixels)
            st.image(url_interestelar, width=300)

        with t1:
            st.header("INTERESTELAR")
            if st.button("18:30"):
                st.session_state.comprando = True
                st.session_state.filme_selecionado = "INTERESTELAR"
                st.session_state.horario_selecionado = "18:30"
                st.rerun()
                
            st.write(resenhas["Interestelar"])
            
            if st.button("Saiba mais"):
                st.session_state.vendo_detalhes = True
                st.session_state.filme_detalhe = "INTERESTELAR"
                st.rerun()

        with c2:
                # 2. Mostra a imagem na tela (com largura de 300 pixels)
            st.image(url_agentesecreto, width=300)

        with t2:
            st.header("O AGENTE SECRETO")
            #Cria um botão logo embaixo da foto para a pessoa clicar
            if st.button("20:00"):
                st.session_state.comprando = True
                st.session_state.filme_selecionado = "O AGENTE SECRETO"
                st.session_state.horario_selecionado = "20:00"
                st.rerun()
            st.write(resenhas["Agente"])
            
            if st.button("Saiba mais"):
                st.session_state.vendo_detalhes = True
                st.session_state.filme_detalhe = "O AGENTE SECRETO"
                st.rerun()

        with c3:
            # 2. Mostra a imagem na tela (com largura de 300 pixels)
            st.image(url_batman, width=300)

        with t3:
            st.header("BATMAN")
            # 3. Cria um botão logo embaixo da foto para a pessoa clicar
            if st.button("20:15"):
                st.session_state.comprando = True
                st.session_state.filme_selecionado = "BATMAN"
                st.session_state.horario_selecionado = "20:15"
                st.rerun()
            st.write(resenhas["Batman"])
            
            if st.button("Saiba mais"):
                st.session_state.vendo_detalhes = True
                st.session_state.filme_detalhe = "BATMAN"
                st.rerun()

        with c4:
            # 2. Mostra a imagem na tela (com largura de 300 pixels)
            st.image(url_parasita, width=300)
            
        with t4:
            st.header("PARASITA")
            # 3. Cria um botão  logo embaixo da foto para a pessoa clicar
            if st.button("19:15"):
                st.session_state.comprando = True
                st.session_state.filme_selecionado = "PARASITA"
                st.session_state.horario_selecionado = "19:15"
                st.rerun()
            st.write(resenhas["Parasita"])
            
            if st.button("Saiba mais"):
                st.session_state.vendo_detalhes = True
                st.session_state.filme_detalhe = "PARASITA"
                st.rerun()

        if st.button("Voltar"):
            st.session_state.logado = False
            st.rerun()