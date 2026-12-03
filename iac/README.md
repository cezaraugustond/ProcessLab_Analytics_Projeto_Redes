# Infraestrutura como Código (IaC) e Manuais — Superset

Este diretório reúne todos os arquivos declarativos de automação necessários para provisionar, configurar e validar a plataforma  **Superset** — tanto nos **servidores físicos em rack do Laboratório** (`Servidor-SUPERSET` e `Servidor-DATABASE`) quanto em uma instância **Amazon EC2 (AWS)** para testes e validação.

---

## 1. Estrutura dos Arquivos na Pasta `iac/`

| Arquivo | Finalidade |
| :--- | :--- |
| **`Dockerfile`** | Estende a imagem oficial `apache/superset:latest` instalando drivers PostgreSQL (`psycopg2-binary`) e bibliotecas Python (`openpyxl`, `xlrd`, `pandas`) essenciais para importação de planilhas **Excel (`.xlsx` / `.xls`)**. |
| **`docker-compose.yml`** | Orquestra toda a pilha de serviços em contêineres isolados: aplicação web (`superset`), banco de metadados (`db` PostgreSQL 15), cache/fila (`redis`), trabalhadores assíncronos (`celery`) e inicializador (`superset-init`) que cria o administrador e carrega os **dashboards e datasets de exemplo** (`superset load_examples`). |
| **`superset_config.py`** | Arquivo de configuração do Superset que habilita o upload de arquivos `.xlsx`/`.csv`, ativa o cache em Redis, configura o idioma Português (Brasil) e libera filtros nativos nos painéis. |
| **`.env.example`** | Modelo de variáveis de ambiente (senhas do banco, chave secreta `SUPERSET_SECRET_KEY`, credenciais do administrador e porta HTTP). |

---

## 2. Manual de Instalação (Servidores Físicos e AWS EC2)

### 2.1. Pré-requisitos de Hardware e Rede

* **Sistema Operacional:** Ubuntu Server 22.04 LTS ou 24.04 LTS (64 bits).
* **Recursos Mínimos Recomendados:**
  * **AWS EC2:** Instância **`t3.medium`** (2 vCPUs, 4 GB RAM) ou **`t3.large`** (2 vCPUs, 8 GB RAM — recomendada para execução fluida do `load_examples`), com disco EBS **gp3 de 30 GB**.
  * **Servidores Físicos (Lab CT12):** Arquitetura Xeon definida na [Processo Lógico](../docs/projeto_logico.md) (`Servidor-SUPERSET` + `Servidor-DATABASE`).
* **Regras de Firewall / Security Group (AWS EC2):**
  * Liberar entrada TCP na porta **`22` (SSH)** para administração remota.
  * Liberar entrada TCP na porta **`8088` (HTTP)** para acesso à interface web do Superset (ou portas `80`/`443` caso utilize proxy reverso Nginx).

---

### 2.2. Passo 1: Instalação do Docker e Docker Compose (Ubuntu / AWS EC2)

Conecte-se ao servidor (via console local ou SSH na EC2: `ssh -i sua-chave.pem ubuntu@IP_PUBLICO_EC2`) e execute os comandos abaixo para instalar o **Docker Engine** e o plugin **Docker Compose**:

```bash
# 1. Atualiza os pacotes do sistema operacional
sudo apt-get update && sudo apt-get upgrade -y

# 2. Instala dependências de certificados e repositórios HTTPS
sudo apt-get install -y ca-certificates curl gnupg lsb-release git

# 3. Adiciona a chave GPG oficial do Docker
sudo install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
sudo chmod a+r /etc/apt/keyrings/docker.gpg

# 4. Adiciona o repositório oficial do Docker
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# 5. Instala o Docker Engine e o Docker Compose v2
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# 6. Permite executar comandos docker sem sudo (requer novo login após executar)
sudo usermod -aG docker $USER
newgrp docker

# 7. Valida a instalação
docker --version
docker compose version
```

---

### 2.3. Passo 2: Preparação do Ambiente e Build da Imagem Customizada (Suporte a `.xlsx`)

O `Dockerfile` incluso nesta pasta automatiza a instalação das bibliotecas **`openpyxl`**, **`xlrd`** e **`pandas`**, garantindo que professores e alunos consigam importar planilhas Excel (`.xlsx`) diretamente pela interface web sem erros de dependência.

