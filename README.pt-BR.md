<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img alt="rebec-search-fidelity: seis termos diferentes devolveram uma única página idêntica byte a byte, de 69.877 bytes; para dengue o banco do registro tem 17 ensaios e a busca pública mostra 14." src="assets/brand/banner-pt-BR-light.svg" width="100%">
</picture>

**Em 2026-08-25 a busca pública do ReBEC, um registro primário da OMS (ICTRP), respondeu a seis consultas diferentes com a mesma página idêntica byte a byte e mostrou 14 dos 17 ensaios que o endpoint de dados do próprio registro devolve para `dengue`. Este repositório guarda os instrumentos, as capturas congeladas e os números selados.**

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22102596.svg)](https://doi.org/10.5281/zenodo.22102596)
[![License: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue)](LICENSES/Apache-2.0.txt)
[![License: CC BY 4.0](https://img.shields.io/badge/paper-CC--BY--4.0-blue)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](pyproject.toml)
[![tests](https://img.shields.io/badge/tests-23_passing-brightgreen)](tests/)
[![reproducible](https://img.shields.io/badge/reproducible-SHA--256_chain-brightgreen)](PROVENANCE.json)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18544/badge)](https://www.bestpractices.dev/projects/18544)

</div>

> [!NOTE]
> **Errata, 2026-12-22.** Três dos scripts de medição podiam relatar um veredito que não mediram (busca bloqueada lida como "consertada", qualquer falha de certificado lida como "não cobre o host"). Os números publicados não mudam; os scripts corrigidos, o selo refeito e os itens em aberto estão em [`ERRATA.md`](ERRATA.md).

> [!IMPORTANT]
> **Resultado, como observações datadas.** Em **2026-08-25** (UTC): **(1)** a caixa de busca da página inicial do
> registro enviava o visitante a um nome de host que o certificado TLS então servido não cobria, e a versão do Chrome
> usada na medição exibia uma página de bloqueio de segurança; **(2)** seis termos diferentes devolveram HTTP 200 com um único corpo idêntico
> byte a byte de **69.877 bytes**, enquanto o endpoint de dados do registro informava 17, 1.452, 1, 0, 0 e 0
> registros de 9.629 para eles; **(3)** para `dengue` o endpoint de dados devolveu **17** ensaios (uma nova medição em setembro registrou 18) e a
> busca pública mostrou **14** (recall 14/17, um termo, relativo a esse endpoint). Capturas do Internet Archive de
> três consultas diferentes em **2025-09-23** também são idênticas byte a byte, **336 dias** antes: dois pontos
> medidos, não uma série contínua.
>
> **Estado na última medição (2026-09-04).** O defeito 1 tinha reparo conhecido: a verificação de nome de host do
> `www` foi bem-sucedida em 2026-09-04, e o registro de transparência de certificados lista um certificado válido desde
> 2026-08-25 (os dois registros não trazem um número de série em comum). O defeito 2 seguia valendo (seis termos, um corpo de
> 71.162 bytes). O recall não foi medido de novo. O estado do registro em 2026-12-22 está na nota abaixo.

> [!NOTE]
> **O registro em 2026-12-22 (observado depois deste relatório; não faz parte dele).** Este relatório descreve o que foi medido em 2026-08-25 (e o estado do reparo em 2026-09-04); hoje o registro está melhor do que o relatório descreve. Visto num navegador real em 2026-12-22, 18:06-18:07 (GMT-3): o endereço que o relatório mediu (`/search/query/simple`) responde "404 Page Not Found"; uma página nova, `/busca`, filtra (`dengue` cerca de 35-36 resultados, `diabetes` cerca de 1.820, `Creutzfeldt` nenhum). Para `dengue` o endpoint de dados tinha **18** ensaios (os 17 de agosto mais RBR-10zsdjr9) e a página nova achou **17 dos 18**; dos 17 deste relatório achou 16 (a página antiga achava 14). O que faltou, RBR-5vpyh4, é um ensaio de Covid-19 cuja página não contém a palavra "dengue"; buscando pelo código ele aparece. Um termo, um dia, contagens aproximadas (do Google). A cobertura em outros termos não foi medida; esta nota não diz o que mudou, por quê nem quando, e não chama o defeito 2 de consertado.

> [!NOTE]
> **Ordem dos fatos em torno do relatório (UTC; registro do autor, não uma medição).** Em 2026-08-25, às 20:05, o autor avisou o registro e o Serviço de Informação ao Cidadão (SIC) da Fiocruz dos problemas, antes de publicar. Às 22:54:08 passou a valer o certificado novo, que cobre o host `www` (já registrado no §5.1 do relatório). Às 23:29 a coordenação do registro respondeu, agradecendo o aviso e dizendo que, por precaução, retirou a busca pelo Google da página enquanto a equipe técnica investigava o problema relatado. Em 2026-09-04 a nova medição encontrou o certificado consertado e o endereço antigo de busca ainda respondendo; em 2026-12-22 o endereço antigo responde 404 e a página nova `/busca` achou 17 dos 18 ensaios de `dengue` (nota acima). **O que se pode afirmar:** por declaração do próprio registro, a retirada preventiva foi feita por causa do problema relatado, e o registro respondeu em cerca de três horas e meia, o que merece reconhecimento. **O que não se pode afirmar:** que o relatório causou o certificado novo ou a página `/busca` de hoje; só se conhece a ordem das datas. A mensagem está com o autor e não é distribuída neste pacote.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img alt="69.877 bytes, a mesma página para os seis termos; 14/17 ensaios de dengue achados pela busca pública; 11 meses entre os dois pontos medidos; 1 de 3 defeitos com reparo conhecido (em 2026-09-04)." src="assets/brand/cards-pt-BR-light.svg" width="100%">
</picture>

## O relatório

- **[Inglês](docs/paper/MANUSCRIPT-en.md)**: versão de referência.
- **[Português](docs/paper/MANUSCRITO-pt-BR.md)**: tradução integral, mesmo depósito, mesmo DOI.

Os dois são depositados juntos; onde divergem, vale o inglês. Estão selados e, em alguns pontos, dizem mais do que a
evidência preservada mostra: esta página apresenta uma interpretação mais restrita, e o
[ADR 0003](docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md) lista as diferenças (em inglês).

![Terminal: a verificação de integridade da cadeia selada e depois a suíte de testes](assets/demo/verify-light.gif#gh-light-mode-only)
![Terminal: a verificação de integridade da cadeia selada e depois a suíte de testes](assets/demo/verify-dark.gif#gh-dark-mode-only)

## Como ler estes números

| Observação | O que é | O que não é |
|---|---|---|
| Um corpo para seis termos | Seis requisições, uma data, uma configuração de cliente; tamanho, MD5 e SHA-256 de cada corpo estão registrados e são iguais | Uma afirmação sobre todo cliente, toda consulta ou todo dia. Os corpos em si não foram guardados |
| A página é um elemento do Google Custom Search | Lido do HTML arquivado e do script do widget (`data/raw/cse.js`) | Evidência sobre tudo o que o servidor faz: não há rastro de rede preservado, então de onde vêm os resultados exibidos não está estabelecido |
| Recall 14/17 | Interseção de dois conjuntos de identificadores para **um termo**, relativa ao que o endpoint de dados devolveu | Relevância. Nenhum dos conjuntos é um padrão de referência validado por avaliadores; dois resultados só da busca pública (16 públicos, 14 em comum) são reportados à parte |
| Por que faltam 3 ensaios | O manuscrito atribui dois a falhas de índice e um a um campo não exibido | Um mecanismo estabelecido: não há diagnóstico de índice nem listagens de resultado preservados |
| 336 dias entre duas capturas | Duas datas medidas | Duração contínua: comportamento intermitente ou incidentes separados não estão excluídos |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img alt="Tamanho da página da busca pública por termo: 69.877 bytes para os seis termos, enquanto o banco do registro tem 17, 1.452, 1, 0, 0 e 0 registros para eles." src="assets/brand/chart-pt-BR-light.svg" width="100%">
</picture>

## Contribuições deste trabalho

1. **Uma pergunta medida com números.** A prática dos registros foi estudada quanto à adesão e à completude. Aqui a
   pergunta é outra: a busca pública do registro devolve o que o endpoint de dados guarda? A resposta vale para um
   registro, duas datas e um termo no recall.
2. **Um protocolo que se transfere.** As medições pareiam um termo de interesse com um **controle positivo** e testam se
   o corpo da resposta é **idêntico entre consultas diferentes**: duas verificações de baixo custo que distinguem uma
   resposta vazia de uma resposta que ignora a consulta. A abordagem vale para outros registros; o código publicado
   mira o ReBEC.
3. **Um achado feito para expirar.** Os instrumentos saem com código diferente de zero quando as respostas deixam de ser
   idênticas. Se o ReBEC repara a busca, o reparo, e não este relatório, vira o resultado de referência. O defeito 1 já tem reparo
   registrado.

## Em resumo

| | |
|---|---|
| Objeto | `ensaiosclinicos.gov.br`: ReBEC, registro primário da OMS (ICTRP) |
| Medido | 2026-08-25 (ao vivo), 2025-09-23 (Internet Archive), 2026-09-04 (estado do reparo) |
| Rotas | 5: HTML servido, navegador real, DNS/TLS, configuração publicada do widget, arquivo de terceiro |
| Recall | 14/17 para `dengue`, por conjunto de identificadores, nunca pela estimativa da própria interface |
| Não se afirma | intenção, negligência, culpa, nem qualquer coisa sobre os registros do registro |

## Início rápido

```bash
python -m pip install -r requirements.txt
python run_all.py
```

```text
=== code/make_figure.py --lang en
=== code/make_figure.py --lang pt
=== code/quality_checks.py --offline
-> veredicto: PASS (0 falhas)
=== -m pytest tests -q
17 passed, 1 deselected
=== scripts/verify_chain.py
[PASS] artifact_root matches (f15de0a41060e01b...)
CHAIN INTACT

Replication complete: figures regenerated byte-identically, every published number
tied to the frozen data, provenance verified.
```

Sem rede, sem biblioteca de gráficos, menos de um minuto. O `run_all.py` roda os `tests/` do relatório; os testes das
imagens rodam com `python -m pytest assets/brand`.

## Resultados (2026-08-25)

| Termo | Busca pública: HTTP | Corpo (bytes) | SHA-256 do corpo | Registros no endpoint de dados (de 9.629) |
|---|---|---|---|---|
| `dengue` | 200 | 69.877 | `bbf0281…f47946` | 17 |
| `diabetes` | 200 | 69.877 | `bbf0281…f47946` | 1.452 |
| `prion` | 200 | 69.877 | `bbf0281…f47946` | 1 |
| `Creutzfeldt` | 200 | 69.877 | `bbf0281…f47946` | 0 |
| `Jakob` | 200 | 69.877 | `bbf0281…f47946` | 0 |
| `priônica` | 200 | 69.877 | `bbf0281…f47946` | 0 |

As três colunas do corpo não variam; a última varia. Esse contraste é o defeito 2. O defeito 1 é a cadeia de
cinco elos medidos entre a caixa de busca e o aviso de segurança:

![Os cinco elos medidos entre a caixa de busca do registro e um aviso de segurança do navegador](output/figures/fig1-defect1-chain-pt.svg)

## O que se afirma e o que não

**Afirma-se.** Três propriedades observáveis de um sistema público em datas declaradas, cada uma medida por um
instrumento publicado (a enumeração no navegador que sustenta o recall foi feita à mão), a maioria por duas rotas, e subordinadas a uma observação: a página de busca pública é um
elemento de busca do lado do cliente que devolveu a mesma página para consultas diferentes.

**Não se afirma.** Nenhuma intenção, negligência ou culpa. Não que os dados cadastrados no ReBEC estejam incompletos: o
endpoint de dados respondeu a toda consulta feita. Não que a busca seja inutilizável: no host canônico, no uso do
navegador que foi medido, ela funcionou. Não que nunca tenha funcionado: a data de início não foi estabelecida. Não como as
pessoas chegam aos registros do ReBEC: o portal ICTRP da OMS, que se diz trazer os mesmos registros, não foi medido. Nem de onde vêm os resultados
exibidos, nem por que três ensaios faltaram. O defeito 1 não é generalizado além do Chrome atual, e qual de dois
mecanismos efetua a transição de `http` para `https` fica em aberto.

**Não foi preservado.** Os seis corpos de resposta de agosto (só tamanhos e hashes), a resposta bruta da API para
`dengue` e as exportações por execução da enumeração no navegador (só os conjuntos consolidados de identificadores) e
os payloads comprimidos originais do Wayback. Ver [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) (em inglês).

**Congelado.** As capturas em `data/raw/` e os JSONs selados em `output/` são evidência, não funções.

## Integridade

```bash
python scripts/verify_chain.py     # saída 0 = íntegra, saída 1 = um byte selado mudou
```

```text
artifact_root = f15de0a41060e01b9a90c6588c1dea36ad62fee9606b76535bfd9cb249f0bf2e
```

Uma cadeia SHA-256 de Merkle por estágio, dobrada da esquerda para a direita, sobre código, capturas, resultados
selados, figuras e os manuscritos. A raiz independe do ambiente, então qualquer revisor recalcula o mesmo valor; as
figuras entram nela e são regeneradas de forma idêntica, byte a byte ([um teste garante](tests/test_determinism.py)). A cadeia é pública e
pode ser refeita após uma mudança: mostra consistência com uma raiz publicada, não ausência de alteração desde a
captura.

## Estrutura

```text
code/            os instrumentos publicados e o controle de qualidade
scripts/         cadeia de proveniência: construir, verificar, utilitários de hash
tests/           todo número publicado como asserção; determinismo das figuras
assets/brand/    as imagens desta página, desenhadas a partir dos JSONs selados, e seus 6 testes
assets/demo/     as gravações de terminal (roteiros vhs e GIFs)
data/raw/        capturas congeladas: cse.js, contrato da API, um acerto da API, corpos do Wayback
data/derived/    conjuntos consolidados de identificadores: registros de medição, não refeitos a partir das capturas
output/          JSONs de medição selados e figures/
docs/paper/      as duas edições, a calibração congelada antes da pontuação, a auditoria
docs/evidence/   o registro do uso do navegador, a linha do tempo do arquivo, o primeiro enquadramento superado
docs/adr/        registros de decisão de arquitetura
PROVENANCE.json  o selo
```

## Autor

**Carlos Ulisses Flores** — CTO e Pesquisador-Chefe, Codex Hash Research Laboratory;
mestrando em Inteligência Artificial, American Global Tech University.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational)](http://lattes.cnpq.br/6905246706890561)

Sem financiamento. Sem conflitos de interesse. Nenhuma relação de qualquer tipo com o ReBEC, a Fiocruz ou o Google.

## Citação

Cite o **DOI do conceito** [`10.5281/zenodo.22102596`](https://doi.org/10.5281/zenodo.22102596) para se referir ao
trabalho como tal, e o **DOI da versão** da publicação que você de fato leu para se referir aos bytes exatos; cada
versão tem o seu, listado no registro do conceito (a 1.0.0 é `10.5281/zenodo.22102597`). O `artifact_root` acima
cobre os arquivos selados dessa versão.

```bibtex
@misc{flores2026rebec,
  author = {Flores, Carlos Ulisses},
  title  = {When a trial registry outsources its own search: measured defects
            in the public search of {ReBEC}},
  year   = {2026},
  doi    = {10.5281/zenodo.22102596},
  note   = {Version 1.1.1. artifact\_root
            f15de0a41060e01b9a90c6588c1dea36ad62fee9606b76535bfd9cb249f0bf2e}
}
```

Metadados legíveis por máquina: [`CITATION.cff`](CITATION.cff), [`codemeta.json`](codemeta.json). Como contribuir:
[`CONTRIBUTING.md`](CONTRIBUTING.md); conduta: [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md); segurança:
[`SECURITY.md`](SECURITY.md).

## Licença

Código Apache-2.0 · artigo, figuras e documentação CC-BY-4.0 · ver [`NOTICE`](NOTICE) para a divisão e para a situação
das capturas de terceiros redistribuídas como evidência.
