<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="rebec-search-fidelity: seis términos distintos devolvieron una única página idéntica byte a byte, de 69.877 bytes; para dengue la base del registro tiene 17 ensayos y la búsqueda pública muestra 14." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

**El 2026-08-25 la búsqueda pública de ReBEC, un registro primario de la OMS (ICTRP), respondió a seis consultas distintas con la misma página idéntica byte a byte y mostró 14 de los 17 ensayos que el endpoint de datos del propio registro devuelve para `dengue`. Este repositorio guarda los instrumentos, las capturas congeladas y los números sellados.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22102596.svg)](https://doi.org/10.5281/zenodo.22102596)
[![License: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue)](LICENSES/Apache-2.0.txt)
[![License: CC BY 4.0](https://img.shields.io/badge/paper-CC--BY--4.0-blue)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](pyproject.toml)
[![tests](https://img.shields.io/badge/tests-23_passing-brightgreen)](tests/)
[![reproducible](https://img.shields.io/badge/reproducible-SHA--256_chain-brightgreen)](PROVENANCE.json)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18544/badge)](https://www.bestpractices.dev/projects/18544)

</div>

> [!NOTE]
> **Fe de erratas, 2026-12-22.** Tres de los scripts de medición podían informar un veredicto que no habían medido (una búsqueda bloqueada leída como "reparada", cualquier fallo de certificado leído como "no cubre el host"). Las cifras publicadas no cambian; los scripts corregidos, el sello reconstruido y los puntos abiertos están en [`ERRATA.md`](ERRATA.md).

> [!IMPORTANT]
> **Resultado, como observaciones fechadas.** El **2026-08-25** (UTC): **(1)** el cuadro de búsqueda de la página de
> inicio del registro enviaba al visitante a un nombre de host que el certificado TLS que se presentaba entonces no cubría, y la versión
> de Chrome utilizada mostraba una página de advertencia de seguridad; **(2)** seis términos distintos devolvieron HTTP 200 con un
> único cuerpo idéntico byte a byte de **69.877 bytes**, mientras el endpoint de datos del registro informaba 17, 1.452, 1, 0, 0 y 0
> registros de 9.629 para ellos; **(3)** para `dengue` el endpoint de datos
> devolvió **17** ensayos (una nueva medición de septiembre registró 18) y la búsqueda pública mostró **14** (recall 14/17, un término, relativo a ese endpoint). Las
> capturas del Internet Archive de tres consultas distintas el **2025-09-23** también son idénticas byte a byte,
> **336 días** antes: dos puntos medidos, no una serie continua.
>
> **Estado en la última medición (2026-09-04).** El defecto 1 tenía una reparación conocida: la verificación del nombre
> de host de `www` se completó correctamente el 2026-09-04, y el registro de transparencia de certificados lista un
> certificado válido desde el 2026-08-25 (los dos registros no comparten número de serie). El defecto 2 seguía vigente (seis términos,
> un cuerpo de 71.162 bytes). El recall no se midió de nuevo. El estado del registro el 2026-12-22 está en la nota de abajo.

> [!NOTE]
> **El registro el 2026-12-22 (observado después de este informe; no forma parte de él).** Este informe describe lo medido el 2026-08-25 (y el estado de la reparación el 2026-09-04); hoy el registro está mejor de lo que el informe describe. Visto en un navegador real el 2026-12-22, 18:06-18:07 (GMT-3): la dirección que midió el informe (`/search/query/simple`) responde "404 Page Not Found"; una página nueva, `/busca`, filtra (`dengue` unos 35-36 resultados, `diabetes` unos 1.820, `Creutzfeldt` ninguno). Para `dengue` el endpoint de datos tenía **18** ensayos (los 17 de agosto más RBR-10zsdjr9) y la página nueva encontró **17 de los 18**; de los 17 de este informe encontró 16 (la página antigua encontraba 14). El que faltó, RBR-5vpyh4, es un ensayo de Covid-19 cuya página no contiene la palabra "dengue"; buscando por su código aparece. Un término, un día, recuentos aproximados (de Google). La cobertura en otros términos no se midió; esta nota no dice qué cambió, por qué ni cuándo, y no llama reparado al defecto 2.

> [!NOTE]
> **Orden de los hechos en torno al informe (UTC; registro del autor, no una medición).** El 2026-08-25, a las 20:05, el autor avisó al registro y al Servicio de Información al Ciudadano (SIC) de Fiocruz de los problemas, antes de publicar. A las 22:54:08 entró en vigor el certificado nuevo, que cubre el host `www` (ya registrado en el §5.1 del informe). A las 23:29 la coordinación del registro respondió, agradeciendo el aviso y diciendo que, por precaución, había retirado la búsqueda de Google de la página mientras el equipo técnico investigaba el problema informado. El 2026-09-04 la nueva medición encontró el certificado arreglado y la dirección antigua de búsqueda aún respondiendo; el 2026-12-22 la dirección antigua responde 404 y la página nueva `/busca` halló 17 de los 18 ensayos de `dengue` (nota anterior). **Lo que se puede afirmar:** por declaración del propio registro, la retirada preventiva se hizo a causa del problema informado, y el registro respondió en unas tres horas y media, lo que merece reconocimiento. **Lo que no se puede afirmar:** que el informe causó el certificado nuevo o la página `/busca` de hoy; solo se conoce el orden de las fechas. El mensaje está en poder del autor y no se distribuye en este paquete.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="69.877 bytes, la misma página para los seis términos; 14/17 ensayos de dengue hallados por la búsqueda pública; 11 meses entre los dos puntos medidos; 1 de 3 defectos con reparación conocida (a 2026-09-04)." src="assets/brand/cards-es-light.svg" width="100%">
</picture>

## El informe

- **[Inglés](docs/paper/MANUSCRIPT-en.md)**: versión de referencia.
- **[Portugués](docs/paper/MANUSCRITO-pt-BR.md)**: traducción íntegra, mismo depósito, mismo DOI.

Ambos se depositan juntos; donde divergen, vale el inglés. Están sellados y, en algunos puntos, dicen más de lo que la
evidencia conservada muestra: esta página ofrece una interpretación más restrictiva, y el
[ADR 0003](docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md) enumera las diferencias (en inglés).

![Terminal: la verificación de integridad de la cadena sellada y luego la batería de pruebas](assets/demo/verify-light.gif#gh-light-mode-only)
![Terminal: la verificación de integridad de la cadena sellada y luego la batería de pruebas](assets/demo/verify-dark.gif#gh-dark-mode-only)

## Cómo leer estos números

| Observación | Qué es | Qué no es |
|---|---|---|
| Un cuerpo para seis términos | Seis solicitudes, una fecha, una configuración de cliente; el tamaño, el MD5 y el SHA-256 de cada cuerpo están registrados y son iguales | Una afirmación sobre todo cliente, toda consulta o todo día. Los cuerpos en sí no se conservaron |
| La página es un elemento de Google Custom Search | Leído del HTML archivado y del script del widget (`data/raw/cse.js`) | Evidencia sobre todo lo que hace el servidor: no se conserva ninguna traza de tráfico de red, así que de dónde vienen los resultados mostrados no está establecido |
| Recall 14/17 | Intersección de dos conjuntos de identificadores para **un término**, relativa a lo que devolvió el endpoint de datos | Relevancia. Ninguno de los conjuntos constituye un patrón de referencia validado por evaluadores; dos resultados solo de la búsqueda pública (16 públicos, 14 en común) se informan aparte |
| Por qué faltan 3 ensayos | El manuscrito atribuye dos a fallos de índice y uno a un campo no mostrado | Un mecanismo establecido: no se conservan diagnósticos de índice ni listados de resultados |
| 336 días entre dos capturas | Dos fechas medidas | Duración continua: no se excluyen comportamiento intermitente ni incidentes separados |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img alt="Tamaño de la página de la búsqueda pública por término: 69.877 bytes para los seis términos, mientras la base del registro tiene 17, 1.452, 1, 0, 0 y 0 registros para ellos." src="assets/brand/chart-es-light.svg" width="100%">
</picture>

## Qué aporta

1. **Una pregunta medida con números.** La práctica de los registros se ha estudiado en cuanto a adherencia y
   completitud. Aquí la pregunta es otra: ¿la búsqueda pública del registro devuelve lo que guarda su endpoint de
   datos? La respuesta vale para un registro, dos fechas y un término en el recall.
2. **Un protocolo transferible.** Las mediciones emparejan un término de interés con un **control positivo** y
   comprueban si el cuerpo de la respuesta es **idéntico entre consultas distintas**: dos comprobaciones de bajo coste
   que distinguen una respuesta vacía de una respuesta que ignora la consulta. El enfoque puede aplicarse a otros
   registros; el código publicado apunta a ReBEC.
3. **Un hallazgo hecho para caducar.** Los instrumentos terminan con código distinto de cero cuando las respuestas dejan de
   ser idénticas. Si ReBEC repara la búsqueda, la reparación, y no este informe, pasa a ser el resultado de referencia. El
   defecto 1 ya tiene una reparación registrada.

## De un vistazo

| | |
|---|---|
| Objeto | `ensaiosclinicos.gov.br`: ReBEC, registro primario de la OMS (ICTRP) |
| Medido | 2026-08-25 (en vivo), 2025-09-23 (Internet Archive), 2026-09-04 (estado de la reparación) |
| Rutas | 5: HTML servido, navegador real, DNS/TLS, configuración publicada del widget, archivo de terceros |
| Recall | 14/17 para `dengue`, por conjunto de identificadores, nunca por la estimación de la propia interfaz |
| No se afirma | intención, negligencia, culpa, ni nada sobre los registros del registro |

## Inicio rápido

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

Sin red, sin biblioteca de gráficos, menos de un minuto. `run_all.py` ejecuta los `tests/` del informe; las pruebas de
las imágenes se ejecutan con `python -m pytest assets/brand`.

## Resultados (2026-08-25)

| Término | Búsqueda pública: HTTP | Cuerpo (bytes) | SHA-256 del cuerpo | Registros en el endpoint de datos (de 9.629) |
|---|---|---|---|---|
| `dengue` | 200 | 69.877 | `bbf0281…f47946` | 17 |
| `diabetes` | 200 | 69.877 | `bbf0281…f47946` | 1.452 |
| `prion` | 200 | 69.877 | `bbf0281…f47946` | 1 |
| `Creutzfeldt` | 200 | 69.877 | `bbf0281…f47946` | 0 |
| `Jakob` | 200 | 69.877 | `bbf0281…f47946` | 0 |
| `priônica` | 200 | 69.877 | `bbf0281…f47946` | 0 |

Las tres columnas del cuerpo no varían; la última sí. Ese contraste es el defecto 2. El defecto 1 es la
cadena de cinco eslabones medidos entre el cuadro de búsqueda y la advertencia de seguridad:

![Los cinco eslabones medidos entre el cuadro de búsqueda del registro y una advertencia de seguridad del navegador](output/figures/fig1-defect1-chain.svg)

## Qué se afirma y qué no

**Se afirma.** Tres propiedades observables de un sistema público en fechas declaradas, cada una medida por un
instrumento publicado (la enumeración en el navegador que sustenta el recall se hizo a mano), la mayoría por dos rutas, y subordinadas a una observación: la página de búsqueda pública es un
elemento de búsqueda del lado del cliente que devolvió la misma página para consultas distintas.

**No se afirma.** Ninguna intención, negligencia ni culpa. No que los datos registrados en ReBEC estén incompletos: el
endpoint de datos respondió a toda consulta que se le hizo. No que la búsqueda sea inutilizable: en el host canónico,
en la sesión de navegador medida, funcionó. No que nunca haya funcionado: la fecha de inicio no se estableció. No cómo
llega la gente a los registros de ReBEC: el portal ICTRP de la OMS, que se dice contiene los mismos registros, no se midió. Ni de dónde vienen los
resultados mostrados, ni por qué faltaron tres ensayos. El defecto 1 no se generaliza más allá del Chrome actual, y
cuál de dos mecanismos hace el salto de `http` a `https` queda abierto.

**No se conservó.** Los seis cuerpos de respuesta de agosto (solo tamaños y valores hash), la respuesta bruta de la API
para `dengue` y las exportaciones por ejecución de la enumeración en el navegador (solo los conjuntos consolidados de
identificadores), y las cargas comprimidas originales de Wayback. Véase [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) (en
inglés).

**Congelado.** Las capturas de `data/raw/` y los JSON sellados de `output/` son evidencia, no funciones.

## Integridad

```bash
python scripts/verify_chain.py     # salida 0 = íntegra, salida 1 = cambió un byte sellado
```

```text
artifact_root = f15de0a41060e01b9a90c6588c1dea36ad62fee9606b76535bfd9cb249f0bf2e
```

Una cadena SHA-256 de Merkle por etapa, plegada de izquierda a derecha, sobre código, capturas, resultados sellados,
figuras y los manuscritos. La raíz no depende del entorno, así que cualquier revisor recalcula el mismo valor; las
figuras entran en ella y se regeneran de forma idéntica, byte a byte ([una prueba lo garantiza](tests/test_determinism.py)). La cadena es
pública y puede rehacerse tras un cambio: muestra coherencia con una raíz publicada, no ausencia de alteración desde la
captura.

## Estructura

```text
code/            los instrumentos publicados y el control de calidad
scripts/         cadena de procedencia: construir, verificar, utilidades de hash
tests/           todo número publicado como aserción; determinismo de las figuras
assets/brand/    las imágenes de esta página, dibujadas desde los JSON sellados, y sus 6 pruebas
assets/demo/     las grabaciones de terminal (guiones vhs y GIF)
data/raw/        capturas congeladas: cse.js, contrato de la API, un acierto de la API, cuerpos de Wayback
data/derived/    conjuntos consolidados de identificadores: registros de medición, no rehechos a partir de las capturas
output/          JSON de medición sellados y figures/
docs/paper/      las dos ediciones, la calibración congelada antes de puntuar, la auditoría
docs/evidence/   la sesión de navegador, la línea de tiempo del archivo, el primer enfoque superado
docs/adr/        registros de decisiones de arquitectura
PROVENANCE.json  el sello
```

## Autor

**Carlos Ulisses Flores** — CTO e investigador jefe, Codex Hash Research Laboratory;
candidato a máster en Inteligencia Artificial, American Global Tech University.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational)](http://lattes.cnpq.br/6905246706890561)

Sin financiación. Sin conflictos de intereses. Ninguna relación de ningún tipo con ReBEC, Fiocruz o Google.

## Cita

Cite el **DOI del concepto** [`10.5281/zenodo.22102596`](https://doi.org/10.5281/zenodo.22102596) para referirse al
trabajo como tal, y el **DOI de la versión** de la publicación que realmente leyó para referirse a los bytes exactos;
cada versión tiene el suyo, listado en el registro del concepto (la 1.0.0 es `10.5281/zenodo.22102597`). El
`artifact_root` de arriba cubre los archivos sellados de esa versión.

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

Metadatos legibles por máquina: [`CITATION.cff`](CITATION.cff), [`codemeta.json`](codemeta.json). Cómo contribuir:
[`CONTRIBUTING.md`](CONTRIBUTING.md); conducta: [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md); seguridad:
[`SECURITY.md`](SECURITY.md).

## Licencia

Código Apache-2.0 · artículo, figuras y documentación CC-BY-4.0 · véase [`NOTICE`](NOTICE) para la división y para la
situación de las capturas de terceros redistribuidas como evidencia.
