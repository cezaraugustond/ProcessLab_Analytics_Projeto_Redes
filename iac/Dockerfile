# Imagem oficial do Apache Superset
FROM apache/superset:latest

# Alterna para root para instalar dependências do sistema e bibliotecas Python
USER root

# Instala dependências de sistema necessárias para drivers de banco e manipulação de planilhas
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    default-libmysqlclient-dev \
    pkg-config \
    && rm -rf /var/lib/apt/lists/*

# Instala drivers e bibliotecas para upload de Excel (.xlsx, .xls) e conexão com PostgreSQL/MySQL
RUN pip install --no-cache-dir \
    psycopg2-binary \
    openpyxl \
    xlrd \
    pandas \
    pillow

# Volta para o usuário padrão do Superset por segurança
USER superset
