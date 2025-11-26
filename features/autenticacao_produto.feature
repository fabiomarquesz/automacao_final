# language: pt

Funcionalidade: Cadastro de Produtos

  Cenario: Cadastrar produto com imagem com sucesso
    Dado que acesso o site do projeto
    Quando eu faço login
    E cadastro um novo produto com imagem
    Entao o produto deve ser salvo e tiro um print