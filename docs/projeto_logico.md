# Projeto Lógico (Logical Design Document)

Este documento apresenta o projeto lógico da infraestrutura de rede, traduzindo os requisitos de conectividade, isolamento e disponibilidade do ecossistema em uma arquitetura escalável e segura. A seguir, são detalhados o **Diagrama de Arquitetura de Rede em Três Camadas** (simulada no *Cisco Packet Tracer*), o **Plano de Endereçamento IP e Alocação de VLANs** (incluindo políticas de DHCP) e a **Matriz de Fluxo de Tráfego e Regras de Firewall (ACLs)**.

## 1. Diagrama de Arquitetura de Rede em Três Camadas

A topologia lógica a seguir ilustra o fluxo completo de dados desde a entrada da conectividade externa (**Internet / WAN** ), passando pelo núcleo (core) e pela distribuição do prédio, até a camada de acesso no rack do laboratório e suas respectivas **VLANs** de segmentação.

 ![Topologia Lógica](imagens/projeto_logico.png)

A arquitetura organiza-se nas seguintes camadas hierárquicas:

* **Camada de Borda / Core:** Representa o núcleo de roteamento do campus universitário e a fronteira com a rede externa (**Internet / WAN**). Composta pelo **Roteador de Borda/Core** operando na sub-rede de trânsito `10.0.0.0/30`, esta camada é responsável pelo transporte de pacotes, tradução de endereços (NAT) para saída externa.

* **Camada de Distribuição:** Atua como o ponto de agregação central do edifício onde o laboratório está situado, operando por meio de um **Switch de Distribuição (Switch Layer 3)** na sub-rede `172.16.20.0/24`. Suas funções incluem o roteamento entre VLANs (*Inter-VLAN Routing*), a delimitação de domínios de *broadcast* e a entrega do link até o rack da sala.

* **Camada de Acesso:** Corresponde à infraestrutura instalada diretamente no **Rack Fechado de Parede 19" (24Us)** do laboratório. Conta com **dois Switches gerenciáveis de 48 portas Gigabit PoE** interligados em *Trunk* para atender com folga aos 48 pontos RJ-45 das bancadas, ao Access Point Wi-Fi, à estação de gerência e ao **Firewall dedicado**, que protege a zona desmilitarizada (**DMZ**) onde residem os servidores locais de aplicação **Superset** e de **Banco de Dados**.

## 2. Plano de Endereçamento IP e Alocação de VLANs

O endereçamento IPv4 foi projetado com segmentação lógica por meio de **VLANs (IEEE 802.1Q)**, isolando o ambiente crítico dos servidores e dos ativos de rede das estações utilizadas pelos pesquisadores e alunos.

### 2.1. Matriz de Sub-redes e VLANs

| VLAN ID | Nome da VLAN | Sub-rede (CIDR) | Máscara de Rede | Gateway Padrão | Faixa de IPs Utilizáveis | Destinação e Equipamentos | 
| ----- | ----- | ----- | ----- | ----- | ----- | ----- | 
| **—** |  | `10.0.0.0/30` | `255.255.255.252` | `10.0.0.1` | `10.0.0.1` – `10.0.0.2` | Enlace ponto-a-ponto entre Roteador Core e Switch Distribuição (Switch Layer 3). | 
| **VLAN 10** | `USUARIOS` | `172.16.10.0/24` | `255.255.255.0` | `172.16.10.1` | `172.16.10.10` – `172.16.10.254` | 48 pontos RJ-45 das bancadas de trabalho. | 
| **VLAN 20** | `DISTRIBUICAO` | `172.16.20.0/24` | `255.255.255.0` | `172.16.20.1` | `172.16.20.1` – `172.16.20.254` | Rede interna de agregação e roteamento na Camada de Distribuição. | 
| **VLAN 30** | `FIREWALL` | `172.16.30.0/29` | `255.255.255.248` | `172.16.30.1` | `172.16.30.1` – `172.16.30.6` | Enlace de trânsito entre os Switches de Acesso e a interface externa do Firewall (`172.16.30.2`). | 
| **DMZ** | `SERVIDORES` | `172.16.31.0/28` | `255.255.255.240` | `172.16.31.1` *(ASA)* | `172.16.31.2` – `172.16.31.14` | Ambiente isolado de servidores locais: **Superset** (`172.16.31.10`) e **Banco de Dados** (`172.16.31.11`). | 
| **VLAN 40** | `WIFI` | `172.16.40.0/24` | `255.255.255.0` | `172.16.40.1` | `172.16.40.10` – `172.16.40.254` | Rede sem fio dedicada aos notebooks e dispositivos móveis dos pesquisadores (Access Point). | 
| **VLAN 99** | `GERENCIA` | `172.16.99.0/28` | `255.255.255.240` | `172.16.99.1` | `172.16.99.2` – `172.16.99.14` | Exclusiva para administração dos ativos (`SW-01`: `.2`, `SW-02`: `.3`, `AP-01`: `.4`) e Estação Admin (`.10`). | 

