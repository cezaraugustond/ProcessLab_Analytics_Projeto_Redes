# Infraestrutura de Rede e Computação — Laboratório CT12 (UFES)

Este repositório reúne a documentação técnica executiva elaborada para a implantação da infraestrutura de rede, servidores locais e estações de trabalho do **Laboratório de Informática CT12** (vinculado ao *Grupo de Pesquisa em Controle Avançado de Processos — Engenharia Química*).

---

## Estrutura da Documentação

### 1. Projeto Lógico (`etapa1_projeto_logico.md`)
Apresenta a arquitetura lógica da rede estruturada no modelo hierárquico de três camadas, detalhando a topologia de interconexão, o plano de endereçamento IPv4, a segmentação por **VLANs** (Usuários, Servidores, Firewall/DMZ, Wi-Fi e Gerência), as políticas de segurança e controle de acesso (**ACLs** com Firewall dedicado `ASA 5506-X`), além da pilha de **Software Livre (Open Source)** baseada em Linux e **Apache Superset**.

### 2. Projeto Físico (`etapa2_projeto_fisico.md`)
Mapeia a implementação física e o cabeamento estruturado da sala (`72,49 m²`), contemplando a planta baixa de infraestrutura e lançamento de cabos (simulada no *Omada Design Hub*), o diagrama de ocupação vertical do **Rack Fechado de Parede de 24U**, o memorial de cálculo da metragem de cabos **Cat6 U/UTP** (`750 m` / 3 caixas) e o plano de identificação e certificação em campo conforme as normas **ANSI/TIA-568** e **ANSI/TIA-606**.

### 3. BOM — Bill of Materials e Orçamento Estimado (`etapa3_bom_orcamento.md`)
Consolida o levantamento quantitativo e financeiro de todos os ativos de rede, servidores rackmount compatíveis com Linux, estações de trabalho completas (48 conjuntos), recurso audiovisual (projetor multimídia) e materiais de cabeamento estruturado. Todos os valores estão referenciados em **Atas de Registro de Preços (ARP)** vigentes no **Portal Nacional de Contratações Públicas (`pncp.gov.br`)**, totalizando um investimento estimado de **R\$ 419.998,88** com custo zero de licenciamento de software.