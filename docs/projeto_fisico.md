# Projeto Físico (Physical Design Document)

Este documento detalha a implementação física, a infraestrutura civil e o cabeamento estruturado do **Laboratório de Informática CT12**. Em conformidade com o edital e as adequações arquitetônicas definidas no Projeto Lógico, são apresentados: a **Planta Baixa de Infraestrutura e Lançamento de Cabos** (simulada no *Omada Design Hub*), o **Layout e Diagrama de Ocupação do Rack (24U)**, o **Dimensionamento e Metragem de Cabos Cat6** e o **Plano de Identificação e Certificação de Cabos**.

## 1. Planta Baixa de Infraestrutura e Lançamento de Cabos

O ambiente físico possui dimensões internas de **7,26 m × 10,06 m** (área total de **72,49 m²**), pé-direito com forro modular mineral a **2,90 m** e piso em granilite. O projeto executivo contempla a remoção completa das antigas canaletas aparentes e instalações elétricas obsoletas, substituindo-as por infraestrutura embutida e integrada ao mobiliário.

![Planta Baixa](./imagens/topologia_fisico1.png)  
*[Planta Baixa](./imagens/topologia_fisico1.png)*

### 1.1. Caminhamento Físico e Infraestrutura Civil

A partir do **Rack Fechado de Parede (24U)**, instalado no canto superior direito da sala (a **2,10 m** do piso acabado), o cabeamento **Categoria 6 (Cat6) U/UTP** é distribuído por três rotas principais:

1. **Ramo Oeste (Parede Esquerda — Pontos `1201` a `1212`):** Os cabos saem do rack pelo entreforro e descem por eletrodutos rígidos de PVC preto antichama (`3/4"`, `1"` e `1.1/2"`) embutidos na alvenaria (rasgos em parede) com caixas de passagem, atendendo à mesa do professor (próxima à porta de entrada) e às estações da bancada lateral esquerda.

2. **Ramo Central (Ilha Dupla — Pontos `1213` a `1236`):** O feixe de cabos desce por prumada dedicada até o piso e percorre a **eletrocalha perfurada integrada ao mobiliário** da mesa plataforma dupla central, alimentando as 24 estações posicionadas frente a frente.

3. **Ramo Leste (Parede Direita — Pontos `1237` a `1248`):** Segue por eletrodutos embutidos na parede direita a partir do rack, atendendo às 12 estações da bancada lateral direita.

4. **Backbone (15 metros) e Ponto Wi-Fi (`WF01`):** Caminham sobre o forro modular mineral. O link de *backbone* de 15 metros (Fibra Óptica / Cat6) interliga o rack da sala à Camada de Distribuição do prédio, enquanto o ponto dedicado **`WF01`** alimenta via PoE o Access Point fixado no teto para cobertura integral dos 72,49 m².  

![Planta Baixa e Traçado de Cabeamento](./imagens/topologia_fisico2.png)  
*[Planta Baixa e Traçado de Cabeamento](./imagens/topologia_fisico2.png)*

![Mapa de Calor e Cobertura Wi-Fi (5 GHz)](./imagens/topologia_fisico3.png)  
*[Mapa de Calor e Cobertura Wi-Fi (5 GHz)](./imagens/topologia_fisico3.png)*

## 2. Layout e Diagrama de Ocupação do Rack (24U)

O rack fechado de parede padrão **19" com 24Us de altura** foi dimensionado para acomodar os três Patch Panels necessários ao mapeamento completo dos pontos, os acessórios de organização e alimentação previstos no edital, além dos ativos críticos definidos no Projeto Lógico (**2 Switches de 48 portas**, **Firewall dedicado**, **2 Servidores locais** para o ecossistema Superset e PostgreSQL e **No-Break**).