### 2.2. Detalhamento do Isolamento Lógico e Uso de DHCP

* **VLAN de Gerência (`VLAN 99`):** Possui endereçamento **estático** e acesso restrito exclusivamente à estação administrativa (`PC-Admin`). Nenhum equipamento das bancadas ou da rede sem fio possui rota direta para gerenciar os switches, o firewall ou o Access Point.

* **VLAN de Servidores (`DMZ - 172.16.31.0/28`):** Utiliza endereçamento **estático** protegido pelo `Firewall` . A separação entre o servidor de aplicação (`Servidor-Superset`) e o servidor de dados (`Servidor - Database(PostgreSQL)`) impede que consultas externas atinjam diretamente o repositório de dados experimentais e séries temporais de processos químicos.

* **VLAN de Usuários (`VLAN 10`) e Wi-Fi (`VLAN 40`) — Uso de DHCP:** Para simplificar a conectividade das 48 estações das bancadas e dos dispositivos móveis dos pesquisadores, o serviço de **DHCP** é habilitado nos dois Switch do Laboratório  com *pools* dinâmicos a partir do final `.10` até `.254` (reservando os primeiros 9 endereços de cada sub-rede para gateways e equipamentos especiais), entregando automaticamente IP, máscara, gateway padrão e servidores DNS.

## 3. Matriz de Fluxo de Tráfego e Regras de Firewall (ACLs)

A política de segurança adota o princípio do **menor privilégio** (*Default Deny* — todo tráfego não explicitamente autorizado é bloqueado). As regras abaixo são aplicadas no **Firewall** (protegendo a DMZ dos servidores) e nas **ACLs dos Switch do Laboratório** (controlando o tráfego interno entre VLANs).

