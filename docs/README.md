# Infraestrutura de Rede e Computação 

Este repositório reúne a documentação técnica executiva elaborada para a implantação da infraestrutura de rede, servidores locais e estações de trabalho do **Laboratório de Informática**.

## Estrutura da Documentação

### [1. Projeto Lógico](./projeto_logico.md)
Apresenta a arquitetura lógica da rede estruturada no modelo hierárquico de três camadas (simulada no *Cisco Packet Tracer*), detalhando a topologia de interconexão, o plano de endereçamento IPv4, a segmentação por **VLANs** (Usuários, Servidores, Firewall/DMZ, Wi-Fi e Gerência), as políticas de segurança e controle de acesso (**ACLs** com Firewall dedicado), além da pilha de **Software Livre (Open Source)** baseada em Linux, PostgreSQL e **Superset**.

### [2. Projeto Físico](./projeto_fisico.md)
Mapeia a implementação física e o cabeamento estruturado da sala (`72,49 m²`), contemplando a planta baixa de infraestrutura e lançamento de cabos (simulada no *Omada Design Hub*), o diagrama de ocupação vertical do **Rack Fechado de Parede de 24U**, o memorial de cálculo da metragem de cabos **Cat6 U/UTP** (`750 m` / 3 caixas) e o plano de identificação e certificação em campo conforme as normas **ANSI/TIA-568** e **ANSI/TIA-606**.

### [3. BOM — Bill of Materials e Orçamento Estimado](./bom.md)
Consolida o levantamento quantitativo e financeiro de todos os ativos de rede, servidores rackmount compatíveis com Linux, estações de trabalho completas (48 conjuntos), recurso audiovisual (projetor multimídia) e materiais de cabeamento estruturado. Todos os valores estão referenciados em **Atas de Registro de Preços (ARP)** vigentes no **Portal Nacional de Contratações Públicas (`pncp.gov.br`)**, totalizando um investimento estimado de **R\$ 466.273,00** com custo zero de licenciamento de software.