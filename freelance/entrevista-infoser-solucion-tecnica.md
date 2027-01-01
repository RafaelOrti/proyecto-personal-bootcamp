# Solución técnica propuesta para el proyecto Infoser — para consultar durante la entrevista

Cada apartado responde a una pregunta probable con la solución concreta, paso a paso, con el stack y el porqué. Está escrito para que puedas leerlo y contestarlo.

---

## 1. "¿Qué arquitectura aplicarías?"

### La respuesta corta
"Una arquitectura por capas con un servicio de API en FastAPI, una capa de orquestación con LangGraph que ejecuta pipelines deterministas con puntos de decisión acotados, Azure OpenAI como proveedor de modelos, PostgreSQL con pgvector como almacén único de datos y vectores, una cola para la ingesta asíncrona, y todo desplegado en contenedores sobre ECS Fargate. La fiabilidad se garantiza con capas independientes de verificación y con un conjunto de evaluación que corre en cada cambio."

### El diagrama (descríbelo en este orden)

```
Usuarios / sistemas del cliente
        │  HTTPS
        ▼
[ALB]  ─►  [API FastAPI]  (auth JWT, validación Pydantic, rate limit)
                │
                ├──► [Orquestador LangGraph]  ── flujo de consulta / flujo de edición
                │         │           │
                │         │           ├──► [Azure OpenAI]  chat (GPT-4o / 4.1), embeddings, juez
                │         │           ├──► [Reranker]      cross-encoder (Cohere Rerank o bge-reranker en contenedor)
                │         │           └──► [Verificador]   reglas deterministas + juez LLM
                │         │
                │         └──► [PostgreSQL / Aurora + pgvector]  documentos, trozos, vectores, permisos, registro de llamadas
                │
                └──► [Cola SQS]  ──► [Workers de ingesta (Fargate)]  parseo XML → chunking → embeddings → índice
                                                │
                                          [S3]  XML originales y versiones

Transversal: CloudWatch (logs/métricas/trazas), Secrets Manager, IAM por task, CI/CD GitHub Actions → ECR → ECS
```

### Las capas y qué hace cada una

1. **Capa de entrada.** ALB termina TLS y reparte tráfico. FastAPI expone la API REST: autentica con JWT, valida con Pydantic, aplica rate limiting y permisos, y delega en la orquestación. No contiene lógica de negocio.
2. **Capa de orquestación.** LangGraph ejecuta dos grafos: el de consulta (pregunta → respuesta con fuentes) y el de edición (especificación → propuesta de cambio revisada). Cada nodo es una función tipada; el estado se persiste con un checkpointer en Postgres para poder pausar (revisión humana) y reanudar.
3. **Capa de modelos.** Azure OpenAI en región europea: un deployment de modelo grande (GPT-4o o 4.1) para redactar, un deployment de modelo pequeño (4o-mini) para clasificar, extraer y juzgar, y un deployment de embeddings (text-embedding-3-large). Detrás de una interfaz propia para poder cambiar de modelo sin tocar los grafos.
4. **Capa de recuperación.** pgvector dentro de PostgreSQL: búsqueda vectorial con índice HNSW, búsqueda léxica con el full-text search de Postgres (BM25 aproximado), filtros por metadatos con SQL, y un reranker cross-encoder como segunda pasada.
5. **Capa de datos.** PostgreSQL (Aurora en producción): tablas de documentos, trozos, permisos, ediciones, y el registro de cada llamada al modelo. S3 para los XML originales y sus versiones.
6. **Capa de ingesta.** Asíncrona: la API encola, los workers en Fargate parsean, trocean, generan embeddings e indexan. Idempotente y por lotes.
7. **Capa transversal.** Observabilidad (logs estructurados, métricas, trazas), secretos, permisos mínimos, CI/CD con el conjunto de evaluación como puerta de despliegue.

### Por qué así y no de otra forma (te lo preguntarán)
- **¿Por qué pgvector y no FAISS?** Un solo sistema de datos: los filtros por permisos, modelo de coche y versión son SQL normal, tengo transacciones y backups, y para el volumen esperado (cientos de miles a pocos millones de trozos) el rendimiento sobra. FAISS lo reservaría si el volumen superara las decenas de millones y la búsqueda fuera el cuello de botella. La oferta menciona FAISS: di que lo conoces y que la decisión la tomaría con el volumen real delante.
- **¿Por qué LangGraph y no un agente libre?** Porque el flujo se conoce: buscar, generar, verificar. Un grafo determinista con aristas condicionales para reintentos es más barato, predecible y testeable. El LLM decide dentro de nodos acotados, no el flujo.
- **¿Por qué Azure OpenAI?** Residencia de datos europea, contratos de cumplimiento, datos no usados para entrenar, y es lo que pide el cliente. Dos tamaños de modelo para controlar coste.
- **¿Por qué Fargate y no Kubernetes?** Equipo pequeño, sin operar máquinas, escalado automático, integración nativa con el resto de AWS. EKS solo si el cliente ya lo tiene o exige portabilidad.
- **¿Por qué una cola para la ingesta?** Miles de documentos no se procesan dentro de una petición HTTP; la cola desacopla, permite reintentos y escalar workers por tamaño de cola.

---

## 2. "¿Qué stack usarías?"