| Regra | Origem (Source) | Destino (Destination) | Protocolo / Porta | Serviço / Aplicação | Ação | Finalidade Técnica | 
| ----- | ----- | ----- | ----- | ----- | ----- | ----- | 
| **01** | `VLAN 10` (Usuários) e `VLAN 40` (Wi-Fi) | `DMZ` (`172.16.31.10` - Superset) | `TCP 80 / 443` | HTTP / HTTPS | **PERMITIR** | Acesso dos pesquisadores à interface web e dashboards do Superset. | 
| **02** | `Internet / WAN` (Clientes Externos) | `DMZ` (`172.16.31.10` - Superset) | `TCP 443` | HTTPS (TLS) | **PERMITIR** | Visualização segura de painéis analíticos publicados (Embedded Analytics) para clientes externos via NAT/Proxy Reverso. | 
| **03** | `DMZ` (`172.16.31.10` - Superset) | `DMZ` (`172.16.31.11` - Database) | `TCP 5432` | PostgreSQL | **PERMITIR** | Consultas SQL e leitura de séries temporais feitas exclusivamente pela aplicação Superset ao banco de dados. | 
| **04** | `VLAN 10` (Bancadas Simulação) | `DMZ` (`172.16.31.11` - Database) | `TCP 5432` | PostgreSQL (Ingestão) | **PERMITIR** | Envio restrito de dados de simulação/telemetria química das bancadas autorizadas para o banco (com bloqueio para `VLAN 40` e `WAN`). | 
| **05** | `VLAN 99` (Estação Admin - `.10`) | `VLAN 99` (Ativos) e `DMZ` (Servidores) | `TCP 22` | SSH | **PERMITIR** | Administração remota criptografada dos switches, roteadores, firewall e servidores Linux (Ubuntu/Debian). | 
| **06** | `VLAN 10` (Usuários) e `VLAN 40` (Wi-Fi) | `Internet / WAN` | `UDP/TCP 53` | DNS | **PERMITIR** | Resolução de nomes de domínio para pesquisas acadêmicas e navegação web. | 
| **07** | `VLAN 10` (Usuários) e `VLAN 40` (Wi-Fi) | `Internet / WAN` | `TCP 80 / 443` | HTTP / HTTPS | **PERMITIR** | Acesso à Internet para downloads de bibliotecas (Python/simuladores) e artigos científicos. | 
| **08** | `VLAN 10` (Usuários) e `VLAN 40` (Wi-Fi) | `VLAN 99` (Gerência) | `Qualquer (Any)` | Todos | **BLOQUEAR** | Impede tentativas de acesso administrativo ou varredura de portas contra os ativos de rede do laboratório. | 
| **09** | `Internet / WAN` | `DMZ` (`172.16.31.11` - Database) | `Qualquer (Any)` | Todos | **BLOQUEAR** | Bloqueia qualquer exposição direta do banco de dados à rede externa. | 
| **10** | `Qualquer (Any)` | `Qualquer (Any)` | `Qualquer (Any)` | Regra Implícita | **BLOQUEAR** | Descarta qualquer tráfego não previsto nas regras anteriores (*Implicit Deny All*). | 

## 4. Arquitetura do Serviço de Software Livre (Ecossistema Open Source)

Em conformidade com a segmentação definida no Projeto Lógico (`DMZ - 172.16.31.0/28`), a pilha tecnológica foi distribuída em **dois servidores dedicados** para evitar contenção de recursos computacionais (CPU/RAM) entre o processamento analítico e o armazenamento de séries temporais.

### 4.1 Visão Geral dos Servidores e Pilha Tecnológica

```
[ Clientes / Pesquisadores ] 
             │  HTTPS (Porta 443)
             ▼
┌───────────────────────────────────────────────────────────────┐
│  Servidor-SUPERSET (172.16.31.10) - Ubuntu Server 24.04 LTS   │
│  ┌───────────────────────────────────────────────────┐        │
│  │ Nginx (Proxy Reverso + Terminação SSL/TLS)        │        │
│  └─────────────────────────┬─────────────────────────┘        │
│                            ▼                                  │
│  ┌───────────────────────────────────────────────────┐        │
│  │ Docker Engine / Docker Compose                    │        │
│  │  • Apache Superset (Flask + React)                │        │
│  │  • Redis (Cache de Consultas e Broker)            │        │
│  │  • Celery Workers (Execução Assíncrona)           │        │
│  └─────────────────────────┬─────────────────────────┘        │
└────────────────────────────┼──────────────────────────────────┘      
                             │  TCP 5432 (SQLAlchemy)
                             ▼
┌───────────────────────────────────────────────────────────────┐
│  Servidor-Database (172.16.31.11) - Ubuntu Server 24.04 LTS   │
│  ┌───────────────────────────────────────────────────┐        │
│  │ PostgreSQL 16 + Extensão TimescaleDB              │        │
│  │  • Metadados do Superset                          │        │
│  │  • Séries Temporais de Processos Químicos         │        │
│  └───────────────────────────────────────────────────┘        │
└───────────────────────────────────────────────────────────────┘

```

