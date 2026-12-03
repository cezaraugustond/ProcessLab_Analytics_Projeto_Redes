# Projeto de Laboratório de Redes de Computadores: ProcessLab Analytics

> **Universidade Federal de Sergipe (UFS)**  
> **Departamento:** Departamento de Computação  
> **Disciplina:** Laboratório de Redes de Computadores (Turma 2026.2)  
> **Responsável técnico:** Cézar Augusto Nascimento Dias  
> **Categoria do Serviço:** Análise de Dados  
---

Este repositório reúne a documentação completa de engenharia e implantação de infraestrutura de TI e redes corporativas/acadêmicas, desenvolvida a partir da interpretação técnica de um Termo de Referência (TR) até a entrega de uma plataforma funcional de visualização de dados em Software Livre (**Superset**).

---

## 1. Contexto e Problema de Negócio

### Cenário e Contexto Atual
Vivemos em uma era marcada pela geração contínua e massiva de informações provenientes de sensores, sistemas corporativos, pesquisas científicas e operações digitais. Hoje, organizações e instituições dispõem de um ecossistema robusto de tecnologias e ferramentas computacionais capazes de capturar, armazenar e processar grandes volumes de registros em tempo real, transformando a capacidade de processamento bruto em um recurso amplamente acessível.

### Problema de Negócio
No entanto, o simples acúmulo de registros não gera valor estratégico por si só. O verdadeiro desafio atual reside na capacidade de **interpretar esses dados de maneira clara, ágil e confiável** para embasar tomadas de decisão assertivas. Sem uma plataforma centralizada de análise visual e sem uma infraestrutura de rede estável que sustente o tráfego intenso dessas informações, os dados permanecem fragmentados e subutilizados, tornando indispensável a implantação de um ambiente integrado de análise de dados respaldado por uma rede de alto desempenho.

---

## 2. Objetivo do Projeto

O objetivo deste projeto é transformar as exigências administrativas e as metas gerais estabelecidas em um **Termo de Referência (TR)** em um **Projeto Executivo de Rede** completo, auditável e pronto para implantação. Enquanto o TR define *o que* a instituição precisa, este trabalho especifica *como* a solução será construída, dimensionada e validada na prática — abrangendo desde a arquitetura lógica da rede, a implementação física e o cabeamento estruturado do ambiente, o diagrama de ocupação vertical do rack e o cálculo preciso de metragem de cabos Cat6, até o levantamento quantitativo e financeiro (BOM) de ativos de rede, servidores *rackmount*, estações de trabalho completas, recursos audiovisuais e a implantação de software *open source* de análise de dados nos servidores locais.

### 2.1. Escopo Resumido

**O que está incluso no projeto:**
* [Projeto Lógico:](./docs/projeto_logico.md) Topologia da rede, plano de endereçamento IP, segmentação por VLANs, políticas de segurança e controle de acesso (Firewall/ACLs).
* [Projeto Físico:](./docs/projeto_fisico.md) Planta baixa de infraestrutura e lançamento de cabos, layout de ocupação vertical do rack, dimensionamento de cabeamento Cat6 e plano de identificação/certificação.
* [Lista Técnica de Materiais (BOM):](./docs/bom.md) Especificação técnica, quantitativo exato e orçamento estimado balizado por Atas de Registro de Preços (ARP) públicas.
* [Manual de Instalação do Software Open Source:](./iac/README.md) Guia técnico de implantação e configuração do ambiente servidor para o **Superset**.
* [Manual Inicial de Uso do Software:](./iac/README.md) Roteiro prático para conexão de fontes de dados, criação de gráficos e publicação de *dashboards* no **Superset**.

**O que NÃO está incluso no projeto (Fora de Escopo):**
* Obras de alvenaria pesada ou reformas civis estruturais nos prédios (contemplando apenas adequação de eletrocalhas, eletrodutos e integração ao mobiliário);
* Aquisição de enlaces WAN externos dedicados ou links de internet de operadoras (a solução utiliza o *backbone* e o link institucional já providos pelo prédio/campus);
* Contratação de serviços terceirizados contínuos de operação assistida (NOC/SOC) pós-implantação;
* Aquisição de licenças de software proprietário (toda a pilha operacional e analítica baseia-se em soluções gratuitas e de código aberto).

### 2.2. Solução Proposta (Visão Geral)

Para atender aos requisitos levantados, propõe-se uma infraestrutura integrada de computação e conectividade local. Na prática, o ambiente combina uma rede cabeada e sem fio de alta velocidade com servidores locais dedicados exclusivamente à hospedagem do banco de dados e da plataforma **Superset**, garantindo que os usuários das estações de trabalho acessem, processem e visualizem conjuntos de dados complexos localmente sem depender de tráfego externo ou serviços em nuvem pagos.

---

## 3. Arquitetura Escolhida e Benefícios

### Resumo da Arquitetura
A rede foi estruturada de forma organizada e modular, separando os fluxos de comunicação por função. Na prática, as estações de trabalho dos usuários conectam-se via cabeamento de alta velocidade (e rede Wi-Fi dedicada) a switches centrais que distribuem o tráfego com inteligência. Os servidores que hospedam a plataforma de análise de dados ficam protegidos em um segmento isolado atrás de um firewall dedicado, funcionando como um "cofre digital" que controla rigorosamente quem pode acessar ou consultar as informações, enquanto um sistema de energia ininterrupta (No-Break) mantém toda a operação ativa mesmo diante de oscilações elétricas.

### Benefícios Diretos
* **Segurança:** O isolamento entre a rede dos usuários, a rede sem fio e os servidores — aliado ao controle de tráfego por firewall dedicado — protege os bancos de dados contra acessos não autorizados e falhas acidentais nas estações.
* **Velocidade e Desempenho:** A infraestrututura totalmente Gigabit e o processamento local dos servidores eliminam gargalos de rede, garantindo carregamento rápido de painéis analíticos e transferência fluida de grandes volumes de dados.
* **Escalabilidade:** A arquitetura modular com reserva de portas nos switches e espaço planejado no rack permite adicionar novos equipamentos, sensores ou servidores no futuro sem precisar refazer o projeto existente.
* **Facilidade de Gerenciamento e Manutenção:** A padronização física (identificação ponta a ponta dos cabos e organização vertical no rack) somada à segmentação lógica simplifica o diagnóstico de falhas, reduz o tempo de manutenção e elimina custos recorrentes com licenciamento de software.