import streamlit as st
import re
import time

st.set_page_config(page_title="App com senhas suspeitas", layout="centered")



validacoes = {
    r"(.)\1{2,}": "Caracteres repetidos mais de duas vezes seguidas.",
    r"(12345678|senhasenha|admin123|password123|qwerty12|)": "Senha fraca detectada.",
    r"^[0-9]+$": "Senha apenas numérica.",
    r"^[a-zA-Z]+$": "Senha apenas alfabética.",
    r".{0,8}": "Senha muito curta.",
}

def ordem_decrescente(s):
    numeros = [int(n) for n in re.findall(r"\d", s)]
    return numeros == sorted(numeros, reverse=True)

def alterna_letra_numero(s):
    return re.fullmatch(r"([a-zA-Z]\d)+", s) is not None

def valida_senha(senha):
    for padrao, mensagem in validacoes.items():
        if re.search(padrao, senha.lower()):
            return False, mensagem
        
        if ordem_decrescente(senha):
            return False, "Fora de ordem."
        
        if not alterna_letra_numero(senha):
            return False, "Sem alternância."
        return True, "Cadastro realizado com sucesso!!"
    
if "cadastrado" not in st.session_state:
    st.session_state.cadastrado = False

if not st.session_state.cadastrado:
    st.title("Cadastro com senhas suspeitas")

    username = st.text_input("Username: ")
    password = st.text_input("Senha: ", type="password")
    
    if st.button("Cadastrar"):
        suspeita, mensagem = valida_senha(password)
        if not username or not password:
            st.warning("Preencha todos os campos.")
        elif suspeita:
            st.error("Usuário ou senha inválidos.")
            st.write(mensagem)
        else:
            st.session_state.cadastrado = True
            st.success("Parabéns !!!!")
            st.rerun()
else:
    st.balloons()
    time.sleep(0.5)
    st.snow()
    st.markdown(
        """
        <style>
        .fade-in {
            animation: fadeIn 2s;
            text-align: center;
            margin-top: 120px;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        </style>
        <div class= "fade-in">
            <h1 style="color: green;">Cadastro realizado com sucesso!</h1>
        </div>
        """, unsafe_allow_html=True
                )