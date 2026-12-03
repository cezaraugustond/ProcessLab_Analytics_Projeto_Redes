# 📘 Manual Executivo: ProcessLab Analytics

> **Empresa Fornecedora:** Cézar Augusto Nascimento Dias  
> **Categoria do Serviço:** Dados e BI  
> **Modelo de Implantação:** Instalação Local (na infraestrutura do cliente) realizada pela nossa equipe  

---

## 1. O que é e para que serve?

O **ProcessLab Analytics** é uma solução de inteligência de dados instalada diretamente na infraestrutura local da sua empresa para ajudar gestores e equipes a transformar planilhas dispersas e grandes volumes de informações operacionais em painéis visuais interativos, facilitando a tomada de decisões estratégicas com total privacidade.

**Principais benefícios para a empresa:**
- **Decisões Rápidas Baseadas em Dados:** Centraliza informações de diferentes departamentos e arquivos em gráficos claros e filtros interativos, eliminando o trabalho manual repetitivo de cruzar planilhas estáticas e reduzindo erros de interpretação.
- **Colaboração Segura por Perfil de Acesso:** Permite compartilhar painéis executivos com gestores, analistas e equipes definindo exatamente quem pode apenas visualizar os resultados e quem tem permissão para explorar ou atualizar as bases de dados.
- **Autonomia e Privacidade Total:** Todos os dados corporativos, planilhas e indicadores financeiros ou operacionais permanecem armazenados exclusivamente nos servidores internos da empresa, sem envio de informações sensíveis para nuvens de terceiros e sem custos recorrentes de licenciamento por usuário.

---

## 2. Como funciona a contratação e implantação local


Diferente de sistemas que dependem de mensalidades em nuvem, o **ProcessLab Analytics** é implantado **dentro da sua empresa**, garantindo velocidade máxima na rede interna:

1. **Aquisição dos Equipamentos:** Sua empresa providencia o computador/servidor local e os itens básicos listados na tabela abaixo.
2. **Instalação Chave na Mão:** A equipe técnica da **ProcessLab Analytics** realiza toda a instalação do sistema, configuração de segurança e integração com os equipamentos da sua rede.
3. **Acesso Interno Simplificado:** Após a instalação, o gestor acessa os painéis pelo navegador de qualquer computador conectado à rede da empresa (ou via acesso remoto seguro).

---

## 3. Lista de Compras: Equipamentos Necessários (Infraestrutura Local)

Para que nossa equipe instale o **ProcessLab Analytics** e ele opere com rapidez mesmo quando vários usuários acessarem os painéis ao mesmo tempo, sua empresa precisará disponibilizar a seguinte estrutura física local:

## 3. Lista de Compras: Equipamentos Necessários (Infraestrutura Local)

Para que nossa equipe instale o **ProcessLab Analytics** e ele opere com alta disponibilidade e sem lentidão mesmo com vários acessos simultâneos, sua empresa precisará disponibilizar a seguinte estrutura física local:

| Equipamento | Especificação Mínima (Para Cotação) | Obrigatório? | Para que serve na solução? |
| :--- | :--- | :---: | :--- |
| **02 Servidores de Rack 1U** | 2x Intel Xeon Silver, 64GB RAM ECC, 2x SSD NVMe 960GB em RAID 1 e fonte redundante | Sim | **Equipamentos principais** que hospedam a aplicação e o banco de dados separadamente, garantindo velocidade e redundância para todas as análises. |
| **Switch Gerenciável L2/L3** | Mínimo de 24 portas Gigabit (10/100/1000 Mbps) com portas uplink SFP/SFP+ 10G, padrão Rack 19" 1U (com PoE+ caso utilize pontos Wi-Fi ou câmeras) | Sim | Interliga os computadores dos usuários e os servidores na rede local em alta velocidade, permitindo segmentar e priorizar o tráfego de dados. |
| **Firewall Dedicado** | Appliance corporativo de segurança (Stateful Inspection / VPN / IPS) com interfaces Gigabit Ethernet, padrão Rack 19" 1U | Sim | Protege os servidores e as bases de dados internas contra invasões e acessos não autorizados. |
| **Rack Fechado de Parede 19" — 24Us** | Estrutura metálica com porta frontal em vidro temperado com chave, laterais removíveis e kit de ventilação | Sim | Acomoda, organiza e protege fisicamente os servidores, switches, firewall e cabeamento em um ambiente ventilado e trancado. |
| **Patch Panel Cat6 24 Portas (Rack 19" 1U)** | Padrão T568A/B com guia traseiro de cabos e porta-etiquetas frontal | Sim | Centraliza e identifica de forma organizada todos os cabos de rede que chegam das estações de trabalho até o rack. |
| **Caixa de Cabo de Rede Cat6 U/UTP (305 metros) + Acessórios de Ponta** | Cabo 100% cobre sólido 23 AWG (metragem final a verificar conforme levantamento físico do ambiente), acompanhado de tomadas RJ-45 fêmea e patch cords de manobra | Sim | Realiza a interligação física estruturada entre o rack e os pontos de rede das estações de trabalho e servidores. |
| **No-Break (UPS) Senoidal Online Dupla Conversão (Rack 2U)** | Potência 3.000 VA (3 kVA), fator de potência 0.9, banco de baterias interno com autonomia mínima de 30 min | Opcional (Recomendado) | Mantém os servidores e ativos de rede ligados durante quedas de energia, evitando perda de dados ou desligamentos bruscos. |
| **Access Point Wi-Fi 6** | Ponto de acesso Dual-Band AX3000 de teto com alimentação via cabo de rede (PoE) | Opcional | Permite que gestores e equipes acessem os painéis do **ProcessLab Analytics** por notebooks e tablets sem depender de cabo. |
| **Microcomputador Desktop Completo (Estação de Trabalho)** | Processador Intel Core i5/Ultra 5 (ou equivalente), 16GB RAM DDR5, SSD NVMe 512GB, Monitor 23,8" Full HD, teclado e mouse | Opcional | Terminais de acesso para os usuários finais (caso a empresa ainda não possua computadores para a equipe visualizar os painéis). |

> **Resumo para o Setor de Compras:** Para colocar o **ProcessLab Analytics** em operação, o investimento obrigatório concentra-se no núcleo de processamento, segurança e cabeamento estruturado (os **2 servidores de rack, switch gerenciável de no mínimo 24 portas, firewall dedicado, rack 24U, patch panel e cabos Cat6** conforme metragem do local), sendo o **no-break**, o **Wi-Fi 6** e as **estações de trabalho** aquisições complementares caso a empresa ainda não possua essa estrutura instalada.

---

## 4. Acesso à Versão de Demonstração na Nuvem (Test Drive)


Antes de adquirir os equipamentos ou agendar a instalação local, você pode testar todas as funcionalidades do sistema através do nosso ambiente de demonstração hospedado na nuvem:

* **Link de Acesso (Nuvem):** `[https://inserir-link-da-demo-na-nuvem.com]`
* **Usuário:** `aluno`
* **Senha:** `aluno`

### Roteiro de Avaliação Rápida (3 minutos):
1. **Painel Principal (*Dashboards*):** Ao entrar no **ProcessLab Analytics**, observe a tela inicial com os painéis executivos já publicados, onde o gestor visualiza indicadores consolidados, gráficos interativos e filtros dinâmicos que atualizam toda a análise em tempo real.
2. **Simulação Prática (Importação de Dados e Criação de Gráfico):** Clique no botão **`+` (*Create* / Criar) → *Data* (Dados) → *Upload Excel file to database* (Enviar arquivo Excel)** — ou acesse o menu ***Datasets* (Conjuntos de Dados)** — para importar uma planilha `.xlsx` diretamente do computador, escolher as métricas na tela visual de exploração e gerar um novo gráfico sem precisar programar.
3. **Relatórios Gerenciais e Compartilhamento (*Charts* e *Dashboards*):** Acesse o menu ***Dashboards* (Painéis)** para incorporar o novo gráfico criado a um painel gerencial pronto para apresentação à diretoria e conferir o controle de permissões por perfil de usuário em ***Settings* (Configurações) → *List Users* (Listar Usuários)**.

*(Nota: Este ambiente na nuvem utiliza dados fictícios apenas para demonstração e é reiniciado automaticamente a cada 4 horas).*

---

## 5. Suporte e Implantação

* **Empresa Responsável:** Cézar Augusto Nascimento Dias
* **Consultor Técnico:** Cézar Augusto Nascimento Dias
* **Prazo de Instalação Local:** 1 a 2 dias úteis após a entrega dos equipamentos na empresa