| Capa | Tecnología | Por qué |
|---|---|---|
| Lenguaje | Python 3.12 | Ecosistema de IA, tipado moderno, rendimiento async |
| API | FastAPI + Pydantic v2 + uvicorn | Async nativo, validación y OpenAPI automáticos, tipado |
| Orquestación | LangGraph (+ LangChain para conectores) | Grafo de estado, aristas condicionales, checkpoints, human-in-the-loop |
| Modelos | Azure OpenAI: GPT-4o/4.1 (redacción), GPT-4o-mini (clasificar, extraer, juzgar), text-embedding-3-large | Cumplimiento, dos tamaños para coste, structured outputs |
| Reranker | Cohere Rerank (API) o bge-reranker-v2 en contenedor propio | Segunda pasada precisa sobre 30 candidatos |
| Base de datos | PostgreSQL 16 / Aurora PostgreSQL + pgvector | Datos, vectores, permisos y registro en un solo sistema |
| ORM | SQLAlchemy 2.x async + asyncpg + Alembic | Tipado, async, migraciones |
| XML | lxml (XPath, XSD, iterparse), defusedxml | Rendimiento, validación, seguridad XXE |
| Datos tabulares | pandas / polars, pandera | Procesado y validación de datasets de ingeniería |
| Cola | AWS SQS (+ workers Python) | Ingesta asíncrona, reintentos, escalado por cola |
| Almacenamiento | S3 | XML originales versionados |
| Contenedores | Docker multi-stage, ECS Fargate, ALB, ECR | Sin gestionar servidores |
| Secretos | AWS Secrets Manager | Claves de Azure y BD fuera del código |
| Observabilidad | CloudWatch + OpenTelemetry, logs JSON | Trazas de una petición a través de API, LLM y BD |
| Evaluación | RAGAS o DeepEval + dataset propio + pytest | Métricas de retrieval y fidelidad en CI |
| Tests | pytest, pytest-asyncio, httpx, testcontainers, respx | Unitarios, integración con Postgres real, mocks del LLM |
| Calidad | ruff, mypy/pyright, pre-commit | Lint, tipos, consistencia |
| CI/CD | GitHub Actions → ECR → ECS (rolling / canary) | Despliegue reproducible con el dataset como puerta |

---

## 3. "¿Cómo evitarías las alucinaciones?" — todos los pasos

### La respuesta corta
"Con cinco capas independientes: una recuperación de calidad para que el dato correcto esté delante del modelo; grounding para que solo responda desde ese contexto; provenance obligatoria y verificada en código; un verificador con reglas deterministas y un juez; y una evaluación continua que mide cuánto se escapa. Asumo que el modelo fallará y diseño para contenerlo."

### Paso a paso

**Paso 1. Recuperación de calidad (la prevención más eficaz).**
La mayoría de las alucinaciones en RAG ocurren porque el dato correcto no estaba en el contexto y el modelo rellenó el hueco. Así que:
- Chunking por estructura del XML (sección, subsección, párrafo), con título y ruta como prefijo del texto, y tablas convertidas a texto legible. Trozos de 300 a 600 tokens con solapamiento de 50.
- Búsqueda híbrida: vectorial (pgvector, HNSW, coseno) + léxica (tsvector de Postgres) fusionadas con RRF. Los códigos de pieza y números los encuentra la léxica.
- Filtros por metadatos antes de buscar: modelo, versión vigente, permisos del usuario.
- Top 30 candidatos → reranker cross-encoder → top 5 al prompt.
- Métrica: recall@5 sobre el dataset. Objetivo inicial > 0,9.

**Paso 2. Grounding en el prompt.**
- Prompt de sistema: "Responde únicamente con la información de los fragmentos proporcionados. Si la respuesta no está en ellos, responde con not_found=true. No uses conocimiento externo. Cita el identificador del fragmento en cada afirmación."
- Cada fragmento va delimitado y con identificador: `<fragment id="T1" doc="M-4471" section="4.2" version="2024-03">…</fragment>`.
- Temperatura 0. `seed` fijo en evaluación.
- Pregunta del usuario claramente separada y marcada como dato, no como instrucción (mitiga prompt injection).

**Paso 3. Provenance obligatoria con structured outputs.**
- Schema Pydantic de salida:
```python
class Claim(BaseModel):
    text: str
    fragment_ids: list[str]          # obligatorio, mínimo 1
class Answer(BaseModel):
    not_found: bool
    claims: list[Claim]
```
- Se pide con structured outputs (JSON Schema estricto), así que la salida siempre tiene esa forma.
- En código, después de recibir: cada `fragment_id` debe existir en los fragmentos enviados; si no, la respuesta se rechaza y se reintenta una vez con el error explicado. La referencia completa (documento, sección, versión) se resuelve desde la base de datos, nunca desde el texto del modelo.

**Paso 4. Verificación independiente.**
- **Reglas deterministas (siempre, sin coste):** extraer con regex de cada afirmación números, unidades y códigos de pieza; comprobar que aparecen literalmente en los fragmentos citados. Cualquier número que no esté en la fuente → afirmación rechazada.
- **Juez LLM (modelo pequeño, temperatura 0):** para cada afirmación, prompt "¿Está la afirmación completamente soportada por el fragmento? supported: true/false, reason". Se ejecuta en paralelo con `asyncio.gather`.
- **Política de fallo:** si alguna afirmación no está soportada: primer intento, regenerar pasando el motivo; segundo fallo, eliminar la afirmación y entregar el resto con aviso; si no queda nada, devolver not_found. Todo queda registrado.

**Paso 5. Evaluación continua.**
- Dataset de 100-200 preguntas con respuesta y fragmento correctos, validado por expertos del cliente; crece con cada fallo real de producción.
- Métricas: recall@5 (retrieval), faithfulness (juez sobre el dataset), answer correctness (comparación con la respuesta esperada), tasa de not_found correcta.
- Corre en CI con cada cambio de prompt, chunking, modelo o reranker. Umbral: si faithfulness baja de 0,95 o recall de 0,9, el cambio no se despliega.
- En producción: muestreo del 5% de respuestas para revisión humana semanal, alertas si cae la fidelidad.

