# 📚 Jogo de Cadastro com Senhas Suspeitas

## 1. Visão Geral

O **Jogo de Cadastro com Senhas Suspeitas** é uma aplicação interativa desenvolvida em **Python com Streamlit**, cujo objetivo é simular um sistema de cadastro de usuários onde **nem toda senha é aceita**, mesmo que pareça válida à primeira vista.

O sistema avalia automaticamente a senha informada e decide se o cadastro será aceito ou recusado, sem revelar explicitamente os critérios internos de decisão.


## 2. Objetivo do Jogo

* Simular um **processo de cadastro de usuário**
* Trabalhar conceitos de:

  * validação de dados
  * condicionais
  * expressões regulares (Regex)
* Estimular o pensamento lógico e crítico
* Demonstrar como sistemas podem aplicar **regras ocultas** de validação

📌 O jogo não informa ao usuário quais são exatamente as regras da senha.

## 3. Mecânica do Jogo

O jogador interage com o sistema através de um formulário de cadastro simples.

### Etapas:

1. Informar nome de usuário
2. Criar uma senha
3. Submeter o cadastro
4. Receber o resultado do sistema

O sistema então decide se o cadastro é:

* ✅ Aceito
* ❌ Recusado (senha considerada suspeita)


## 4. Regras Visíveis ao Jogador

O jogador **não tem acesso às regras técnicas** da validação da senha.

As únicas informações fornecidas são:

* Se o cadastro foi aceito ou não
* Uma mensagem genérica de sucesso ou falha

Isso garante que:

* O foco esteja na experiência e não na engenharia reversa


## 5. Comportamento do Sistema

### Cadastro aceito

* O sistema confirma o sucesso
* A interface é limpa
* Uma mensagem de parabéns é exibida
* Efeitos visuais podem ser acionados

### Cadastro recusado

* O sistema exibe uma mensagem genérica
* Nenhum detalhe técnico é revelado
* O jogador pode tentar novamente


## 6. Experiência do Usuário

O jogo foi projetado para oferecer:

* Interface simples e intuitiva
* Feedback direto
* Sensação de imprevisibilidade
* Curiosidade sobre o funcionamento interno do sistema

A ausência de explicação detalhada faz parte da proposta do jogo.


## 7. Tecnologias Utilizadas

* **Python**
* **Streamlit**
* Expressões Regulares (Regex)
* Controle de estado de sessão
* HTML e CSS para efeitos visuais


## 8. Segurança e Boas Práticas

O sistema adota boas práticas, como:

* Não expor critérios internos de validação
* Mensagens de erro genéricas
* Separação entre lógica e interface
* Controle de sessão para fluxo correto


## 9. Possibilidades de Expansão

O jogo pode ser expandido para incluir:

* Sistema de pontuação
* Ranking de tentativas
* Diferentes níveis de dificuldade
* Registro de tentativas suspeitas
* Integração com outros jogos do sistema (ex: Login, Aprovação Impossível)


## 10. Considerações Finais

O **Jogo de Cadastro com Senhas Suspeitas** não é apenas sobre criar uma senha, mas sobre **interagir com um sistema que decide por você**.

Ele simula, de forma lúdica e crítica, situações reais onde regras existem, funcionam —
mas **não são explicadas**.

> Nem toda senha fraca é rejeitada.
> Nem toda senha forte é aceita.