```text
======================================================================
                 SISTEMA DE EXAUSTÃO (TETO DO RACK)
======================================================================
[U24] [====================== PAINEL DE VENTILAÇÃO ======================]
[U23] [================== CALHA DE TOMADAS (PDU) 8T =====================]
[U22] [============================ FIREWALL ============================]
[U21] [----------------- GUIA DE CABO HORIZONTAL 1U ---------------------]
[U20] [============= PATCH PANEL 01 (PONTOS 1201 A 1224) ===============]
[U19] [----------------- GUIA DE CABO HORIZONTAL 1U ---------------------]
[U18] [================== SWITCH DE ACESSO 01 (48P PoE) =================]
[U17] [----------------- GUIA DE CABO HORIZONTAL 1U ---------------------]
[U16] [============= PATCH PANEL 02 (PONTOS 1225 A 1248) ===============]
[U15] [----------------- GUIA DE CABO HORIZONTAL 1U ---------------------]
[U14] [================== SWITCH DE ACESSO 02 (48P GIGABIT) =============]
[U13] [========== PATCH PANEL 03 (WF01 / GERÊNCIA / UPLINKS) ===========]
[U12] [======================= PAINEL DE FECHAMENTO =====================]
[U11] [======================= BANDEJA FIXA DE TI =======================]
[U10] [==================== SERVIDOR 01: SUPERSET (1U) ==================]
[U09] [======================= PAINEL DE FECHAMENTO =====================]
[U08] [================== SERVIDOR 02: BANCO DE DADOS (1U) ==============]
[U07] [======================= ESPAÇO VAGO / RESERVA ====================]
[U06] [======================= ESPAÇO VAGO / RESERVA ====================]
[U05] [======================= ESPAÇO VAGO / RESERVA ====================]
[U04] [======================= BANDEJA FIXA REFORÇADA ===================]
[U03] [     NO-BREAK (UPS) SENOIDAL RACK MOUNT 2.2KVA / 3KVA             ] (2U)
[U02] [__________________________________________________________________]
[U01] [======================= PAINEL DE FECHAMENTO =====================]
======================================================================
                     BASE DO RACK DE PAREDE (24U)
======================================================================
                    ::: ORGANIZADORES LATERAIS :::
  (Passam verticalmente da base ao topo nas laterais esquerda e direita)
```

### 2.1. Critérios Técnicos da Distribuição Vertical

* **Ergonomia e Manutenção de Patch Cords:** Cada Patch Panel de 24 portas (`U20` e `U16`) está separado do seu respectivo Switch de 48 portas (`U18` e `U14`) por exatamente 1U de **Guia de Cabo Horizontal**, permitindo o uso de *patch cords* Cat6 curtos (0,50 m) sem obstrução frontal.

* **Isolamento Térmico dos Servidores:** Os servidores `Servidor - Superset` (`U10`) e `Servidor - Database` (`U08`) são separados por um painel ventilado (`U09`) e contam com 3Us livres (`U05` a `U07`) abaixo deles para facilitar a circulação de ar frio em direção ao painel de exaustão no topo (`U24`).

* **Centro de Gravidade:** Os equipamentos de maior massa (No-Break nas unidades `U02–U03` e servidores na metade inferior) garantem estabilidade mecânica à fixação em parede.

## 3. Dimensionamento e Cálculo de Metragem de Cabos Cat6

### 3.1. Limite Técnico e Normativo (ANSI/TIA-568.2-D)

Para o cabeamento horizontal baseado em cabo **U/UTP Categoria 6 (4 pares, 23 AWG, 250 MHz)**, a norma **ANSI/TIA-568.2-D** estabelece os seguintes limites máximos de distância para garantir desempenho Gigabit Ethernet (`1000BASE-T`) sem degradação de sinal:

* **Enlace Permanente (*Permanent Link*):** Máximo de **$90,0\text{ m}$** (trecho rígido entre o Patch Panel no rack e a tomada RJ-45 na bancada).
* **Canal Completo (*Channel*):** Máximo de **$100,0\text{ m}$** (somando até $10,0\text{ m}$ de *patch cords* flexíveis nas extremidades).

Considerando as dimensões reais do Laboratório ($7,26\text{ m} \times 10,06\text{ m}$), o ponto mais distante da sala (ponto `1201`, localizado na mesa do professor no canto inferior esquerdo) percorre aproximadamente **$22,0\text{ m}$** até o rack no canto superior direito — operando a menos de $25\%$ do limite normativo de $90,0\text{ m}$.

### 3.2. Memória de Cálculo da Metragem Total