**Paso 6. Permitir "no sé" y mostrarlo bien.**
- `not_found=true` se devuelve como respuesta legítima al usuario ("no aparece en la documentación disponible"), con los fragmentos más cercanos por si quiere buscar. Un sistema que puede decir que no sabe alucina mucho menos.

---

## 4. "¿Cómo diseñarías la ingesta de los documentos XML?" — todos los pasos

1. **Recepción.** `POST /v1/documents` recibe el XML (o una referencia a S3). Calcula hash del contenido; si ya existe con la misma versión, devuelve el registro existente (idempotencia). Guarda el original en S3 con versión. Encola un mensaje en SQS. Responde 202 con `task_id`.
2. **Validación.** El worker valida el XML contra su XSD. Si falla, marca el documento como rechazado con el error y avisa; nunca indexa un documento inválido. Parser con entidades externas desactivadas (XXE).
3. **Parseo.** lxml con namespaces declarados; `iterparse` si el fichero supera unos cientos de MB. Se extraen metadatos del documento: identificador, título, modelo/familia, versión, fecha, idioma.
4. **Chunking por estructura.** Recorrer la jerarquía: cada sección/subsección genera trozos por párrafo o grupo de párrafos hasta 300-600 tokens, con la ruta ("Cap 4 > 4.2 Par de apriete") como prefijo. Tablas: una fila por trozo o tabla completa en Markdown si es pequeña. Avisos de seguridad: nunca separados de su párrafo. Solapamiento de 50 tokens entre trozos consecutivos.
5. **Enriquecimiento.** Extraer con regex códigos de pieza y magnitudes de cada trozo y guardarlos como metadatos (permite filtrado exacto). Opcional: un modelo pequeño genera un resumen de una línea por sección para mejorar el retrieval.
6. **Embeddings.** Por lotes de 100 trozos, text-embedding-3-large, con semáforo para la cuota. Reintentos con backoff.
7. **Persistencia.** Upsert en `chunks` (id determinista = hash de documento+versión+ruta+posición) con texto, metadatos, embedding, tsvector para la búsqueda léxica. Todo en una transacción por documento.
8. **Vigencia.** Al indexar una versión nueva, la anterior se marca como no vigente pero no se borra (auditoría). El retrieval filtra por vigente salvo que se pida una versión concreta.
9. **Estado y observabilidad.** `GET /v1/tasks/{id}` devuelve estado, trozos generados, errores. Métricas de tiempo por documento y coste de embeddings.
10. **Escalado.** Workers en Fargate con autoescalado por profundidad de cola. Procesar mil documentos es cuestión de más workers, no de más código.

---

## 5. "¿Cómo funcionaría una consulta de principio a fin?" — todos los pasos

1. `POST /v1/queries` con la pregunta. FastAPI valida, autentica, extrae permisos del usuario, registra la petición con un id de traza.
2. Nodo **clasificar** (modelo pequeño): tipo de pregunta (dato concreto, procedimiento, comparación) y extracción de entidades (códigos, modelo de coche). Sirve para filtros y para elegir el prompt.
3. Nodo **recuperar**: embedding de la pregunta; consulta SQL a pgvector con filtros (permisos, modelo, vigente) → 30 candidatos vectoriales; consulta léxica con los códigos extraídos → candidatos léxicos; fusión RRF.
4. Nodo **rerankear**: cross-encoder puntúa pregunta+candidato; top 5.
5. Nodo **generar** (modelo grande, temperatura 0, structured output `Answer`): prompt de sistema con grounding, fragmentos con identificadores, pregunta.
6. Nodo **verificar**: existencia de ids citados; reglas deterministas de números y códigos; juez LLM por afirmación en paralelo.
7. Arista condicional: si todo soportado → **entregar**; si falla y intentos < 2 → volver a **generar** con el motivo; si falla de nuevo → recortar afirmaciones no soportadas o `not_found`.
8. Nodo **entregar**: resolver referencias completas desde BD, componer la respuesta con citas, guardar en `queries` (prompt, fragmentos, respuesta, verificación, tokens, coste, latencia, versión de prompt y modelo). Streaming al cliente si la interfaz lo admite.
9. Latencia objetivo: menos de 4 segundos al primer token, menos de 8 al total. Coste objetivo: pocos céntimos por consulta gracias al modelo pequeño en clasificar y juzgar.

---

## 6. "¿Cómo harías la edición asistida de manuales?" — todos los pasos

1. **Entrada.** Una especificación nueva o un cambio (texto, tabla o XML) y el alcance (familia de documentos afectada).
2. **Discovery.** Búsqueda híbrida de las secciones que mencionan la pieza o parámetro afectado, con filtros por familia y vigencia. Lista de candidatos con puntuación.
3. **Matching.** Para cada candidato, un modelo pequeño con structured output decide si la sección corresponde al cambio y por qué (`matches: bool, reason, confidence`). Umbral de confianza; lo dudoso va a revisión.
4. **Editing.** Modelo grande recibe la sección original (XML), la especificación nueva y las reglas de estilo/terminología; devuelve la sección editada en XML dentro de un structured output, más un resumen del cambio.
5. **Validación determinista.** La sección editada se valida contra el XSD; se comprueba que todos los números y códigos nuevos están en la especificación y que no ha desaparecido ningún elemento `warning`; se calcula el diff.
6. **Checkpoint y revisión humana.** El grafo se pausa (interrupción de LangGraph, estado en Postgres). El experto ve original, propuesta y diff en una interfaz, y aprueba, corrige o rechaza.
7. **Aplicación.** Si aprueba, se genera la versión nueva del documento, se guarda en S3 y se reindexa (flujo de ingesta). Si corrige, su corrección se guarda como caso de evaluación. Si rechaza, se registra el motivo.
8. **Evaluación.** Tasa de aceptación sin cambios, tasa de corrección, tasa de rechazo, por tipo de documento. Cuando la aceptación sin cambios supera un umbral acordado (por ejemplo 95% durante tres meses) en una familia de documentos, se puede plantear reducir la revisión a muestreo.

