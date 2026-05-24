# Clyvo VET - Telemetria IoT & IoB (Smart Collar Simulator)

**Disciplina:** Disruptive Architectures: IOT, IOB & Generative IA  
**Instituição:** FIAP - Challenge 2026  
**Curso:** Análise e Desenvolvimento de Sistemas (2º Ano)  
**Desenvolvedor:** Kaiky Pereira Rodrigues Da Silva (RM:564578), Gabriel Costa Solano (RM:562325), Leandro Guarido de Oliveira (RM:561760)

---

## 🎥 Pitch e Demonstração Técnica
**Link do Vídeo (YouTube):** https://youtu.be/LNKrlrWlSZ0

---

## 🐶 O Problema
No modelo atual de medicina veterinária, a clínica é "cega" sobre o que acontece com o pet em casa. O tutor só percebe um problema quando ele já se agravou, resultando em um cuidado episódico e reativo. Isso gera perda de recorrência para as clínicas e menor *Lifetime Value* (LTV).

## 🚀 Nossa Solução e Arquitetura Disruptiva
Para resolver a falha de continuidade da jornada do pet estipulada no desafio da Clyvo VET, desenvolvemos uma infraestrutura de dados simulada baseada em **IoT** e **IoB**.

### 1. IoT (Internet of Things) - A Coleira como *Edge Device*
Em vez de depender da observação humana (que é falha e reativa), propomos a integração com *Smart Collars* (coleiras inteligentes). A coleira atua como um dispositivo de borda (*Edge Sensor*), coletando biometria e padrões de movimento (ex: frequência de coceira, agitação motora) 24/7. Esses dados são enviados via *payloads* JSON em tempo real para o nosso backend.

### 2. IoB (Internet of Behaviors) - Intervenção Proativa
O dado bruto não gera valor de negócio. Nosso motor de IA baseada em regras processa essa telemetria contínua. Quando um padrão anômalo é detectado (como um pico contínuo de coceira indicando dermatite ou parasitas), o sistema dispara um gatilho de IoB. 

Cruzamos o alerta clínico com um call-to-action financeiro (ex: Notificação Push oferecendo 15% de desconto em um check-up dermatológico). Isso modifica ativamente o comportamento do tutor, convertendo a inércia em uma ação preventiva de agendamento, aumentando a retenção da rede Clyvo VET.

---

## 💻 Como Executar o Projeto (Prova de Conceito)

Este projeto foi estruturado para ser extremamente leve e rodar de forma nativa e otimizada no **Windows**, sem necessidade de instalação de dependências externas ou conflitos de bibliotecas.

### Pré-requisitos
* Python 3.x instalado e adicionado ao `PATH` do Windows.

### Passo a Passo (Via PowerShell ou CMD)
1. Clone este repositório para a sua máquina local.
2. Abra o terminal (PowerShell ou Command Prompt) e navegue até a pasta do projeto.
3. Execute o script principal do simulador:

```powershell
Coleira-Inteligente.py