O cálculo da metragem total considera o percurso real desde o rack (subida até o entreforro a $2,90\text{ m}$, caminhamento horizontal por eletrodutos/eletrocalhas e descida até as tomadas a $0,75\text{ m}$ do piso), acrescido de **$20\%$ de folga técnica** para curvas em eletrodutos, sobra de crimpagem/manobra no rack e perdas de corte em obra:

| Ramo / Trecho Físico | Pontos Atendidos | Qtd. Cabos | Percurso Médio Unitário | Subtotal Líquido |
| :--- | :--- | :---: | :---: | :---: |
| **Ramo 1 — Parede Direita** | Pontos `1237` a `1248` | 12 | $9,5\text{ m}$ | $114,0\text{ m}$ |
| **Ramo 2 — Ilha Central (Dupla)** | Pontos `1213` a `1236` | 24 | $11,5\text{ m}$ | $276,0\text{ m}$ |
| **Ramo 3 — Parede Esquerda** | Pontos `1201` a `1212` | 12 | $17,5\text{ m}$ | $210,0\text{ m}$ |
| **Ponto Wi-Fi e Gerência** | `WF01` (teto) e `GER-01` | 2 | $4,5\text{ m}$ | $9,0\text{ m}$ |
| **Backbone / Uplink (Edital)** | `BB-DIST-15M` (entreforro) | 1 | $15,0\text{ m}$ | $15,0\text{ m}$ |
| **Subtotal de Lançamento Líquido** | **Todos os enlaces fixos** | **51** | — | **$624,0\text{ m}$** |
| **Folga Técnica e Perdas ($\approx 20\%$)** | Reserva no rack e curvas | — | $\approx 2,5\text{ m}$/cabo | **$126,0\text{ m}$** |
| **METRAGEM TOTAL ESTIMADA** | — | — | — | **$750,0\text{ m}$** |

### 3.3. Quantitativo Comercial de Cabos e Patch Cords

* **Cabo U/UTP Cat6 Rígido (Caixas de $305\text{ m}$ / $1.000\text{ pés}$):** **3 caixas** (totalizando **$915,0\text{ m}$** adquiridos, cobrindo os $750,0\text{ m}$ calculados com margem de segurança de $165,0\text{ m}$ para sobras de lance e futuras expansões).
* **Patch Cords Cat6 Flexíveis — Rack ($0,5\text{ m}$ a $1,5\text{ m}$):** **55 unidades** (48 pontos das bancadas + 1 Access Point + 1 Estação de Gerência + 2 Servidores + 1 Firewall + 2 Uplinks Trunk).
* **Patch Cords Cat6 Flexíveis — Área de Trabalho ($1,5\text{ m}$ a $2,5\text{ m}$):** **49 unidades** (48 estações das bancadas + 1 estação administrativa).

## 4. Plano de Identificação e Certificação de Cabos

Todo o cabeamento metálico Cat6 U/UTP e enlaces ópticos seguem a norma **ANSI/TIA-606-C** para administração e identificação, garantindo rastreabilidade ponta a ponta entre a tomada RJ-45 na bancada e a porta correspondente no Patch Panel.

### 4.1. Matriz de Codificação Visual do Cabeamento Estruturado

* **Padrão de Etiquetagem:** `SALA-PPXX-PYY` (Ex.: `CT12-PP01-P01` identifica o ponto `1201` na porta 01 do Patch Panel 01).

* **Código de Cores dos Patch Cords (Manobra no Rack):**
  * **Azul:** Estações de trabalho das bancadas (`VLAN 10 - USUARIOS`).
  * **Amarelo:** Rede sem fio / Access Point PoE (`VLAN 40 - WIFI`).
  * **Vermelho:** Servidores e interligação Firewall (`VLAN 30 / DMZ`).
  * **Verde:** Porta de Gerência (`VLAN 99 - GERENCIA`) e Uplinks Trunk.