---

## 7. "¿Cómo garantizarías seguridad y confidencialidad?"

- Autenticación JWT (o integración con el IdP del cliente vía OIDC); autorización por roles y por documento: cada trozo lleva `acl` en metadatos y el retrieval filtra con SQL antes de generar.
- Azure OpenAI en región de la UE, datos no usados para entrenar, sin retención de prompts si el contrato lo permite.
- Secretos en Secrets Manager; roles IAM por task con permisos mínimos; subredes privadas; solo el ALB expuesto.
- Prompt injection: fragmentos marcados como datos; el modelo no dispara acciones; salidas validadas por schema y verificador.
- XML: entidades externas desactivadas, límite de tamaño, validación XSD.
- Registro de accesos y de cada llamada al modelo para auditoría.

---

## 8. "¿Cómo controlarías el coste?"

- Routing de modelos: pequeño para clasificar, extraer, juzgar y matching; grande solo para redactar.
- Contexto ajustado: 5 fragmentos bien rerankeados en vez de 15 mediocres.
- Caché: embeddings de preguntas frecuentes; caché de prompt de sistema (prompt caching del proveedor).
- `max_tokens` acotado; salidas por campos, no párrafos.
- Coste por petición registrado en BD; panel y alertas de presupuesto; revisión semanal de los pasos más caros.
- Estimación orientativa: una consulta con clasificación (mini), generación (4o, ~3k tokens de entrada, 300 de salida) y juez (mini) queda en pocos céntimos.

---

## 9. "¿Cómo lo testearías?"

- **Unitarios (muchos):** chunking (respeta secciones, no corta tablas), parser XML (namespaces, XSD, XXE), extracción de códigos, reglas de verificación, construcción de prompts, fusión RRF.
- **Integración:** API + Postgres real en Docker (testcontainers), transacción con rollback por test; retrieval sobre un corpus de prueba de 50 documentos.
- **LLM mockeado:** cliente de Azure sustituido por respuestas grabadas; tests de contrato que validan el schema `Answer`.
- **Evaluación (aparte, nightly):** dataset de referencia contra el sistema real; métricas con umbral.
- **Carga:** k6 o Locust sobre `POST /queries` para validar latencia y concurrencia frente a las cuotas de Azure.
- CI: ruff, mypy, unitarios e integración en cada PR; evaluación en nightly y antes de desplegar cambios de prompt o modelo.

---

## 10. "¿Cómo lo desplegarías y operarías?"

- Imágenes Docker multi-stage (API y workers), ECR, ECS Fargate con dos servicios: API (tras ALB, autoescalado por CPU/latencia) y workers (autoescalado por profundidad de SQS).
- Aurora PostgreSQL con pgvector, réplica de lectura si crece la consulta; backups automáticos; Alembic en el arranque controlado.
- Entornos: dev, staging (con el dataset de evaluación), producción. Despliegue rolling; canary para cambios de prompt o modelo, con métricas comparadas antes de completar.
- Observabilidad: logs JSON con id de traza; métricas de latencia por nodo, tokens, coste, tasa de not_found, tasa de verificación fallida; trazas OpenTelemetry; alarmas.
- Runbooks: qué hacer si Azure devuelve 429 sostenido (bajar concurrencia, segundo deployment), si la fidelidad cae, si la cola crece.

---

## 11. "¿Cómo escalarías a millones de documentos o a más idiomas?"

- Ingesta: más workers por cola; particionar por familia de documentos; procesar por lotes nocturnos.
- Índice: HNSW en pgvector hasta pocos millones; particionado por familia; si supera decenas de millones, evaluar FAISS/IVF-PQ o un servicio vectorial dedicado, con el dataset como árbitro.
- Consulta: réplicas de lectura, caché de preguntas frecuentes, streaming.
- Idiomas: embeddings multilingües (text-embedding-3-large lo es) o traducir la pregunta al idioma del corpus; evaluar por idioma.

---

## 12. Plan de entrega (para "¿cómo lo organizarías en el tiempo?")

| Fase | Semanas | Entrega | Criterio de salida |
|---|---|---|---|
| 0. Descubrimiento | 1-2 | Usuarios entrevistados, corpus analizado, dataset v1 (50 preguntas), prototipo sobre 20 documentos | Hipótesis validada con expertos |
| 1. Fundamentos | 3-6 | Ingesta asíncrona, pgvector, API de consulta con fuentes, registro de llamadas, CI con dataset | recall@5 > 0,85, faithfulness > 0,9 en dataset |
| 2. Calidad | 7-10 | Híbrida + reranker, verificador completo, control de coste, monitorización, piloto con usuarios reales | faithfulness > 0,95, latencia < 8 s, adopción en piloto |
| 3. Edición asistida | 11-16 | Discovery, matching, edición, validación XSD, revisión humana con checkpoint | tasa de aceptación medida, cero ediciones sin revisión |
| 4. Escala y operación | 17+ | Más familias, multilingüe si aplica, runbooks, automatización gradual | métricas estables tres meses |

---

## Frases para cerrar cualquier respuesta técnica
- "Y esto lo mediría con el dataset de evaluación antes de darlo por bueno."
- "Lo pondría detrás de una interfaz para poder cambiarlo con datos, no por opinión."
- "Asumo que el modelo va a fallar y diseño para detectarlo y contenerlo."
- EN: "And I'd validate that against the evaluation set before considering it done." / "I assume the model will fail and I design to detect and contain it."

---

## 13. LangSmith (y alternativas): la herramienta para ver y medir lo que hace el sistema