1. Crie e acesse o diretório de implantação no servidor e garanta que os arquivos de configuração (`Dockerfile`, `docker-compose.yml`, `superset_config.py` e `.env.example`) estejam dentro dele (seja clonando o repositório do GitHub ou copiando os arquivos via `scp`):
   ```bash
   mkdir -p ~/superset && cd ~/superset

2. Crie o arquivo `.env` com as variáveis de ambiente (copiando do modelo `.env.example`, se disponível, ou criando diretamente) e gere uma chave secreta forte:
   ```bash
   # Gera uma chave aleatória (copie o resultado para usar em SUPERSET_SECRET_KEY)
   openssl rand -base64 42

   # Cria/edita o arquivo .env (se baixou o .env.example, pode usar antes: cp .env.example .env)
   nano .env

3. Construa a imagem customizada e inicie todos os serviços em segundo plano:
   ```bash
   docker compose up -d --build
   ```

4. Acompanhe o progresso do contêiner `superset_init` (ele cria o banco, registra o usuário `admin` e importa todos os **dashboards e datasets de exemplo** para os alunos):
   ```bash
   docker logs -f superset_init
   ```
   > **Nota:** O carregamento dos exemplos (`superset load_examples`) leva entre **2 e 5 minutos** dependendo da velocidade do disco e da rede. Quando o comando concluir e o contêiner `superset_init` encerrar com status `Exited (0)`, a plataforma estará pronta.

   > **Observação (Instalação Limpa / Sem Exemplos):** Por padrão, o script de inicialização executa `superset load_examples` para disponibilizar dashboards didáticos. Caso deseje subir o ambiente sem os dados de demonstração, basta remover a linha `superset load_examples &&` do serviço `superset-init` no arquivo `docker-compose.yml` antes de rodar o `docker compose up -d --build`.

---

### 2.4. Passo 3: Verificação e Teste de Funcionamento

1. Verifique se os serviços principais estão ativos (`Up` / `healthy`):
   ```bash
   docker compose ps
   ```
2. Abra o navegador e acesse:
   * **Ambiente Local / Servidor Físico:** `http://<IP_DO_SERVIDOR>:8088`
   * **Instância AWS EC2:** `http://<IP_PUBLICO_EC2>:8088`
