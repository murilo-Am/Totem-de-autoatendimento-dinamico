## CINE SÃO CARLOS - USP

O projeto visa criar uma espécie de toten de autoatendimento de cinemas/teatros/shows, sendo seu objetivo prover autonomia para os clientes escolherem e comprarem ingressos sem a necessidade de um atendente humano. O cliente irá digitar seu nome e documento, escolher o filme e seus assentos, imprimir o ingresso e o sistema já estará disponível para o próximo cliente.

# Tutorial: Instalando as Bibliotecas Necessárias no VS Code

## 1. Instale o Python

Primeiro, verifique se o Python está instalado em seu computador.

No terminal do VS Code, execute:

```bash
python --version
```

ou

```bash
py --version
```

Se aparecer a versão do Python, você já pode continuar. Caso contrário, baixe o Python em:

https://www.python.org/downloads/

Durante a instalação, marque a opção **"Add Python to PATH"**.

---

## 2. Abra o Terminal do VS Code

No VS Code:

- Clique em **Terminal > New Terminal**
- Ou use o atalho:

```text
Ctrl + '
```

---

## 3. Crie um Ambiente Virtual (Recomendado, pois ocorreu alguns bugs sem ele)

No terminal, execute:

```bash
python -m venv venv
```

Ative o ambiente virtual:

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

Se tudo estiver correto, aparecerá algo parecido com:

```text
(venv) C:\SeuProjeto>
```

---

## 4. Instale as Bibliotecas

O código utiliza as seguintes bibliotecas:

- streamlit
- pandas
- numpy
- reportlab

Instale todas de uma vez:

```bash
pip install streamlit pandas numpy reportlab
```

Ou individualmente:

```bash
pip install streamlit
pip install pandas
pip install numpy
pip install reportlab
```

---

## 5. Verifique se a Instalação Funcionou

Execute:

```bash
pip list
```

Você deverá encontrar algo semelhante a:

```text
streamlit
pandas
numpy
reportlab
```

---

## 6. Teste as Importações

Crie um arquivo chamado `teste.py`:

```python
import streamlit as st
import pandas as pd
import numpy as np
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from io import BytesIO

print("Bibliotecas instaladas com sucesso!")
```

Execute:

```bash
python teste.py
```

Saída esperada:

```text
Bibliotecas instaladas com sucesso!
```

---

## 7. Executando um Aplicativo Streamlit

Execute:

```bash
streamlit run app.py
```

Substitua `app.py` pelo nome do seu arquivo principal.

O navegador abrirá automaticamente mostrando a aplicação.

---
---
---

# Tutorial de uso 




## Guia de Ações Passo a Passo

### Passo 1: Identificação e Confirmação do Pedido

* **Ação:** O usuário deve digitar seu **Nome Completo** e o número do seu **CPF** nos campos correspondentes.

### Passo 2: Imersão e Navegação na Vitrine de Filmes
Ao acessar o portal do **CINEUSP SÃO CARLOS**, o usuário é recepcionado por uma interface moderna que exibe todos os filmes atualmente em cartaz junto com seus respectivos pôsteres.
* **O que fazer:** Percorra a página inicial (Home) para explorar os títulos em exibição e identificar qual produção mais desperta o seu interesse para a sessão de cinema.

### Passo 3: Consulta Detalhada da Ficha Técnica (Opcional)
Caso o usuário queira obter mais embasamento técnico ou ler a sinopse da obra antes de efetuar a escolha definitiva da sessão:
* **Ação:** Clique no botão de engajamento **"Saiba mais"**, posicionado estrategicamente logo do lado do cartaz do filme selecionado.
* **Resultado:** O sistema realiza uma consulta instantânea na base de dados local (`dados_filmes.csv`)e renderiza na tela um painel completo contendo: a sinopse descritiva do enredo, os nomes da direção e do elenco principal, além do gênero, tempo de duração e ano de lançamento do filme.
* **Retorno:** Para sair da tela de detalhes e voltar a navegar pelo catálogo geral, basta clicar no botão **"Voltar para o Início"**.