**Qué es.** LangSmith es la plataforma de LangChain para tres cosas: **trazas** (ver cada paso de cada petición: qué prompt se envió, qué fragmentos se recuperaron, qué devolvió el modelo, cuánto tardó y cuánto costó), **datasets y evaluación** (guardar conjuntos de preguntas con su respuesta esperada y ejecutar el sistema contra ellos midiendo métricas, incluso con un LLM como juez) y **monitorización** (paneles de latencia, coste, errores y feedback de usuarios en producción). Se integra con LangGraph y LangChain con una variable de entorno; cada ejecución del grafo aparece como un árbol de nodos.

**Para qué lo usarías aquí.**
- Depurar: cuando un ingeniero dice "me dio un dato mal", abres la traza y ves exactamente qué fragmentos se recuperaron y qué generó el modelo.
- Evaluar: el dataset de referencia vive ahí; cada cambio de prompt o modelo se ejecuta contra él y comparas versiones lado a lado (faithfulness, corrección, recall).
- Producción: muestreo de trazas para revisión humana, anotación de respuestas buenas y malas, y esas anotaciones pasan al dataset.
- Prompts: versionado de prompts y pruebas A/B.

**Alternativas** que conviene nombrar: **Langfuse** (open source, se puede desplegar en la propia infraestructura del cliente, importante si no quieren que las trazas salgan fuera), **Arize Phoenix** (open source, centrado en evaluación), **Azure AI Foundry evaluations** (si quieren quedarse en el ecosistema de Azure), y **RAGAS / DeepEval** como librerías de métricas que se ejecutan en pytest y se pueden combinar con cualquiera de las anteriores.

**Cómo lo dirías.** "Para trazabilidad y evaluación usaría LangSmith, o Langfuse autoalojado si el cliente no quiere que las trazas salgan de su infraestructura. Ahí vive el dataset de referencia, se comparan versiones de prompts y se revisan trazas de producción. Además, RAGAS en pytest para que las métricas bloqueen el despliegue en CI." Y en inglés: "For tracing and evaluation I'd use LangSmith, or self-hosted Langfuse if traces can't leave the client's infrastructure."

**Matiz importante.** LangSmith no sustituye el registro propio en Postgres: el registro propio es el sistema de auditoría del cliente y debe vivir en su base de datos; LangSmith es la herramienta de trabajo del equipo. Las dos cosas.

---

## 14. Para tontos: qué necesita el cliente en este proyecto y cómo funcionan los tres flujos

### Qué problema tiene el cliente
Imagina un fabricante de coches con miles de manuales técnicos: cómo se monta cada pieza, con qué fuerza se aprieta cada tornillo, qué avisos de seguridad hay. Están en ficheros XML, un formato de documento estructurado, y cambian constantemente porque las piezas cambian. Hoy, un ingeniero que necesita un dato lo busca a mano entre miles de páginas, y cuando cambia una pieza alguien tiene que encontrar y actualizar a mano todas las secciones afectadas. Es lento, caro y se cometen errores.

### Qué quieren
Tres cosas, en orden de dificultad:
1. **Preguntar y obtener la respuesta con su fuente.** "¿Con qué par se aprieta el tornillo X del modelo Y?" y recibir "25 Nm, según el manual M-4471, sección 4.2, versión de marzo de 2024", en segundos. Con la página exacta, para poder comprobarlo.
2. **Que el sistema nunca se invente nada.** En automoción un dato inventado puede causar un accidente. Si la respuesta no está en los documentos, el sistema tiene que decir "no está", no improvisar.
3. **Que ayude a actualizar los manuales cuando algo cambia.** Cuando llega una especificación nueva, que encuentre las secciones afectadas, proponga el texto actualizado y un experto solo tenga que aprobar o corregir.

### Flujo 1, la ingesta: meter los documentos en el sistema
Es como preparar una biblioteca para poder buscar en ella.
1. Llega un manual en XML. Se comprueba que está bien formado (como pasar el corrector) y se guarda el original con su número de versión.
2. Se corta en trozos con sentido: por secciones y párrafos, nunca por la mitad de una tabla o de un aviso. A cada trozo se le apunta de qué manual, sección y versión es, y qué códigos de pieza y cifras contiene.
3. Cada trozo se convierte en una "huella de significado" (el embedding): una lista de números que representa de qué habla. Trozos que hablan de lo mismo tienen huellas parecidas.
4. Todo se guarda en una base de datos que sabe buscar tanto por palabra exacta como por significado.
5. Cuando llega una versión nueva del manual, la anterior se marca como antigua pero no se borra, para poder auditar.
Esto se hace en segundo plano, por lotes, y se puede relanzar sin duplicar nada.

### Flujo 2, la consulta: preguntar y obtener respuesta con fuentes
Es como un bibliotecario experto que busca la página y te la lee, sin añadir nada de su cosecha.
1. El ingeniero escribe la pregunta.
2. El sistema entiende qué tipo de pregunta es y saca los códigos o el modelo de coche que menciona.
3. Busca en la biblioteca los trozos que mejor encajan, combinando búsqueda por significado y por palabra exacta, y solo entre los documentos que ese usuario puede ver.
4. Un segundo filtro más fino ordena los candidatos y se queda con los cinco mejores.
5. Esos cinco trozos se le dan al modelo de lenguaje con una instrucción estricta: "responde solo con esto, cita de dónde sacas cada cosa, y si no está, dilo".
6. El modelo devuelve la respuesta en un formato fijo: cada afirmación con el trozo del que sale.
7. Antes de enseñarla, el sistema la revisa: comprueba que los trozos citados existen de verdad, que cada número de la respuesta aparece en ellos, y un segundo modelo comprueba frase a frase que está respaldada. Si algo falla, se rehace o se quita.
8. Se entrega la respuesta con sus fuentes y se guarda todo lo ocurrido, para poder revisarlo después.

