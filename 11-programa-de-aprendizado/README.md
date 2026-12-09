# 🎣 11 · Programa de Conscientização em Segurança da Informação

![ISO 27001](https://img.shields.io/badge/ISO_27001-A.6.3-4A90D9?style=flat)
![NIST SP 800-50](https://img.shields.io/badge/NIST-SP_800--50_Rev.1-E74C3C?style=flat)
![Python](https://img.shields.io/badge/Python-Pandas-3776AB?style=flat)

> O RH teve 88,9% de presença no treinamento. E a maior taxa de clique da empresa.

| | |
|---|---|
| 🗂️ **Tipo** | Projeto simulado |
| 📚 **Referências** | NIST SP 800-50 Rev.1 · ISO/IEC 27001:2022 Anexo A (A.6.3, conscientização, educação e treinamento) · KnowBe4 Security Culture Maturity Model (referência de fornecedor, não norma) |
| 📦 **Entregáveis** | Programa anual · material de treinamento · tratamento de dados · índice de risco por área · relatório de achados e recomendações |
| 🎯 **Público do documento** | Segurança da Informação e board da CloudFlux |

> ⚠️ **Projeto de simulação.** A CloudFlux, as pessoas citadas, os dados do treinamento e os resultados da campanha de phishing são **fictícios**. Não representam nenhuma empresa real.

**Elaborado por:** Carolina Menezes, Analista de GRC — CloudFlux · **Data:** fevereiro/2027

---

## 🏢 Cenário

Em março de 2026, antes de a CloudFlux ter uma política de segurança, a área de Segurança da Informação fez uma primeira rodada de treinamento, com apresentação de boas práticas e phishing simulado. A segunda rodada, prevista para o semestre, não aconteceu.

Com a [PSI (Projeto 09)](../09-politica-seguranca-informacao/) aprovada em outubro, a empresa passou a ter política, mas não um programa contínuo. Ninguém sabia dizer, com números, qual área estava mais exposta.

🚨 **O gatilho:** formalizar o programa de conscientização para as 180 pessoas da CloudFlux, treinar a empresa e medir o que aconteceu depois.

📌 **Papel:** analista de GRC.

📌 **Escopo:** programa anual, treinamento geral, análise dos resultados por área, índice de risco e recomendação de retreinamento.

📌 **Fora do escopo:** disparo real de phishing, automação de convites, monitoramento contínuo e avaliação do conteúdo da rodada de março.

---

## 🗓️ 1. Programa anual

O ciclo: **treinar → testar → medir → decidir → reforçar**, e testar de novo.

| Quando | Ação | Público | Canal | Responsável | Métrica |
|---|---|---|---|---|---|
| 03/12/2026 | Treinamento anual e lançamento do programa | Empresa toda | Reunião | Marina | Taxa de conclusão |
| 07/01/2027 | Phishing simulado (bônus falso) | Empresa toda | E-mail | TI | Clique e reporte |
| Fev/2027 | Análise de dados e índice por área | Equipe SI | — | Carolina | — |
| Mar/2027 | Apresentação dos achados e decisão | Equipe SI | Reunião | Marina | — |
| 28/04/2027 | Phishing segmentado | Jurídico, TI, Produto, Engenharia | E-mail | TI | Clique e reporte |
| 20/05/2027 | Retreinamento direcionado | Setores com pior índice | Reunião | Marina | Conclusão da área |
| Jun/2027 | Análise de dados e índice por área | Equipe SI | — | Carolina | — |
| 15/07/2027 | Phishing geral (documento falso) | Empresa toda | E-mail | TI | Clique e reporte |
| Ago/2027 | Análise de dados e índice por área | Equipe SI | — | Carolina | — |
| Set/2027 | Apresentação dos achados e decisão | Equipe SI | Reunião | Marina | — |
| 05/10/2027 | Treinamento anual (Mês da Cibersegurança) | Empresa toda | Reunião | Marina | Taxa de conclusão |
| 11/11/2027 | Phishing segmentado | Financeiro, Customer Success, Comercial, Marketing | E-mail | TI | Clique e reporte |
| 06/12/2027 | Retreinamento direcionado | Setores com pior índice | Reunião | Marina | Conclusão da área |

📌 Ações com data completa são as que alcançam o público. Análises e decisões internas da Segurança da Informação são planejadas por mês.

<details>
<summary>💬 Cápsulas mensais (Slack, RH, empresa toda)</summary>

Ações de reforço, sem métrica formal.

| Mês (2027) | Tema |
|---|---|
| Janeiro | Tríade CIA |
| Fevereiro | Por que as senhas precisam ser difíceis? |
| Março | Mesa limpa e tela bloqueada |
| Abril | Como identificar phishing? |
| Maio | IA generativa: riscos de vazar dados em prompts |
| Junho | Links e anexos suspeitos |
| Julho | Shadow IT: ferramentas não autorizadas |
| Agosto | Por que manter os sistemas atualizados |
| Setembro | Caí em um golpe: o que fazer e como reportar |
| Outubro | O ser humano como fator de risco |
| Novembro | LGPD no dia a dia ([Projeto 08](../08-lgpd-mapeamento-ripd/)) |
| Dezembro | Segurança da informação é responsabilidade de todos |

</details>

---

## 🎤 2. Treinamento geral

Em **03/12/2026**, o programa foi lançado com um treinamento para a empresa toda, apoiado em uma apresentação em quatro blocos:

1. Por que segurança importa para a CloudFlux
2. Os pontos principais da PSI
3. O caso de IA e ferramentas não autorizadas
4. Como reportar um incidente

📎 **[Ver a apresentação do treinamento](CloudFlux_PSI_2026.pdf)**

---

## 🐍 3. Tratamento dos dados

Os dados foram tratados em Python (Pandas) e agrupados por área, para calcular taxa de clique, taxa de reporte, presença e índice de risco.

> 🤖 **Sobre o código:** o script em Python (Pandas) foi gerado por IA. As regras de análise, como o mínimo de 15 minutos para contar presença, foram decisões minhas.

📂 [Dados](data/) · [Script](notebooks/)

**Fontes:** planilha de presença do RH, ata do Microsoft Teams e registros da campanha de phishing de janeiro de 2027.

**Critério de presença:** os valores que já constavam na planilha do RH foram mantidos. Os campos em branco foram preenchidos pela ata:

| Situação na ata | Marcação |
|---|---|
| 15 minutos ou mais | Sim |
| Menos de 15 minutos | Não |
| Não aparece | Sem registro |

### ⚠️ Limitações

- **Cobertura parcial da base:** a CloudFlux tem 180 pessoas, mas a análise reúne 172. As 8 restantes (estagiários e PJs) não constavam na lista do RH.
- **Sem registro não é ausência confirmada:** 8 pessoas do Financeiro estão nessa situação, o que pode indicar falha da plataforma ou entrada e saída rápida.
- **Presença não é aprendizado:** o RH teve alta presença e alta taxa de clique.
- **Phishing simulado é um indicador:** o comportamento diante de uma ameaça real pode ser diferente.

---

## 📊 4. Índice de risco por área

| Departamento | Pessoas | Clique | Reporte | Presença |
|---|:---:|:---:|:---:|:---:|
| RH | 9 | 55,6% | 0,0% | 88,9% |
| Financeiro | 13 | 53,8% | 0,0% | 20,0%* |
| Customer Success | 22 | 50,0% | 4,5% | 63,6% |
| Comercial/Vendas | 26 | 50,0% | 3,8% | 53,8% |
| Marketing | 14 | 35,7% | 7,1% | 57,1% |
| Jurídico | 5 | 20,0% | 40,0% | 80,0% |
| Engenharia | 52 | 19,2% | 25,0% | 71,2% |
| Infraestrutura/TI | 11 | 18,2% | 45,5% | 100,0% |
| Produto | 17 | 11,8% | 23,5% | 76,5% |
| Segurança da Informação | 3 | 0,0% | 100,0% | 100,0% |

\* Calculada sobre os 5 colaboradores com registro. Se os 8 "Sem registro" contassem como ausentes, a presença seria de 7,7% e o índice subiria para 75,4, sem mudar a classificação.

**Fórmula:** `(clique × 0,50) + ((100 − reporte) × 0,30) + ((100 − presença) × 0,20)`

| Departamento | Índice | Classificação |
|---|:---:|---|
| Financeiro | 72,9 | 🔴 Crítico |
| Comercial/Vendas | 63,1 | 🔴 Crítico |
| Customer Success | 60,9 | 🔴 Crítico |
| RH | 60,0 | 🔴 Crítico |
| Marketing | 54,3 | 🟡 Elevado |
| Engenharia | 37,9 | 🟡 Elevado |
| Produto | 33,6 | 🟢 Moderado |
| Jurídico | 32,0 | 🟢 Moderado |
| Infraestrutura/TI | 25,4 | 🟢 Moderado |
| Segurança da Informação | 0,0 | 🟢 Referência |

**Faixas:** Crítico (60 ou mais) · Elevado (35 a 59,9) · Moderado (abaixo de 35).

---

## 🔍 5. Relatório de achados

Em dezembro de 2026, a CloudFlux realizou a primeira sessão de treinamento em segurança da informação após a aprovação da PSI, voltada a toda a empresa. Em janeiro de 2027, veio o phishing simulado.

### Achados principais

**1. Exposição elevada nas áreas de negócio.** Financeiro, Comercial/Vendas, Customer Success e RH tiveram 50% de clique ou mais, acima da [linha de base do setor (30 a 40%)](https://ecosire.com/pt/blog/security-awareness-training-program). O Financeiro preocupa em especial: lida com transações e é alvo prioritário de Business Email Compromise (BEC).

**2. Reporte quase inexistente nas áreas críticas.** RH e Financeiro registraram 0%. O treinamento orientou o reporte por e-mail e Slack, mas a campanha mediu o botão do cliente de e-mail, que não foi apresentado. A barreira pode ser cultural e também de canal, e a taxa pode subestimar o comportamento real.

**3. Presença não garantiu mudança de comportamento.** O RH teve a maior presença entre as áreas de negócio (88,9%) e a maior taxa de clique da empresa (55,6%).

**4. Áreas técnicas mais maduras.** Segurança da Informação, Produto e Infraestrutura/TI tiveram as menores taxas de clique. Segurança da Informação e Infraestrutura/TI, as maiores de reporte (100% e 45,5%).

### 🌡️ Números gerais

| Recorte | Clique | Reporte | Fator de Resiliência |
|---|:---:|:---:|:---:|
| Áreas de negócio (89 pessoas) | 47,2% | 5,6% | ~0,12 |
| Empresa toda (172 pessoas) | 32,6% | 17,4% | ~0,54 |

O **Fator de Resiliência** é a taxa de reporte dividida pela taxa de clique. Abaixo de 1, a organização clica mais do que reporta. Contam como áreas de negócio: RH, Financeiro, Customer Success, Comercial/Vendas, Marketing e Jurídico.

### 🧗 Maturidade

Pelo modelo da KnowBe4, a CloudFlux foi posicionada no **Nível 3 (Programmatic Security Awareness & Behavior)**. É uma avaliação qualitativa, que considera o programa anual formalizado, e não só a primeira sessão. O objetivo é avançar para o **Nível 4 (Security Behavior Management)**, com reporte consistente e clique abaixo de 10%.

---

## 🛠️ 6. Recomendações

1. **Treinamento específico** para Financeiro, Comercial/Vendas, RH e Customer Success, com exemplos de BEC e phishing direcionado. A ação é definida em março e a medição segmentada ocorre em novembro.
2. **Rever o formato do treinamento**, com formulário de avaliação sobre clareza, segurança para reportar, eficácia do formato e conexão com situações reais.
3. **Reforçar a cultura de reporte** e apresentar o botão de reportar do e-mail, para que o canal ensinado e o canal medido sejam o mesmo. E-mail de segurança e Slack seguem como canais formais.
4. **Reconhecer as áreas de referência:** Infraestrutura/TI e Segurança da Informação.
5. **Acompanhar metas para o próximo ciclo:**

| Métrica | Baseline (jan/2027) | Meta |
|---|:---:|:---:|
| Clique (áreas de negócio) | 47,2% | Abaixo de 25% |
| Reporte (áreas de negócio) | 5,6% | Acima de 15% |
| Fator de Resiliência (áreas de negócio) | ~0,12 | Acima de 0,5 |
| Presença no treinamento | Variável | Acima de 80% em todas as áreas |

---

## ✅ O que este projeto demonstra

- Entender que conscientização é **programa**, com calendário, dono e métrica, e não um treinamento solto.
- Medir **comportamento**, e não só presença.
- Definir **critérios de análise** e registrar o que os dados não permitem afirmar.
- Perceber que o **canal ensinado** e o **canal medido** precisam ser o mesmo.
- Ligar cada **achado** a uma **recomendação** com meta.

## 🔜 Próximo nível

- 🐍 **Revisar e estudar o código** de tratamento dos dados.
- 🔊 **Medir o botão de reportar** depois que ele for apresentado no treinamento.
- 🔁 **Comparar os ciclos** para saber se o comportamento mudou.

## 🧵 Na série CloudFlux

- 📄 A [PSI (Projeto 09)](../09-politica-seguranca-informacao/) colocou os treinamentos como diretriz obrigatória e apontou o programa de conscientização como próximo passo. Este projeto cumpre essa promessa.