### 4.2 Detalhamento dos Componentes do Ecossistema

#### Sistema Operacional Base

* **Software:** **Ubuntu Server 24.04 LTS** (Licença GPL/Open Source).

* **Papel na Arquitetura:** Fornece a base estável, segura e de longo suporte (5 anos) para ambos os servidores. Inclui firewall local (`UFW`) como camada adicional de defesa e gerenciamento via `OpenSSH`.

#### Camada de Borda Web e Proxy Reverso

* **Software:** **Nginx** (Licença BSD 2-Clause).

* **Papel na Arquitetura:** Atua na linha de frente do `Servidor-SUPERSET` (`172.16.31.10`), recebendo requisições externas na porta **443 (HTTPS)** e redirecionando-as internamente para o container do Superset (porta `8088`).

* **Benefícios Técnicos:** Realiza a terminação criptográfica **TLS/SSL**, compressão Gzip de ativos estáticos (React) e controle de taxa de requisições (*Rate Limiting*), protegendo a aplicação contra sobrecarga.

#### Virtualização em Contêineres

* **Software:** **Docker Engine** e **Docker Compose** (Licença Apache 2.0).

* **Papel na Arquitetura:** Isola os microsserviços da aplicação web em contêineres leves e reproduzíveis, garantindo que atualizações de bibliotecas Python do Superset não afetem o sistema operacional hospedeiro.

#### Plataforma de BI e Visualização de Dados (Aplicação Principal)

* **Software:** **Superset** (Licença Apache 2.0).

* **Arquitetura Interna (Multicamadas):**

  * **Frontend (React) e Backend (Python/Flask):** Interface web moderna para construção de gráficos sem código e ambiente **SQL Lab** para consultas avançadas.

  * **Cache e Fila de Mensagens (Redis):** Armazena em memória o resultado de consultas frequentes (evitando reprocessamento no banco) e gerencia a fila de tarefas.

  * **Processamento Assíncrono (Celery Workers):** Executa consultas analíticas pesadas em segundo plano — essencial quando pesquisadores cruzam milhões de registros de simulações dinâmicas de reatores químicos.

#### Sistema Gerenciador de Banco de Dados (SGBD)

* **Software:** **PostgreSQL 16** com suporte à extensão **TimescaleDB** (Licença PostgreSQL / Apache 2.0).

* **Papel na Arquitetura:** Hospedado exclusivamente no `Servidor - Database(PostgreSQL)` (`172.16.31.11`), desempenha duas funções críticas:

  1. Armazenar os metadados internos do Superset (usuários, permissões, definições de gráficos e dashboards).

  2. Armazenar os dados experimentais e simulados do laboratório (variáveis de processo como temperatura, pressão, vazão, pH e composição química indexadas por tempo).

#### Monitoramento e Observabilidade da Infraestrutura

* **Softwares:** **Prometheus** + **Node Exporter** + **Grafana** (ou **Zabbix Agent**).

* **Papel na Arquitetura:** Coleta métricas em tempo real de uso de CPU, memória RAM, I/O de disco e latência de rede dos servidores `Servidor - Superset` e `Servidor - Database(PostgreSQL)`, além de monitorar a disponibilidade dos serviços HTTP/HTTPS e do banco PostgreSQL, emitindo alertas preventivos para a `VLAN 99 (Gerência)`.

#### Abordagem para o Grupo de Pesquisa

1. **Ingestão de Dados:** Os pesquisadores executam simulações de malhas de controle e processos químicos nas bancadas (`VLAN 10`) e enviam os resultados via scripts Python/SQL diretamente para o **PostgreSQL** (`172.16.31.11:5432`).

2. **Exploração Científica:** Acessam o Apache Superset via navegador (`VLAN 10` ou `VLAN 40`), utilizam o **SQL Lab** para filtrar regimes transientes e estacionários e geram gráficos de tendência para validar algoritmos de controle avançado.