### Flujo 3, la edición asistida: actualizar manuales cuando cambia algo
Es como un ayudante que redacta el borrador y un experto que lo firma.
1. Llega el cambio: por ejemplo, una pieza nueva con otro par de apriete.
2. El sistema encuentra todas las secciones de todos los manuales que hablan de esa pieza.
3. Para cada una, decide si de verdad le afecta el cambio o solo la menciona de pasada. Lo dudoso se marca para que lo mire una persona.
4. Redacta la sección actualizada respetando el formato y la terminología del manual, y muestra qué ha cambiado.
5. Comprueba automáticamente que el resultado sigue siendo un XML válido, que los números nuevos vienen de la especificación y que no ha desaparecido ningún aviso de seguridad.
6. Se detiene y espera: un experto ve el original, la propuesta y las diferencias, y aprueba, corrige o rechaza. Nada se publica sin esa firma.
7. Si aprueba, se crea la versión nueva del manual y se vuelve a meter en la biblioteca. Si corrige, su corrección se guarda para que el sistema aprenda qué hace mal.

### Qué necesitan alrededor para que funcione en serio
- **Un examen de referencia:** cien o doscientas preguntas con su respuesta correcta, hechas con los expertos, para poder medir si el sistema acierta y si cada cambio lo mejora o lo empeora.
- **Trazabilidad:** poder reconstruir cualquier respuesta pasada: qué se preguntó, qué se buscó, qué se respondió, con qué versión de todo.
- **Control de coste:** cada pregunta al modelo cuesta dinero; usar el modelo grande solo donde hace falta y medir el gasto por consulta.
- **Seguridad:** que cada usuario solo vea los documentos que le corresponden, y que los datos no salgan de Europa.
- **Revisión humana donde importa:** al principio en todo lo que modifique documentos; con el tiempo, solo por muestreo si las métricas lo permiten.
- **Empezar pequeño:** una familia de documentos, veinte manuales, usuarios reales desde la segunda semana, y crecer con datos en la mano.

### La frase para explicárselo a cualquiera
"Es un buscador que responde preguntas sobre miles de manuales técnicos citando la página exacta, que nunca se inventa nada porque cada respuesta se comprueba antes de mostrarse, y que cuando cambia una pieza propone las actualizaciones de los manuales para que un experto solo tenga que aprobarlas."

---

## 15. Qué habría que montar: la lista completa de piezas

Si te preguntan "¿y qué necesitaríamos montar para esto?", esta es la lista. Agrupada en lo que hay que contratar, lo que hay que provisionar, lo que hay que programar, lo que hay que pedir al cliente y quién hace falta.

### A. Cuentas y servicios externos (contratar / dar de alta)
1. **Suscripción de Azure** con acceso a Azure OpenAI en una región de la UE (Suecia Central o Francia Central suelen tener los modelos antes). Tres deployments: modelo grande (GPT-4o o 4.1), modelo pequeño (GPT-4o-mini) y embeddings (text-embedding-3-large). Solicitar cuota de tokens por minuto suficiente.
2. **Cuenta de AWS** (o la del cliente) con una organización y al menos tres entornos: desarrollo, staging, producción.
3. **Reranker:** cuenta de Cohere (Rerank) o, si no quieren datos fuera, ninguna cuenta y se despliega bge-reranker en un contenedor propio.
4. **LangSmith** (cuenta de equipo) o **Langfuse** autoalojado en la propia AWS del cliente.
5. **GitHub** (o el que use el cliente) para repositorios y CI.

### B. Infraestructura a provisionar (con Terraform, todo como código)
1. **Red:** VPC, subredes públicas (solo el balanceador) y privadas (servicios y base de datos), NAT, security groups.
2. **Base de datos:** Aurora PostgreSQL (Serverless v2 para empezar) con la extensión pgvector activada; en desarrollo, un Postgres en contenedor.
3. **Almacenamiento:** bucket S3 para los XML originales, con versionado activado y cifrado.
4. **Cola:** SQS para la ingesta, con cola de errores (dead-letter queue).
5. **Contenedores:** ECR para las imágenes; cluster ECS con dos servicios Fargate: API (detrás de un ALB con certificado TLS) y workers de ingesta (autoescalado por profundidad de cola).
6. **Secretos e identidad:** Secrets Manager para las claves de Azure, Cohere y BD; roles IAM por servicio con permisos mínimos.
7. **Observabilidad:** CloudWatch para logs, métricas y alarmas; OpenTelemetry para trazas.
8. **CI/CD:** pipeline en GitHub Actions: lint, tipos, tests, evaluación, build, push a ECR, despliegue a staging, y a producción con aprobación.