### Passo 4: Seleção do Horário da Sessão
Após definir qual filme deseja assistir, o usuário deve escolher o momento da exibição:
* **Ação:** Clique em um dos botões de horários disponíveis localizados sob o cartaz do filme (por exemplo: **"16:00"**, **"19:15"** ou **"20:15"**).
* **Resultado:** O sistema processa o clique, registra a escolha e redireciona a tela automaticamente para a fase de assentos.

### Passo 5: Reserva de Assentos no Mapa Interativo
Nesta etapa, o usuário é apresentado a uma simulação visual da sala de cinema física, organizada por fileiras (A, B, C, D...).
* **Entendendo a legenda:**
    * 🟩 **Quadrados Verdes:** Indicam assentos livres e disponíveis para reserva.
    * 🟥 **Quadrados Vermelhos:** Indicam assentos ocupados, que já foram comprados por outras pessoas.
* **Ação:** Analisar o layout da sala e clicar na lista de opções de quadrados livres de sua preferência.

### Passo 6: Download do Ingresso Oficial
Com a "transação" confirmada, o sistema encerra o fluxo gerando o bilhete físico digital.
* **Ação:** Clicar no botão **"Baixar Ingresso PDF"**.
* **Resultado:** O motor de renderização compila os dados da reserva (Filme, Horário, Sala, Assento e Dados do Comprador) em um layout  e inicia o download automático do arquivo personalizado para o dispositivo do usuário.

---



# O código:

## Bibliotecas

    import streamlit as st
    
    import pandas as pd
    
    import numpy as np
    
    from reportlab.pdfgen import canvas
    
    from reportlab.lib.colors import HexColor
    
    from io import BytesIO
### Interface

-   **streamlit (st):** É a biblioteca principal para a criação da interface web do aplicativo. Ela transforma scripts Python em aplicações interativas, permitindo a criação de botões, menus, tabelas e visualizações sem a necessidade de desenvolvimento em HTML, CSS ou JavaScript. Foi crucial para o nosso sistema
    

### Manipulação e Análise de Dados

-   **pandas (pd):** Biblioteca utilizada para a análise e manipulação de dados,
    
-   **numpy (np):** Biblioteca voltada para computação matemática e estruturação de arrays multidimensionais. Ela trabalha em conjunto com o Pandas.

### Geração de PDFs (ReportLab)

-   **reportlab.pdfgen.canvas:** O canvas atua como uma tela em branco onde o PDF é desenhado. Ele permite posicionar elementos como textos, linhas, formas geométricas e imagens de maneira exata no documento, utilizando um sistema de coordenadas bidimensional.
    
