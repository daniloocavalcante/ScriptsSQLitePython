# Estudos de SQLite com Python

Este repositório reúne alguns scripts feitos para estudar **SQLite utilizando Python**.
A ideia foi praticar operações básicas de banco de dados, começando pela criação de tabelas e evoluindo até consultas envolvendo múltiplas tabelas.

Cada pasta contém um script ou conjunto de scripts focados em um conceito específico.

---

## Script 1

Script voltado para operações de **estrutura de tabelas** no banco de dados.

Aqui são utilizadas as funções SQL:

* `CREATE TABLE`
* `ALTER TABLE`
* `DROP TABLE`

O objetivo é entender como criar, alterar e remover tabelas diretamente pelo Python.

---

## Script 2

Introdução à **conexão com banco de dados SQLite no Python**.

Neste script são vistos conceitos como:

* abrir conexão com o banco
* criar funções em Python para gerenciar essa conexão
* criar tabelas utilizando essas funções

A ideia é começar a organizar melhor o código ao trabalhar com banco de dados.

---

## Script 3

Script simples que cria um banco de dados e **insere o primeiro registro em uma tabela**.

Serve para entender o fluxo básico de:

1. criar o banco
2. criar uma tabela
3. inserir dados

---

## Script 4

Trabalha com operações de manipulação de dados no SQLite.

São utilizadas as funções:

* `INSERT`
* `UPDATE`

O objetivo é entender como inserir novos dados e atualizar registros já existentes.

---

## Script 5

Script simples criado para **popular o banco de dados**.

Ele insere vários registros automaticamente, facilitando a criação de dados para testes.

---

## Script 6

Esse conjunto possui **três arquivos** e trabalha com uma organização um pouco melhor do código.

Arquivos:

* `modelo.py` – define o modelo da estrutura utilizada
* `select.py` – mostra o tipo de dados de todos os registros 
* `tipos_dados.py` – mostra os tipos de dados do registro individual  


A ideia é separar melhor a estrutura dos dados dentro do projeto.

---

## Script 7

Script que trabalha com **relacionamento entre tabelas**.

São utilizadas três tabelas:

* pessoa
* marca
* veículo

Aqui são feitas consultas usando:

* `SELECT`
* `JOIN`
* `ON`

O objetivo é entender como buscar informações relacionando tabelas diferentes.

---

## Script 8

Script mais completo, juntando vários conceitos anteriores.

Ele faz:

1. conexão com banco SQLite
2. criação das tabelas (caso o banco ainda não exista)
3. inserção de três registros
4. consulta usando `SELECT`
5. exibição dos registros encontrados

---

## Tecnologias utilizadas

* Python
* SQLite3
* SQL

---

## Objetivo

Este repositório foi criado apenas para **prática e estudo de banco de dados com Python**, registrando a evolução dos exercícios e experimentos feitos durante o aprendizado.