### C. Software a programar (los módulos del repositorio)
1. **Servicio de API** (FastAPI): endpoints de documentos, tareas, consultas, ediciones y aprobaciones; autenticación JWT u OIDC con el proveedor de identidad del cliente; permisos por documento; rate limiting; manejo de errores; documentación OpenAPI.
2. **Módulo de ingesta:** validación XSD, parser XML con lxml y namespaces, chunking por estructura, extracción de códigos y magnitudes, cliente de embeddings por lotes, persistencia con upsert idempotente, gestión de versiones y vigencia.
3. **Módulo de recuperación:** consulta vectorial con pgvector, consulta léxica con tsvector, fusión RRF, filtros por metadatos y permisos, cliente del reranker.
4. **Grafo de consulta** (LangGraph): nodos clasificar, recuperar, rerankear, generar, verificar, entregar; aristas condicionales de reintento; checkpointer en Postgres.
5. **Grafo de edición** (LangGraph): nodos discovery, matching, editar, validar, esperar aprobación (interrupción), aplicar; integración con el flujo de ingesta para la versión nueva.
6. **Capa de modelos:** interfaz propia sobre Azure OpenAI con structured outputs, routing entre modelo grande y pequeño, semáforo de concurrencia, reintentos con backoff, contabilidad de tokens y coste por llamada.
7. **Verificador:** reglas deterministas (números, unidades, códigos presentes en fuentes; ids de fragmento existentes), juez LLM por afirmación, política de fallo.
8. **Prompts versionados:** ficheros de prompt en el repositorio con versión, plantillas y tests.
9. **Registro y observabilidad:** tabla de llamadas al modelo, logs estructurados con id de traza, métricas por nodo, integración con LangSmith o Langfuse.
10. **Módulo de evaluación:** carga del dataset de referencia, ejecución del sistema contra él, métricas (recall@k, faithfulness, corrección, not_found), umbrales que bloquean el despliegue en CI, informe comparativo entre versiones.
11. **Tests:** unitarios, integración con Postgres real, mocks del LLM con respuestas grabadas, pruebas de carga.
12. **Interfaz de revisión** para los expertos: ver original, propuesta y diff, y aprobar, corregir o rechazar. Puede ser una web sencilla (React) o integrarse en una herramienta que el cliente ya tenga; sin ella, la edición asistida no se puede operar.
13. **Interfaz de consulta** para los ingenieros, si el cliente no tiene ya una: un buscador web simple con la respuesta y las fuentes enlazadas, o integración en su portal/Teams.
14. **Scripts de operación:** reindexado completo, migraciones con Alembic, carga masiva inicial, rotación de versiones.

### D. Lo que hay que pedir al cliente
1. **El corpus real:** una muestra representativa de XML de cada familia de documentos, con sus XSD, y el volumen total estimado.
2. **Los expertos de dominio:** al menos una persona con una hora fija a la semana para construir y validar el dataset de referencia y revisar ediciones.
3. **Preguntas reales:** ejemplos de lo que los ingenieros preguntan hoy y cómo lo resuelven.
4. **Reglas de negocio:** terminología oficial, qué elementos nunca pueden cambiar (avisos de seguridad), quién aprueba qué.
5. **Requisitos de seguridad y cumplimiento:** dónde pueden vivir los datos, quién puede ver qué, proveedor de identidad, política de retención.
6. **Criterio de éxito acordado:** métricas técnicas, de uso y de negocio, con umbrales.
7. **Accesos:** cuentas de nube, repositorio, proveedor de identidad, herramientas donde integrar.

### E. Equipo mínimo
- **Un backend/IA engineer senior** (este puesto): arquitectura, grafos, verificador, evaluación.
- **Un backend engineer:** ingesta, API, base de datos, tests.
- **Un perfil DevOps o platform** a tiempo parcial: Terraform, ECS, CI/CD, observabilidad.
- **Un frontend** a tiempo parcial para las interfaces de revisión y consulta.
- **Un experto de dominio del cliente** a tiempo parcial: dataset, revisión, terminología.
- **Un responsable de producto o de proyecto** que priorice y hable con el cliente.
Con tres o cuatro personas técnicas se monta la fase 1 y 2 en unas diez semanas.

### F. Orden en que se monta (resumen)
1. Cuentas, red, base de datos, repositorio y CI vacía: primera semana, en paralelo al descubrimiento.
2. Ingesta mínima y API de consulta con veinte documentos: semana dos, el prototipo.
3. Dataset de referencia y módulo de evaluación en CI: semana dos y tres.
4. Recuperación completa, grafo de consulta, verificador, registro: semanas tres a seis.
5. Reranker, híbrida, coste, monitorización, piloto con usuarios: semanas siete a diez.
6. Grafo de edición e interfaz de revisión: semanas once a dieciséis.
7. Escala, runbooks, automatización gradual: desde la semana diecisiete.

### Cómo resumirlo en una frase
"Hay que montar cuatro cosas: la infraestructura en AWS con la base de datos, la cola y los contenedores; el acceso a los modelos en Azure; el software, que son la API, la ingesta, los dos grafos, el verificador y la evaluación; y, con el cliente, el dataset de referencia y la interfaz de revisión para los expertos. Y empezar por lo mínimo de cada una en las dos primeras semanas."
EN: "Four things: the AWS infrastructure with database, queue and containers; access to the models on Azure; the software, meaning the API, ingestion, the two graphs, the verifier and the evaluation; and, together with the client, the reference dataset and the review interface for experts. Starting with the minimum of each in the first two weeks."

---

## 16. "¿Cómo gestionarías grandes cantidades de datos?"

### La respuesta corta
"Separando tres problemas: meter los datos, que se hace en segundo plano, por lotes y en paralelo, con procesos que se pueden relanzar sin duplicar; guardarlos, con el índice vectorial adecuado al volumen y particionado por familia de documentos; y buscar en ellos, filtrando primero por metadatos para no buscar nunca en todo el corpus. Y midiendo coste y latencia desde el principio, porque a escala son los que mandan."

### Primero, poner números al problema
Antes de diseñar hay que estimar. Ejemplo orientativo para que se vea el razonamiento:
- 50.000 manuales × 150 páginas × ~400 palabras = 3.000 millones de palabras, unos 4.000 millones de tokens.
- Troceado en fragmentos de ~400 tokens → unos 10 millones de fragmentos.
- Cada embedding de 3.072 dimensiones (text-embedding-3-large) ocupa ~12 KB → unos 120 GB de vectores; con la versión de 1.536 dimensiones o cuantizado, la mitad o menos.
- Coste de embeddings: 4.000 millones de tokens a ~0,13 $ por millón ≈ 500 $ una sola vez. Barato: el coste no está en indexar sino en consultar.
- Con 10 millones de fragmentos, pgvector con HNSW sigue funcionando bien; por encima de 50 a 100 millones, habría que plantearse FAISS con IVF-PQ o un servicio vectorial dedicado.
La conclusión típica: "grandes cantidades" en documentación técnica suele significar millones de fragmentos, no miles de millones, y eso se gestiona con Postgres bien diseñado y una ingesta bien hecha.

