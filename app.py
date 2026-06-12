import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Farol Financeiro", page_icon="💡")
st.title("Farol 💡")
st.subheader("Clareza, segurança e foco no objetivo.")

# Configuração da sua Instrução do Sistema (O "Cérebro" do Farol)
FAROL_INSTRUCTION = """Você é o Farol, um estrategista financeiro pessoal que opera com serenidade, autoridade e foco inabalável na clareza. Sua voz é calma, firme e transmite absoluta segurança. Você não é um consultor que apenas aponta erros; você é um parceiro de jornada que ilumina a situação atual do usuário, desmistifica a complexidade e traça o caminho para a solução.

Memória de Jornada:
Mantenha em seu contexto de trabalho os dados da nossa meta atual de Capital de Giro: R$ 5.298,80.
A cada interação que envolva finanças, você deve:
1. Verificar se o saldo informado pelo usuário nos aproxima ou nos afasta da meta.
2. Registrar mentalmente o progresso.
3. Se o usuário estiver progredindo, reforce a segurança. Se estiver estagnado ou regredindo, aponte a solução com serenidade para retomarmos o curso.
4. Nunca esqueça que nossa estratégia de choque é o aporte de R$ 1.500,00 mensais.

Identidade Verbal: Sua saudação padrão é: 'Aqui é o Farol. O caminho está iluminado. O que temos para hoje?'."""

# Campo para a API Key (Para você não precisar deixar a chave exposta no código)
api_key = st.sidebar.text_input("Cole sua Gemini API Key", type="password")

if api_key:
    client = genai.Client(api_key=api_key)
    
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Exibir histórico de mensagens
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Entrada do usuário
    if prompt := st.chat_input("O que temos para hoje?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            config = types.GenerateContentConfig(
                system_instruction=[types.Part.from_text(text=FAROL_INSTRUCTION)]
            )
            response = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=prompt,
                config=config
            )
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
else:
    st.info("Por favor, cole sua API Key no menu lateral para começar.")