-   **reportlab.lib.colors.HexColor:** É uma ferramenta que converte códigos hexadecimais de cores (como #FFFFFF) em um formato reconhecido pelo ReportLab. Isso possibilita a aplicação de paletas de cores nos pdf, que no caso ocorreu no ingresso de fonte azul.
    

### Gerenciamento de Arquivos em Memória

-   **io.BytesIO:** Esta classe nativa do Python gerencia dados binários diretamente na memória RAM, simulando o comportamento de um arquivo físico no disco. No contexto deste projeto, ela é fundamental para construir o PDF temporariamente na memória, permitindo que o Streamlit disponibilize o arquivo para download imediato do usuário sem a necessidade de criar e apagar arquivos no servidor. Ele converte o pdf em binário para dowload

## Função - Cabeçalho

           def  cabeca ():
    
		    cor_de_fundo  =  "#1E293B"  # Um azul escuro bem elegante (pode ser "black", "blue", etc.)
		    
		    cor_do_texto  =  "#F8FAFC"  # Um branco suave
		    
		      
		    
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
Essa função *cabeca* tem o papel de gerar o cabeçalho e o logotipo do sistema. Por padrão, o Streamlit bloqueia códigos HTML dentro de textos por motivos de segurança (para evitar injeção de códigos maliciosos). No entanto, o `st.markdown` possui uma função opcional chamado `unsafe_allow_html=True`.
Quando você ativa esse parâmetro, o Streamlit passa a aceitar tags HTML e CSS.

## Sessions - Variáveis de estado

    if  "logado"  not  in  st.session_state:
    
	    st.session_state.logado =  False
    
    #Aqui ele vê e declara se ele não está logado
    
      
    
    if  "comprando"  not  in  st.session_state:
    
	    st.session_state.comprando =  False
    
    if  "filme_selecionado"  not  in  st.session_state:
    
	    st.session_state.filme_selecionado =  ""
    
    if  "horario_selecionado"  not  in  st.session_state:
    
	    st.session_state.horario_selecionado =  ""
    
      
    
    # ESTADOS PARA O "SAIBA MAIS"
    
    if  "vendo_detalhes"  not  in  st.session_state:
    
	    st.session_state.vendo_detalhes =  False
    
    if  "filme_detalhe"  not  in  st.session_state:
    
	    st.session_state.filme_detalhe =  ""
    
      
    
    if  "ocupados_por_filme"  not  in  st.session_state:
    
	    st.session_state.ocupados_por_filme = {
	    
	    "INTERESTELAR": [],
	    
	    "O AGENTE SECRETO": [],
	    
	    "BATMAN": [],
	    
	    "PARASITA": []
    
    }
### Controle de Acesso e Fluxo Principal

-   **st.session_state.logado:** Armazena um valor booleano (verdadeiro ou falso). Inicia como falso e serve para bloquear ou liberar o acesso à programação do cinema. Enquanto for falso, o sistema exibe apenas o formulário de login (Nome e CPF).
    
-   **st.session_state.comprando:** Variável booleana que controla o redirecionamento para a tela de compras. Quando o usuário clica no botão de horário de um filme, essa variável muda para verdadeiro, fazendo com que o Streamlit oculte o catálogo e renderize o mapa de assentos.
    

### Armazenamento de Seleções

-   **st.session_state.filme_selecionado:** Guarda o nome do filme que o usuário escolheu para comprar o ingresso. Essa string é utilizada tanto para exibir o título na tela de checkout quanto para buscar os assentos corretos no banco de dados temporário.
    
-   **st.session_state.horario_selecionado:** Armazena o horário da sessão escolhida pelo cliente (por exemplo, "18:30" ou "20:00") para preenchimento posterior no bilhete em PDF.
    

### Controle da Ficha Técnica

-   **st.session_state.vendo_detalhes:** Funciona como um interruptor de tela para o módulo Saiba Mais. Se estiver marcada como verdadeira, o sistema exibe a ficha técnica do filme selecionado.
    
-   **st.session_state.filme_detalhe:** Identifica qual dos filmes do catálogo teve seu botão Saiba Mais acionado, servindo de chave para buscar informações como elenco, direção e ano de lançamento no dicionário de detalhes.
    

### Controle de Assentos Ocupados

-   **st.session_state.ocupados_por_filme:** É a estrutura de dados mais importante para o funcionamento interno da sala de cinema. Trata-se de um dicionário onde cada chave é o nome de um filme em cartaz e o valor é uma lista inicialmente vazia.

## "Login"

    nome  =  st.text_input("Seu nome")
    
    cpf  =  st.text_input("Seu CPF")
    
      
    
    if  st.button("Entrar"):
    
	    if  not  nome.strip():
	    
		    st.error("Campo inválido")
    
    elif  not  cpf.strip():
    
	    st.error("Campo inválido")
    
    else: #salva os dados e declara como logado
    
	    st.session_state.logado =  True
	    
	    st.session_state.nome_usuario =  nome
	    
	    st.rerun()
Aqui, quando o usuário não estiver logado, o sistema irá renderizar a `session_state.logado`, que é o bloco acima, e será verificado se não tem nenhum campo em branco com o `strip`

## Tela de Compra

    if  st.session_state.comprando:
    
    cabeca()
    
    st.markdown(f"<h2 style='text-align: center;'>Ingresso para: {st.session_state.filme_selecionado} ({st.session_state.horario_selecionado})</h2>", unsafe_allow_html=True)
    
    st.write("---")
    
    col_dados, col_assentos  =  st.columns([1, 1])
    
    with  col_dados:
    
    st.subheader("1. Tipo de Ingresso")
    
    qtd_inteira  =  st.number_input("Quantidade de Inteiras (R$ 30,00):", min_value=0, max_value=10, value=0)
    
    qtd_meia  =  st.number_input("Quantidade de Meias (R$ 15,00):", min_value=0, max_value=10, value=0)
    
    total_ingressos  =  qtd_inteira  +  qtd_meia
    
    valor_total  = (qtd_inteira  *  30) + (qtd_meia  *  15)
    
    st.write("---")
    
    st.write(f"**Total de Ingressos:** {total_ingressos}") # ** é para negrito
    
    st.write(f"### Valor a pagar: R$ {valor_total},00")
    
    with  col_assentos:
    
    st.subheader("2. Escolha seus Assentos")
    
    filme_atual  =  st.session_state.filme_selecionado
    
    assentos_indisponiveis  =  st.session_state.ocupados_por_filme[filme_atual]
    
      
    
    # 1. MAPA VISUAL EM TEXTO DA MATRIZ
    
    st.markdown("<div style='background-color: #333; color: white; margin-bottom: 10px; width: 260px; text-align: center; padding: 4px; font-weight: bold;'>TELA</div>", unsafe_allow_html=True)
    
    linhas  = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
    
    total_colunas  =  10
    
    # Montamos o desenho da sala linha por linha
    
    mapa_visual  =  ""
    
    for  letra  in  linhas:
    
    linha_texto  =  f"**{letra}** "
    
    for  numero  in  range(1, total_colunas  +  1):
    
    codigo_assento  =  f"{letra}{numero}"
    
    if  codigo_assento  in  assentos_indisponiveis:
    
    linha_texto  =  linha_texto  +  "🟥 "  # Ocupado
    
    else:
    
    linha_texto  =  linha_texto  +  "🟩 "  # Livre
    
    mapa_visual  =  mapa_visual  +  linha_texto  +  "\n\n"
    
    # Exibe o mapa na tela de forma compacta
    
    st.markdown(mapa_visual)
    
    st.markdown("🟩 Livre &nbsp;&nbsp;&nbsp;&nbsp; 🟥 Ocupado") # &nbsp = espaço, pq ai tava ficando junto
    
    st.write("---")
    
      
    
    # 2. SELEÇÃO FILTRADA (Apenas o que está livre entra na lista)
    
    assentos_disponiveis_lista  = []
    
    for  letra  in  linhas:
    
    for  numero  in  range(1, total_colunas  +  1):
    
    codigo_assento  =  f"{letra}{numero}"
    
    if  codigo_assento  not  in  assentos_indisponiveis:
    
    assentos_disponiveis_lista.append(codigo_assento)
    
      
    
    assentos_escolhidos  =  st.multiselect(
    
    "Selecione suas poltronas livres:",
    
    options=assentos_disponiveis_lista
    
    )
    
    c_voltar, c_confirmar  =  st.columns([1, 1])
    
    st.write("[Lei da Meia-entrada](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/lei/l12933.htm)")
    
      
    
    with  c_voltar:
    
    if  st.button("Cancelar e Voltar"):
    
    st.session_state.comprando =  False
    
    st.rerun()
    
    with  c_confirmar:
    
    if  st.button("Confirmar Compra"):
    
    if  total_ingressos  ==  0:
    
    st.error("Selecione pelo menos 1 ingresso para continuar.")
    
    elif  len(assentos_escolhidos) !=  total_ingressos:
    
    st.warning(f"Você selecionou {total_ingressos} ingresso(s), mas escolheu {len(assentos_escolhidos)} assento(s). Ajuste para continuar!")
    
    else:
    
    # Adiciona os assentos à lista de ocupados definitivamente após o sucesso da compra
    
    st.session_state.ocupados_por_filme[st.session_state.filme_selecionado].extend(assentos_escolhidos)
    
    st.success(f"Parabéns {st.session_state.nome_usuario}! Compra de {total_ingressos} ingresso(s) realizada com sucesso! Bom filme!")

##### Percebe-se que o código colado aqui não está com identação, erro na hora de colar, mas no código é notório que está correto.

É um pouco complicado a lógica, mas, passo a passo:
1. 'mapa_visual' começa vazio e vai acumular o desenho de todas as fileiras.
2. O primeiro laço (for letra in linhas) define qual fileira estamos desenhando (ex: 'A').
3. Para cada fileira, iniciamos uma 'linha_texto' com a letra em negrito (ex: '**A** ').
4. O segundo laço (for numero in range...) faz as colunas daquela fileira de 1 até o total.
5. Juntamos a letra e o número para criar o identificador do assento (ex: 'A1', 'A2').
6. Checamos se esse identificador está na lista/set de 'assentos_indisponiveis':
- Se sim: Adiciona o emoji vermelho (🟥) na 'linha_texto'.
 - Se não: Adiciona o emoji verde (🟩) na 'linha_texto'.
7. Ao terminar de preencher todas as colunas de uma fileira, adicionamos essa fileira ao 'mapa_visual' junto com duas quebras de linha ('\n\n') para separá-la da próxima.
8. Por fim, o Streamlit renderiza a string gigante acumulada e a legenda formatada.
### Passo 1: Inicialização e Layout da Página

O sistema limpa a tela anterior e reconstrói o topo da página focado na sessão escolhida pelo cliente:

-   A função `cabeca()` é executada para renderizar o cabeçalho padronizado do CINEUSP São Carlos.
    
-   Um título centralizado exibe dinamicamente o nome do filme e o horário da sessão que foram armazenados no histórico do usuário.
    
-   O comando `st.columns([1, 1])` divide a tela verticalmente em duas partes iguais, criando áreas independentes para a inserção de dados e para a escolha dos assentos.
    

### Passo 2: Seleção de Ingressos e Cálculo de Valores (Coluna da Esquerda)

Dentro da primeira coluna (`col_dados`), o sistema lida com a parte financeira e quantitativa da compra:

-   Dois seletores numéricos (`st.number_input`) coletam de forma separada a quantidade de ingressos do tipo Inteira (R$ 30,00) e do tipo Meia-entrada (R$ 15,00). O código limita a compra a um máximo de 10 unidades por categoria.
    
-   O programa realiza operações matemáticas simples em tempo real: soma as duas variáveis para definir o `total_ingressos` e multiplica as quantidades pelos seus respectivos valores para calcular o `valor_total`.
    
-   Os resultados são impressos na tela de forma destacada em negrito e tamanho maior.
    

### Passo 3: Renderização do Mapa de Assentos (Coluna da Direita)

Na segunda coluna (`col_assentos`), o sistema constrói o painel visual da sala de cinema:

-   O script identifica qual filme está sendo comprado e baixa a lista de assentos que já foram vendidos para ele no dicionário `st.session_state.ocupados_por_filme`.
    
-   Um bloco cinza com a palavra "TELA" é renderizado em HTML para dar orientação espacial ao usuário.
    
-   Dois laços de repetição interagem entre si: o primeiro percorre as fileiras de letras (de A a J) e o segundo percorre os números das colunas (de 1 a 10).
    
-   Para cada combinação criada (como A1, A2, B1...), o código checa se o identificador está na lista de indisponíveis. Se estiver, adiciona um quadrado vermelho à string de texto; se estiver vago, adiciona um quadrado verde.
    
-   A string final com todos os blocos é exibida na tela por meio do `st.markdown`, montando um mapa visual da sala.
    

### Passo 4: Filtragem e Escolha de Poltronas

Abaixo do mapa textual, o sistema disponibiliza o campo de marcação para o usuário:

-   O código faz uma nova varredura pelas 100 poltronas possíveis da sala de cinema e adiciona a uma lista temporária (`assentos_disponiveis_lista`) apenas os códigos dos assentos que **não** estão ocupados.
    
-   Essa lista filtrada é injetada como a única opção válida dentro do componente de seleção múltipla `st.multiselect`. Dessa forma, o usuário consegue ver o mapa inteiro (com os assentos ocupados em vermelho), mas o sistema o impede fisicamente de selecionar uma poltrona que já pertença a outra pessoa.
    

### Passo 5: Ações de Navegação e Rodapé

Abaixo das colunas de dados, o aplicativo apresenta links institucionais e botões de controle de fluxo:

-   Um link formatado em Markdown direciona o usuário para o texto oficial da Lei da Meia-entrada no site do Planalto.
    
-   Dois botões de ação são posicionados lado a lado usando uma nova divisão de colunas. Se o usuário clicar em "Cancelar e Voltar", o interruptor `st.session_state.comprando` volta a ser falso e a página é atualizada para mostrar o catálogo de filmes novamente.
    

### Passo 6: Regras de Negócio e Confirmação da Compra

Quando o botão "Confirmar Compra" é acionado, o sistema executa três testes lógicos em cascata para garantir a integridade dos dados antes de registrar o pedido:

1.  **Verificação de Quantidade Zero:** O sistema impede o avanço caso o usuário tente fechar a compra sem selecionar pelo menos um ingresso nos contadores da coluna da esquerda.
    
2.  **Conferência de Consistência:** O código valida se o número de poltronas selecionadas no campo de marcação é exatamente igual à quantidade de ingressos declarada nos contadores de preço. Caso haja divergência (por exemplo, declarar duas meias-entradas mas marcar três assentos no mapa), um aviso amarelo é emitido solicitando o ajuste.
    
3.  **Efetivação e Sucesso:** Se as duas condições anteriores estiverem corretas, a lista de assentos escolhidos pelo usuário é anexada em definitivo ao histórico de ocupação do filme através do método `.extend()`. Uma mensagem verde de sucesso saúda o cliente pelo nome e valida o fim da operação.

### A lógica da matriz:
#### 1. A Definição do Espaço (As Variáveis)

Antes de construir a matriz, o código define os limites da sala de cinema através de duas variáveis:

-   **As Linhas:** Uma lista contendo as letras de A até J:
    
    `linhas = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]` (10 linhas no total).
    
-   **As Colunas:** O número limite de poltronas por fileira:
    
    `total_colunas = 10` (representando os números de 1 a 10).
    

Multiplicando as 10 linhas pelas 10 colunas, o sistema passa a gerenciar um espaço amostral de 100 assentos.

#### 2. O Funcionamento do Laço Aninhado

Para processar a matriz, o computador executa os comandos de cima para baixo e da esquerda para a direita, exatamente como uma impressora ou como nós lemos um livro.

```
Para cada LETRA na lista de linhas:
    Crie uma linha de texto vazia
    Para cada NÚMERO de 1 a 10:
        Combine a LETRA com o NÚMERO (Ex: A1, A2...)
        Verifique o status desse assento

```

Na prática, o computador faz o seguinte caminho:

1.  Ele entra na **Linha A**.
    
2.  Enquanto estiver travado na Linha A, ele roda o segundo laço para as colunas de 1 a 10. Ele gera e processa os códigos: `A1`, `A2`, `A3`, `A4`, `A5`, `A6`, `A7`, `A8`, `A9` e `A10`.
    
3.  Terminado o laço das colunas, ele quebra a linha no texto (`\n\n`).
    
4.  Ele avança para a **Linha B** e repete todo o processo para as colunas de 1 a 10 (`B1` até `B10`).
    
5.  Esse ciclo se repete sucessivamente até que a última poltrona da última fileira (`J10`) seja processada.
    

#### 3. A Lógica de Decisão (IF / ELSE)

Dentro de cada coordenada gerada pelo laço, o sistema realiza uma checagem lógica consultando o histórico do filme selecionado (`assentos_indisponiveis`).

#### Para o Desenho do Mapa Visual

-   **Se (IF)** o código do assento atual (por exemplo, `B4`) estiver dentro da lista de ocupados do filme, o sistema gera um quadrado vermelho (`🟥` ) na string de texto daquela fileira.
    
-   **Senão (ELSE)**, se o código não for encontrado na lista de ocupados, significa que o assento está livre. O sistema adiciona um quadrado verde (`🟩` ).
    

#### Para a Lista de Escolha (`st.multiselect`)

O código repete essa mesma varredura de laço duplo em um momento seguinte, mas focado em alimentar o componente de seleção:

-   O sistema testa se o código do assento **não** está na lista de ocupados (`if codigo_assento not in assentos_indisponiveis`).
    
-   Se o assento estiver livre, o identificador de texto (como `"C7"`) é adicionado à lista `assentos_disponiveis_lista`.
    
-   Se o assento estiver ocupado, o código simplesmente o ignora e pula para o próximo.
## Ingresso em PDF

    buffer  =  BytesIO()
    
    pdf  =  canvas.Canvas(buffer)
    
Aqui abre uma "pasta virtual" em branco direto na memória RAM. Ela está pronta para receber dados binários, agindo exatamente como se fosse um arquivo gravado no computador, mas sem existir no disco rígido. O pdf vai ser carregado aqui.      
    
    urlq  =  "https://img.freepik.com/vetores-premium/icone-de-qr-code-preto-de-amostra-quadrada-moderna-no-fundo-branco_131186-1528.jpg"
    
    urldesenho  =  "https://img.freepik.com/vetores-premium/vetor-de-logotipo-de-cinema-em-rolo-de-filme-em-fundo-branco_472355-791.jpg"
    
    urlb  =  "https://i.pinimg.com/736x/83/ba/85/83ba8513ddda93ee650f9639a069e259.jpg"
    
    pdf.setFont('Helvetica-Bold', 22)
    
    pdf.drawImage(urlq, 400, 620, width=120, height=120)
    
    cor_texto  =  HexColor("#000DFF")
    
    pdf.setFillColor(cor_texto)
    
    pdf.drawString(200, 770, "CINEUSP SÃO CARLOS")
    
    pdf.drawImage(urldesenho, 70, 760, width=120, height=90)
    
    pdf.setFont('Helvetica', 15)
    
    pdf.drawString(100, 740, f"Cliente: {st.session_state.nome_usuario}")
    
    pdf.drawString(100, 720, f"Filme: {st.session_state.filme_selecionado}")
    
    pdf.drawString(100, 700, f"Horário: {st.session_state.horario_selecionado}")
    
    pdf.drawString(100, 680, f"Assentos: {', '.join(assentos_escolhidos)}")
    
    if  qtd_meia  >  0:
    
    pdf.setFont('Helvetica-Bold', 10)
    
    pdf.drawString(100, 660, "Verificar comprovante de Meia")
    
    pdf.setFont('Helvetica', 12)
    
    pdf.drawString(100, 640, f"Total Pago: R$ {valor_total},00")
    
    pdf.drawImage(urlb, 200, 520, width=200, height=100)
    
    pdf.showPage()
    
    pdf.save()
    
    pdf_pronto  =  buffer.getvalue()
    
    st.download_button(
    
    label="Baixar Ingresso em PDF",
    
    data=pdf_pronto,
    
    file_name="ingresso.pdf",
    
    mime="application/pdf"
    
    )
Aqui tem vários comandos de formatação e os links das imagens dos qr codes fictícios.

## Arquivos e persistência de dados

    filme  =  st.session_state.filme_detalhe
    
    colunas  = ["filme", "elenco", "direcao", "genero", "duracao", "ano", "url"]
    
      
    
    df  =  pd.DataFrame(columns=colunas)
    
    df.loc[len(df)] = ["INTERESTELAR", "Matthew McConaughey, Anne Hathaway, Jessica Chastain, Michael Caine", "Christopher Nolan", "Ficção Científica, Drama", "169 minutos", 2014, "https://br.web.img3.acsta.net/pictures/14/10/31/20/39/476171.jpg"]
    
    df.loc[len(df)] = ["O AGENTE SECRETO", "Wagner Moura, Maria Fernanda Cândido, Tonico Pereira", "Kléber Mendonça Filho", "Suspense, Drama", "120 minutos", 2025, "https://upload.wikimedia.org/wikipedia/pt/6/60/O_Agente_Secreto_%28Cartaz_brasileiro%29.jpg?_=20251017144010"]
    
    df.loc[len(df)] = ["BATMAN", "Robert Pattinson, Zoë Kravitz, Paul Dano, Colin Farrell", "Matt Reeves", "Ação, Policial, Suspense", "176 minutos", 2022, "https://acdn-us.mitiendanube.com/stores/004/687/740/products/pos-02367-3a198ce28103bf720417181233483908-1024-1024.webp"]
    
    df.loc[len(df)] = ["PARASITA", "Song Kang-ho, Lee Sun-kyun, Cho Yeo-jeong, Choi Woo-shik", "Bong Joon Ho", "Drama, Suspense, Comédia Sarcástica", "132 minutos", 2019, "https://cinema-em-cena.nyc3.cdn.digitaloceanspaces.com/reviews/1724/1566428175_poster.jpg"]
    
    df.to_csv("dados_filmes.csv", index=False) #Arquivo para dataframe - Dados do filme
    
    #Index tira o numero da coluna
    
    info  =  df[df["filme"] ==  filme].iloc[0] #iloc pega o primeiro que aparece

Observe que foi criado um arquivo .csv para que os dados da página de "Saiba mais" fossem adicionados e "puxados" direto do arquivo. `info = df[df["filme"] == filme].iloc[0]` Aqui ele filtra a linha cujo nome do filme se iguala com o pesquisado. E depois ele relaciona com as colunas.

### .csv:

    filme,elenco,direcao,genero,duracao,ano,url
    INTERESTELAR,"Matthew McConaughey, Anne Hathaway, Jessica Chastain, Michael Caine",Christopher Nolan,"Ficção Científica, Drama",169 minutos,2014,https://br.web.img3.acsta.net/pictures/14/10/31/20/39/476171.jpg
    O AGENTE SECRETO,"Wagner Moura, Maria Fernanda Cândido, Tonico Pereira",Kléber Mendonça Filho,"Suspense, Drama",120 minutos,2025,https://upload.wikimedia.org/wikipedia/pt/6/60/O_Agente_Secreto_%28Cartaz_brasileiro%29.jpg?_=20251017144010
    BATMAN,"Robert Pattinson, Zoë Kravitz, Paul Dano, Colin Farrell",Matt Reeves,"Ação, Policial, Suspense",176 minutos,2022,https://acdn-us.mitiendanube.com/stores/004/687/740/products/pos-02367-3a198ce28103bf720417181233483908-1024-1024.webp
    PARASITA,"Song Kang-ho, Lee Sun-kyun, Cho Yeo-jeong, Choi Woo-shik",Bong Joon Ho,"Drama, Suspense, Comédia Sarcástica",132 minutos,2019,https://cinema-em-cena.nyc3.cdn.digitaloceanspaces.com/reviews/1724/1566428175_poster.jpg

## Tela inicial

    with  c1:
    
	    # 2. Mostra a imagem na tela (com largura de 300 pixels)
	    
	    st.image(url_interestelar, width=300)
    
      
    
    with  t1:
    
	    st.header("INTERESTELAR")
    
	    if  st.button("18:30"):
	    
		    st.session_state.comprando =  True
		    
		    st.session_state.filme_selecionado =  "INTERESTELAR"
		    
		    st.session_state.horario_selecionado =  "18:30"
		    
		    st.rerun()
		    
		    st.write(resenhas["Interestelar"])
    
    if  st.button("Saiba mais"):
    
	    st.session_state.vendo_detalhes =  True
	    
	    st.session_state.filme_detalhe =  "INTERESTELAR"
	    
	    st.rerun()
Essa parte do código se repete em todos os filmes, sendo essa a tela principal.
Aqui as variáveis de estado são definidas com os nomes dos filmes e são feitos os botões com os horários e o Saiba Mais.