3. Faça login com as credenciais definidas no `.env`.
4. Clique na aba **Dashboards** no menu superior e confirme que os painéis de demonstração (como *World Bank's Data*, *COVID Vaccine Dashboard*, *Birth Names*, etc.) estão carregados e interativos.

---

## 3. Manual de Uso — Superset

### 3.1. Estrutura das Seções Principais (Menu Superior)

A interface do Superset é organizada em quatro pilares principais no menu superior:

* **Dashboards (Painéis Interativos):** Telas executivas que agrupam diversos *Charts*, textos explicativos, abas e filtros dinâmicos sincronizados, permitindo que alunos e gestores explorem os dados visualmente sem precisar escrever código.
* **Charts (Gráficos):** Biblioteca de visualizações individuais (gráficos de barras, linhas, pizza, mapas, tabelas dinâmicas, big numbers, etc.). Cada *Chart* é construído a partir de um único *Dataset* e pode ser reutilizado em múltiplos painéis.
* **Datasets (Conjuntos de Dados):** Camada semântica que representa tabelas físicas de bancos de dados, views SQL ou planilhas enviadas (`.xlsx` / `.csv`). É aqui que se definem tipos de colunas (datas, métricas numéricas, dimensões categóricas) e colunas calculadas antes de construir visualizações.
* **SQL (SQL Lab):** Ambiente interativo de consultas SQL. Permite escrever queries diretamente nos bancos conectados, explorar esquemas/tabelas, visualizar resultados em tempo real e salvar consultas como novos *Datasets* para gerar gráficos.

---

### 3.2. Tipos de Usuários e Permissões (RBAC)

O Superset utiliza controle de acesso baseado em papéis (**RBAC — Role-Based Access Control**). Para gerenciar usuários, acesse **Settings (ícone de engrenagem no canto superior direito) → List Users**:

| Papel (*Role*) | Público-Alvo no Laboratório | Permissões e Limitações |
| :--- | :--- | :--- |
| **`Admin`** | Professor Titular / Administrador de TI | Controle total: gerencia usuários, papéis, conexões de banco de dados, configurações do sistema, além de criar/editar/excluir qualquer dataset, gráfico ou dashboard. |
| **`Alpha`** | Professores Auxiliares / Monitores | Acesso a todas as fontes de dados (datasets) cadastradas; pode criar e modificar seus próprios gráficos e dashboards, mas **não** gerencia usuários nem permissões globais do sistema. |
| **`Gamma`** | Alunos (perfil base restrito) | Acesso mínimo por padrão: visualiza apenas dashboards e gráficos explicitamente compartilhados com ele ou vinculados às fontes de dados autorizadas ao seu grupo. |
| **`sql_lab`** | Complemento para Alunos / Analistas | Papel adicional atribuído em conjunto com `Gamma` ou `Alpha` para liberar o acesso ao menu **SQL Lab**, permitindo que o aluno execute consultas SQL e faça upload de arquivos. |

#### Como Criar um Novo Usuário (Passo a Passo)
1. No menu superior direito, clique em **Settings (⚙️) → List Users**.
2. Clique no botão **`+` (Add a new record)** no canto superior direito da tabela.
3. Preencha os campos obrigatórios:
   * **First Name** e **Last Name** (Nome e Sobrenome do aluno ou professor);
   * **User Name** (login de acesso);
   * **Email** (e-mail institucional);
   * **Is Active?** (marque a caixa para ativar a conta);
   * **Role:** Selecione o nível de permissão (ex: **`Alpha`** ou combine **`Gamma` + `sql_lab`**);
   * **Password** e **Confirm Password** (defina a senha inicial).
4. Clique em **Save**.

---

### 3.3. Como Importar um Arquivo Excel (`.xlsx`) / Criar um Dataset e Gerar um Gráfico

#### Etapa A — Habilitar Upload no Banco de Metadados (Apenas na primeira vez)
1. Acesse **Settings (⚙️) → Database Connections**.
2. Localize o banco **`examples`** (criado automaticamente na instalação), clique no ícone de **Editar (lápis)**.
3. Vá até a aba **Advanced → Security** e marque a opção **`Allow file uploads to database`**.
4. Clique em **Finish** para salvar.

#### Etapa B — Fazer Upload da Planilha `.csv` (Criando o Dataset)
1. No menu superior, clique no botão **`+` (Create)** → **Data** → **Upload CSV to database** (ou *Upload file to database*).
2. Configure os campos principais:
  - **Database:** Selecione `examples`.
  - **Schema:** Selecione **`main`** *(obrigatório no banco padrão SQLite para evitar erro de identificação da tabela)*.
  - **Table Name:** Digite um nome em letras minúsculas, sem espaços ou acentos, para a tabela (ex: `pesquisa_reator_quimico`).
  - **CSV File:** Clique em *Choose File* e selecione seu arquivo **`.csv`**.
  - **Delimiter:** Mantenha `,` (vírgula) ou `;` (ponto e vírgula), conforme a formatação do seu arquivo.
  - **Table Exists:** Escolha *Fail* (falhar se já existir), *Replace* (substituir) ou *Append* (acrescentar linhas).
  - **Parse Dates *(Opcional)*:** Informe o nome da coluna de data (ex: `data_ensaio`) para que o Superset a reconheça automaticamente para gráficos temporais.
3. Clique em **Save**. O Superset converterá o arquivo CSV em uma tabela relacional e a registrará automaticamente na aba **Datasets**.

#### Etapa C — Criar um Gráfico (*Chart*) e Adicionar a um *Dashboard*
1. Vá até a aba **Datasets** no menu superior e clique sobre o nome do dataset recém-criado (`pesquisa_reator_quimico`). Isso abrirá a tela **Explore** (construtor visual de gráficos).
2. Na coluna central (**Chart Type**), clique em *View all charts* e escolha o tipo de visualização (ex: **Bar Chart**, **Line Chart** ou **Pie Chart**).
3. Arraste ou selecione os campos na aba **Data**:
   * **X-Axis / Dimensions:** Escolha a coluna categórica ou temporal (ex: `Regiao` ou `Data`).
   * **Metrics:** Escolha a coluna numérica e a função de agregação (ex: `SUM(Valor)` ou `COUNT(*)`).
4. Clique no botão **Create Chart / Update Chart** para renderizar a visualização na área principal.
5. Para salvar, clique em **Save** no canto superior direito:
   * Dê um título claro ao gráfico (ex: *Faturamento por Região*);
   * Em **Add to dashboard**, selecione um painel existente ou digite o nome de um novo dashboard (ex: *Painel Prática Lab*);
   * Clique em **Save & Go to Dashboard** para visualizar seu gráfico publicado no painel interativo.
