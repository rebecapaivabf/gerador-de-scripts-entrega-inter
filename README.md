# gerador-de-scripts-entrega-inter
Gerador em Python que cria JSONs automaticamente a partir de um arquivo .txt (na mesma pasta) contendo a lista de JSONs a processar. O script localiza os arquivos no diretório, consolida as saídas e ao final gera o arquivo ScriptGerado.sql pronto para uso. Uso simples e rápido.

# Gerador automático de JSON + ScriptGerado.sql

Projeto em **Python** para gerar/consolidar **JSONs automaticamente** com base em um arquivo `.txt` contendo a lista de JSONs a processar.  
**Premissa:** o gerador e o `.txt` devem estar na **mesma pasta** dos JSONs. Ao final, é criado o arquivo **`ScriptGerado.sql`**.

---

## Estrutura esperada

Mantenha tudo no mesmo diretório:

- `gerador.py` (ou o nome do seu script Python)
- `lista.txt` (arquivo `.txt` com a relação dos JSONs)
- `*.json` (arquivos JSON referenciados no `.txt`)

--- ## Como funciona 

1. O script lê o arquivo `.txt` com a lista de JSONs. 2. Para cada item da lista, verifica se o JSON correspondente existe na pasta. 3. Com base nos JSONs encontrados, gera a saída final. 4. Cria/atualiza o arquivo **`ScriptGerado.sql`** no mesmo diretório. 
--- ## Pré-requisitos - Python 3.x 
--- ## Como executar No terminal, dentro da pasta do projeto: ```bash python gerador.py 

ScriptGerado.sql