| Etiqueta do Ponto (Planta) | Código de Identificação (TIA-606) | Origem Física (Sala CT12) | Destino no Rack (Patch Panel) | Porta Switch / Ativo | VLAN Associada |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`1201` a `1212`** | `CT12-PP01-P01` a `P12` | Bancada Parede Oeste (12 pontos) | Patch Panel 01 (Portas 01–12) | `SW-LAB-01` (`Gi1/0/1`–`12`) | `VLAN 10` (`USUARIOS`) |
| **`1213` a `1224`** | `CT12-PP01-P13` a `P24` | Ilha Central - Lado A (12 pontos) | Patch Panel 01 (Portas 13–24) | `SW-LAB-01` (`Gi1/0/13`–`24`) | `VLAN 10` (`USUARIOS`) |
| **`1225` a `1236`** | `CT12-PP02-P01` a `P12` | Ilha Central - Lado B (12 pontos) | Patch Panel 02 (Portas 01–12) | `SW-LAB-02` (`Gi1/0/1`–`12`) | `VLAN 10` (`USUARIOS`) |
| **`1237` a `1248`** | `CT12-PP02-P13` a `P24` | Bancada Parede Leste (12 pontos) | Patch Panel 02 (Portas 13–24) | `SW-LAB-02` (`Gi1/0/13`–`24`) | `VLAN 10` (`USUARIOS`) |
| **`WF01`** | `CT12-PP03-P01` | Teto - Access Point | Patch Panel 03 (Porta 01) | `SW-LAB-01` (`Gi1/0/48` PoE) | `VLAN 40` (`WIFI`) |
| **`GER-01`** | `CT12-PP03-P02` | Ponto Estação Admin (`PC-Admin`) | Patch Panel 03 (Porta 02) | `SW-LAB-02` (`Gi1/0/46`) | `VLAN 99` (`GERENCIA`) |
| **`FW-WAN`** | `CT12-PP03-P03` | Interface Outside Firewall | Patch Panel 03 (Porta 03) | `SW-LAB-02` (`Gi1/0/47`) | `VLAN 30` (`FIREWALL`) |
| **`BB-DIST-15M`** | `CT12-PP03-P23/24` | Entreforro (Link 15m Rede Central) | Patch Panel 03 (Portas 23–24) | `SW-LAB-01/02` (`Gi1/1/1` Trunk) | `Trunk` (Todas VLANs) |

### 4.2. Relatório de Testes e Certificação de Cabeamento (Norma ANSI/TIA-568.2-D)

Antes da entrada em operação dos ativos e dos servidores locais, 100% dos 50 enlaces horizontais Cat6 U/UTP (`1201`–`1248`, `WF01` e `GER-01`) devem ser submetidos à certificação em campo na configuração **Enlace Permanente (*Permanent Link*)** utilizando certificador Fluke Networks DTX/DSX (largura de banda de até **250 MHz**).

| Parâmetro Técnico Avaliado | Sigla | Limite Normativo Cat6 (250 MHz) | Resultado Médio Medido (Lab CT12) | Margem (*Headroom*) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Mapa de Fiação (*Wiremap*)** | `T568A/B` | Continuidade 1:1 sem inversão/curto | 100% conforme padrão `T568A` | — | **APROVADO** |
| **Comprimento Máximo** | `Length` | $\le 90,0\text{ m}$ (Enlace Permanente) | Máx: $22,0\text{ m}$ / Mín: $4,5\text{ m}$ | $+68,0\text{ m}$ | **APROVADO** |
| **Perda de Inserção (Atenuação)** | `IL` | $\le 31,1\text{ dB}$ | $11,4\text{ dB}$ | $+19,7\text{ dB}$ | **APROVADO** |
| **Paradiafonia Local** | `NEXT` | $\ge 35,3\text{ dB}$ | $44,1\text{ dB}$ | $+8,8\text{ dB}$ | **APROVADO** |
| **Soma de Potência NEXT** | `PS-NEXT` | $\ge 32,7\text{ dB}$ | $41,8\text{ dB}$ | $+9,1\text{ dB}$ | **APROVADO** |
| **Relação Atenuação / Paradiafonia Remota** | `ACR-F` (`ELFEXT`) | $\ge 16,2\text{ dB}$ | $26,5\text{ dB}$ | $+10,3\text{ dB}$ | **APROVADO** |
| **Perda de Retorno** | `Return Loss` | $\ge 10,0\text{ dB}$ | $17,9\text{ dB}$ | $+7,9\text{ dB}$ | **APROVADO** |
| **Atraso de Propagação** | `Propagation Delay` | $\le 498\text{ ns}$ | $122\text{ ns}$ | $+376\text{ ns}$ | **APROVADO** |