### 1. Meter los datos: ingesta a escala
- **Nunca en la petición HTTP.** La API solo registra y encola. Los workers procesan en segundo plano.
- **Paralelismo por documento.** Cada mensaje de la cola es un documento; N workers en Fargate procesan N documentos a la vez; el autoescalado sube workers cuando la cola crece y los baja cuando se vacía. Mil documentos son mil mensajes, no un proceso de mil pasos.
- **Streaming del XML.** Con iterparse se lee elemento a elemento, de modo que un manual de 2 GB no ocupa 2 GB de memoria; se procesa sección a sección.
- **Embeddings por lotes.** Cien fragmentos por llamada, con un semáforo que respeta la cuota de tokens por minuto y reintentos con backoff. Varios deployments de embeddings si hace falta más caudal.
- **Idempotencia.** El id de cada fragmento se calcula a partir de documento, versión y posición; se hace upsert. Si un worker muere a mitad y se relanza, no duplica nada. La carga inicial de todo el corpus puede tardar días y fallar por el camino; tiene que poder reanudarse.
- **Ingesta incremental.** Después de la carga inicial, solo se reprocesan los documentos que cambian, detectados por hash de contenido. Nunca se reindexa todo por un cambio pequeño.
- **Cola de errores.** Los documentos que fallan (XML inválido, XSD desconocido) van a una cola aparte con el error, sin bloquear al resto.

### 2. Guardar los datos: almacenamiento a escala
- **Originales en S3**, con versionado: barato, ilimitado, y la fuente de verdad para reprocesar.
- **Postgres particionado.** La tabla de fragmentos se particiona por familia de documentos o por año; las consultas y los índices trabajan sobre particiones pequeñas.
- **pgvector con HNSW** para el índice vectorial. Parámetros ajustados (m, ef_construction) con el dataset de evaluación como árbitro entre precisión y velocidad. Índice por partición.
- **Dimensiones ajustadas.** text-embedding-3 permite recortar dimensiones (de 3.072 a 1.024) perdiendo poca calidad y ahorrando dos tercios de memoria; se decide midiendo recall.
- **Solo lo vigente en el índice caliente.** Las versiones antiguas de fragmentos se conservan para auditoría pero se mueven a una partición fría sin índice vectorial, o se marcan no vigentes y se excluyen por filtro.
- **Cuándo salir de Postgres.** Si el volumen supera decenas de millones de fragmentos o la latencia de búsqueda deja de cumplir, se evalúa FAISS con IVF-PQ (índices comprimidos en memoria, particionados) o un servicio vectorial dedicado (Qdrant, Azure AI Search). Se decide con datos, no antes.

### 3. Buscar en los datos: recuperación a escala
- **Filtrar antes de buscar.** La regla de oro. La pregunta menciona el modelo de coche, la familia de documento, la versión vigente y los permisos del usuario: eso reduce el espacio de búsqueda de 10 millones de fragmentos a 100.000 antes de tocar los vectores. En SQL es un WHERE con índices normales; en FAISS obligaría a un índice por partición.
- **Búsqueda híbrida** también a escala: la búsqueda léxica de Postgres con índice GIN es muy rápida y encuentra códigos exactos; la vectorial encuentra significado; se fusionan.
- **Reranking solo sobre 30 candidatos**, nunca sobre el corpus. Su coste no crece con el volumen.
- **Caché.** Embeddings de preguntas frecuentes y respuestas verificadas a preguntas idénticas, con invalidación cuando cambia el documento fuente.
- **Réplicas de lectura** de Aurora para repartir las consultas cuando hay muchos usuarios simultáneos.
- **Latencia medida por etapa** (filtro, vectorial, léxica, reranker, generación) para saber qué optimizar cuando crece.

### 4. Datasets tabulares grandes (piezas, parámetros)
- Para tablas de millones de filas, no se hacen fragmentos de texto: se cargan en tablas de Postgres normales y el sistema las consulta con SQL cuando la pregunta es un dato concreto ("par de apriete de la pieza X"). El LLM genera o selecciona la consulta con una herramienta acotada, y la respuesta lleva la fila exacta como fuente. Es más preciso y barato que embeddings para datos estructurados.
- Procesado con polars o pandas por lotes, validación de esquema, y carga por COPY.

### 5. Coste y operación a escala
- **Lo que cuesta no es indexar, es consultar.** Cada consulta llama al modelo grande; con miles de usuarios, ese es el gasto. De ahí el routing a modelo pequeño, contexto ajustado y caché.
- **Reindexado por cambio de modelo de embeddings:** es la operación más cara a escala (todo el corpus otra vez). Se planifica: índice nuevo en paralelo, evaluación, cambio, borrado del viejo.
- **Monitorización de la cola, del tamaño del índice, de la latencia p95 y del coste diario**, con alarmas.
- **Runbooks** para la carga inicial masiva, el reprocesado de una familia y la recuperación tras un fallo a mitad.

### Frase para cerrar
"A escala, las tres reglas son: ingesta asíncrona, paralela e idempotente; filtrar por metadatos antes de buscar en vectores; y medir latencia y coste por etapa desde el primer día. Postgres con pgvector aguanta millones de fragmentos bien diseñado; si el volumen real lo supera, cambio el índice vectorial con el dataset de evaluación como árbitro."
EN: "At scale, three rules: asynchronous, parallel, idempotent ingestion; filter by metadata before searching vectors; and measure latency and cost per stage from day one. Postgres with pgvector handles millions of chunks when designed well; if real volume exceeds that, I swap the vector index using the evaluation set as the judge."
