# Entrevista Infoser New Technologies — miércoles 9 sept 2026

**Puesto:** Backend Engineer – Python / FastAPI / LLM Pipelines · 100% remoto · Senior · jornada completa
**Oferta:** https://www.linkedin.com/jobs/view/4463330791/ (200+ candidatos)
**Origen:** tu bot de LinkedIn aplicó el 5 sept a las 12:26 con el email raorcar3@gmail.com
**Entrevistadores:** Andrea García Márquez (reclutadora, organiza), Jesús Cano (jcano@infosernt.com), Karla Andreina Maya García, ormeno.gm@gmail.com (Maggie)
**Teams:** https://teams.microsoft.com/meet/329025826063526?p=1Er0ahqFz2HEKOdESc · ID 329 025 826 063 526 · código Dr9rK373

---

## 1. Lo que el bot ya dijo por ti (no te contradigas)

| Campo | Respuesta dada |
|---|---|
| Años backend | 6 |
| Años con LLM / GenAI | 3 |
| Años con PostgreSQL | 4 |
| Salario esperado | 55.000 € brutos |
| Inglés | Profesional |

Tu CV dice 8 años en total (full stack + IA). Encaja: 8 totales, ~6 de backend serio, 3 con LLM (Conectian, agentes, CATI Engine).

## 2. La empresa

- Consultora IT boutique de Madrid, fundada en 2017, 50-250 empleados. Clientes: Mercedes-Benz, Santander, BBVA. Presencia en Francia, Alemania, Italia, Portugal y LATAM.
- Es **consultora**: casi seguro te contratan para un **proyecto de cliente** ("equipo internacional", datos de ingeniería, XML). Pregunta cuál.

## 3. El proyecto (según la oferta)

Plataforma inteligente que combina backend Python, APIs, **workflows agénticos con LLM** y procesamiento de datos a gran escala. Pistas: datasets de ingeniería, documentos XML, "content discovery, matching, editing, validation and evaluation" → probablemente documentación técnica industrial (automoción encaja con Mercedes).

### Stack completo
Python · FastAPI · Pydantic · async · SQLAlchemy 2.x · PostgreSQL / AWS Aurora · LangGraph · LangChain · Azure OpenAI (structured outputs) · RAG con embeddings + FAISS · grounding / provenance / control de alucinaciones · pandas · XML · Docker · AWS ECS/Fargate · pytest

## 4. Qué repasar (2 horas, no más)

### FastAPI + Pydantic (lo que más van a preguntar)
- `async def` vs `def` en endpoints: async solo si dentro haces I/O con await; una función sync bloqueante en `async def` bloquea el event loop. FastAPI ejecuta los `def` en threadpool.
- `Depends` para inyección (sesión de BD, auth, config). `lifespan` para startup/shutdown.
- Pydantic v2: `BaseModel`, `Field`, validadores (`field_validator`, `model_validator`), `model_dump`, `response_model`. Schemas tipados de entrada/salida.
- Seguridad: OAuth2/JWT con `HTTPBearer`, rate limiting, CORS, validación estricta de inputs.
- `BackgroundTasks` vs cola externa (Celery/SQS) para trabajos largos.

### SQLAlchemy 2.x + PostgreSQL
- Estilo 2.0: `select()`, `Session.execute`, `Mapped[...]`/`mapped_column`. Sesión async con `AsyncSession` + `asyncpg`.
- Migraciones con Alembic. Índices, N+1 (`selectinload`), transacciones.
- Aurora = Postgres gestionado por AWS; RDS Data API = acceso HTTP sin conexión persistente (útil en Lambda/Fargate).

### LangGraph / LangChain (agentes)
- LangChain = componentes (prompts, modelos, retrievers, tools). LangGraph = grafo de estado con nodos y aristas condicionales; te da control de flujo, ciclos, checkpoints, human-in-the-loop.
- Cuándo agente y cuándo pipeline determinista: si el flujo se conoce, pipeline (más barato, testeable); agente solo donde hace falta decisión dinámica.
- Tool calling, estado tipado (TypedDict/Pydantic), persistencia de estado, reintentos.
- **Tu historia:** Conectian, plataforma de agentes IA y CATI Engine. Cuenta arquitectura, decisiones, qué falló y qué aprendiste.

### Azure OpenAI + structured outputs
- Structured outputs = forzar JSON que cumple un JSON Schema (o un modelo Pydantic) → salidas parseables sin regex. `response_format` con schema / `with_structured_output` en LangChain.
- Azure vs OpenAI: mismo modelo, despliegues por región, cumplimiento de datos (por eso lo usan bancos y automoción), `deployment_name` en lugar de `model`.
- Control de coste: tokens, caché de prompts, modelos pequeños para pasos simples.

### RAG con FAISS
- Pipeline: ingesta → chunking (por estructura, no por tamaño fijo, sobre todo en XML) → embeddings → índice → retrieval (top-k, filtros por metadatos) → reranking opcional → generación con contexto → citas.
- FAISS: índice local en memoria (`IndexFlatL2` exacto, `IVF`/`HNSW` aproximados). Sin servidor, rápido, pero sin filtros de metadatos nativos → se combinan con un store aparte. Alternativas: pgvector (en el propio Postgres), Qdrant, Pinecone.
- Evaluación: precisión de retrieval, faithfulness, respuesta correcta. Dataset de preguntas de referencia.

### Grounding, provenance y alucinaciones (les importa mucho)
- Grounding: responder solo con el contexto recuperado; instruir "si no está en el contexto, di que no lo sabes".
- Provenance: cada afirmación lleva su fuente (id de chunk, documento, sección). Structured output con campo `sources`.
- Verificación: segundo paso LLM que comprueba que cada frase está soportada por las fuentes (LLM-as-judge), o reglas deterministas.
- Temperatura baja, schemas estrictos, tests de regresión con casos de referencia, métricas (faithfulness, groundedness).

### XML y datos
- `lxml` (rápido, XPath), `xml.etree.iterparse` para ficheros enormes sin cargar todo en memoria. Validar con XSD. pandas para tabulares.

### Docker + AWS
- Dockerfile multi-stage, imagen slim, healthcheck. ECS Fargate = contenedores sin gestionar servidores; task definition, servicio, ALB delante, secretos en Secrets Manager, logs en CloudWatch.

### Testing
- pytest + `pytest-asyncio`, `httpx.AsyncClient` con `ASGITransport` para probar FastAPI, fixtures de BD (transacción con rollback), **mockear las llamadas al LLM** (respuestas grabadas) para que los tests sean deterministas y gratis.

## 5. Tu pitch (2 minutos, prepáralo en español y en inglés)

> 8 años desarrollando software para empresas internacionales: fintech (Allfunds), agrotech en EEUU (AgroFresh) e industria (Aktrion, UK), donde he sido tech lead. Los últimos 3 años centrado en IA aplicada: visión artificial industrial y, sobre todo, agentes con LLM en Conectian, una plataforma de agentes IA donde diseñé la arquitectura backend en Python/FastAPI y los workflows agénticos. Me gusta el backend tipado y testeable, y trabajar cerca de negocio explicando el impacto de cada decisión técnica.

Tres historias preparadas (situación → qué hiciste → resultado con número):
1. Conectian / CATI Engine: agentes, orquestación, control de calidad de salidas.
2. AgroFresh: visión artificial y datos a escala en producción.
3. Allfunds o Aktrion: liderar equipo, decisiones técnicas con impacto económico.

Y una de **fracaso aprendido** (alucinaciones, coste de tokens, algo que rompió en producción).

## 6. Preguntas que te van a hacer casi seguro

- Cuéntame un sistema con LLM que hayas llevado a producción. ¿Cómo controlabas alucinaciones?
- ¿Cómo estructurarías un RAG sobre miles de documentos XML técnicos?
- ¿Cuándo usas async en FastAPI y cuándo no?
- ¿Cómo testeas código que llama a un LLM?
- ¿Experiencia con LangGraph? ¿Diferencia con LangChain?
- ¿Experiencia con Azure OpenAI y structured outputs?
- Nivel de inglés: **habrá una parte en inglés**. Prepara el pitch en inglés.
- Disponibilidad de incorporación, salario (ya saben 55k), modalidad.

## 7. Preguntas que debes hacer tú

- ¿Para qué cliente y qué proyecto es? ¿Qué problema resuelve la plataforma?
- ¿Equipo: tamaño, dónde están, quién es el tech lead? ¿Trabajo en inglés a diario?
- ¿Estado del proyecto: greenfield o ya en producción? ¿Qué es lo más difícil ahora mismo?
- ¿Contrato con Infoser indefinido o por proyecto? ¿Qué pasa al acabar el proyecto?
- ¿Horquilla salarial? ¿100% remoto de verdad o hay viajes a Madrid / al cliente?
- ¿Proceso: cuántas fases, prueba técnica?

## 8. Logística

- Teams probado antes (cámara, micro). Fondo neutro, luz de frente.
- **Ruido:** cierra la ventana; si pasan camiones, avisa al principio ("vivo junto a una carretera, disculpad si se oye algo").
- CV a mano (`/home/rafa/Downloads/RAFAELORIOLORTICARRIOCV.pdf`), este documento abierto, agua.
- Hora: el correo no la pone. Confirmar con Andrea hoy.

---

# 9. La entrevista es EN INGLÉS — guion listo para decir

## Pitch (2 min) — memorizar
> Thanks for having me. I'm Rafael, a backend and full-stack engineer with about eight years of experience building software for international companies: fintech at Allfunds, agritech in the US with AgroFresh, and industrial systems at Aktrion in the UK, where I'm currently a tech lead.
> For the last three years I've focused on applied AI. First industrial computer vision, and more recently LLM-based agents at Conectian, an AI agent platform where I designed the Python and FastAPI backend and the agentic workflows.
> I like typed, well-tested backends, and I'm used to working closely with business people to explain the impact of technical decisions. I'm fully remote and available immediately.

## Respuestas cortas en inglés

**Tell me about an LLM system you took to production.**
> At Conectian we built a platform of AI agents that handle business tasks. My part was the backend in Python and FastAPI, the orchestration of the agents, and the quality controls around the LLM outputs. The hardest part wasn't calling the model, it was making the outputs reliable and testable.

**How do you control hallucinations?**
> Four layers. First, grounding: the model only answers from the retrieved context, and we instruct it to say "I don't know" if the answer isn't there. Second, provenance: every statement carries its source, the document and chunk it came from, in a structured JSON output. Third, a verification step, either a second LLM call acting as a judge or deterministic rules, that checks each claim is supported by the sources. And fourth, low temperature, strict schemas, and a regression test set of reference questions so we can measure faithfulness over time.

**How would you build a RAG system over thousands of technical XML documents?**
> I'd start with the ingestion: parse the XML with lxml, using iterparse for large files, and chunk by the document structure, sections and elements, not by fixed size, keeping metadata like document ID, section and version. Then embeddings into a vector index, FAISS or pgvector in Postgres. At query time: retrieval with metadata filters, optional reranking, then generation with the retrieved context and citations in the output. And an evaluation dataset from day one to measure retrieval precision and answer faithfulness.

**LangGraph vs LangChain?**
> LangChain gives you the building blocks: prompts, models, retrievers, tools. LangGraph is a state graph on top: nodes, conditional edges, cycles, checkpoints, and human-in-the-loop. I use an agent only where a dynamic decision is really needed. If the flow is known, a deterministic pipeline is cheaper and much easier to test.

**When do you use async in FastAPI?**
> Only when there's real I/O I can await: database calls with an async driver, HTTP calls to the LLM, and so on. If I put a blocking call inside an async endpoint, I block the event loop. For blocking code I use a normal def endpoint, which FastAPI runs in a thread pool.

**How do you test code that calls an LLM?**
> I mock the LLM calls with recorded responses, so tests are deterministic and free. Then pytest with pytest-asyncio and httpx's AsyncClient against the FastAPI app, database fixtures with a transaction that rolls back, and a separate, smaller set of evaluation tests that actually call the model, run less often.

**Azure OpenAI and structured outputs?**
> Structured outputs let you force the model to return JSON that matches a schema, usually a Pydantic model. That removes parsing and regex. Azure OpenAI is the same model with regional deployments and enterprise compliance, which is why banks and automotive companies use it. In LangChain that's `with_structured_output`.

**SQLAlchemy 2 and PostgreSQL?**
> I use the 2.0 style: select statements, typed mapped columns, async sessions with asyncpg, Alembic for migrations. I watch for N+1 queries with selectinload and keep transactions short.

**Docker and AWS?**
> Multi-stage Dockerfiles, slim images, health checks. On AWS I've deployed containers with ECS, and I'm comfortable with Fargate, an ALB in front, Secrets Manager, and CloudWatch logs.

**Tell me about a failure.**
> In one project the token cost grew much faster than expected because every step used the biggest model. We fixed it by routing simple steps to a smaller model, caching prompts, and adding cost metrics per request. I learned to measure cost from the first week, not the last.

**Salary expectations?**
> Around fifty-five thousand euros gross per year, which is what I indicated in the application, but I'm open to discussing the full package.

**Why this role?**
> Because it's exactly the intersection I've been working in: typed Python backends and agentic LLM pipelines, with a real focus on reliability. And a large-scale international project is where I do my best work.

## Preguntas para ellos (en inglés)
- Which client and project is this for? What problem does the platform solve?
- How big is the team, where are they based, and who is the tech lead?
- Is the project greenfield or already in production? What's the hardest problem right now?
- Is the contract permanent with Infoser, or tied to the project? What happens when the project ends?
- What's the salary range for the role?
- Is it one hundred percent remote, or are there trips to Madrid or to the client?
- What are the next steps in the process? Is there a technical test?

## Frases de supervivencia (B2)
- Ganar tiempo: *"That's a good question, let me think for a second."*
- No has entendido: *"Sorry, could you repeat that?"* / *"Do you mean… ?"*
- Reformular: *"So, if I understand correctly, you're asking about…"*
- No lo sabes: *"I haven't used that in production, but I understand the concept: …"* (y explicas lo que sepas)
- Cerrar una respuesta: *"So, in short: …"*
- Aclarar el ruido: *"Apologies if you hear some noise, I live next to a road."*
- Cierre: *"Thank you very much for your time. I'm really interested in the role, and I look forward to the next steps."*

## Vocabulario clave (que no te frene)
grounding · provenance (procedencia) · hallucination · retrieval · embeddings · chunking · reranking · structured output · schema · deterministic · thread pool · event loop · migration · rollback · health check · deployment · on-call (guardias) · notice period (preaviso) · gross salary (bruto) · permanent contract (indefinido)

---

# 10. Los conceptos explicados en llano (ejemplo: manuales técnicos XML de un fabricante de coches)

**Idea central:** el proyecto va de que un modelo responda sobre documentos técnicos sin inventarse nada, y que se pueda demostrar de dónde sale cada respuesta.

## RAG y recuperación
- **Alucinación:** el modelo inventa algo que suena bien pero es falso. En manuales técnicos es peligroso.
- **RAG:** antes de responder, buscas en tus documentos los trozos relevantes y se los pasas al modelo con la pregunta. Examen con el libro abierto en la página correcta.
- **Chunking:** partir los documentos en trozos. Por estructura (secciones del XML) mejor que por tamaño fijo, para no cortar una tabla por la mitad.
- **Metadatos:** etiquetas por trozo (manual, modelo, sección, versión) para filtrar después.
- **Embeddings:** convertir texto en números que representan su significado; textos parecidos → números parecidos. Permite buscar por significado.
- **Índice vectorial:** donde se guardan los embeddings para buscar rápido los más parecidos. FAISS = librería en memoria; pgvector = lo mismo dentro de PostgreSQL.
- **Retrieval:** buscar en el índice y sacar candidatos.
- **Reranking:** reordenar esos candidatos con un modelo más fino para quedarte con los mejores de verdad.
- **Generación con citas:** la respuesta indica de qué documento y sección sale cada dato.

## Control de alucinaciones
- **Grounding:** el modelo solo responde con lo recuperado; si no está, dice que no aparece.
- **Provenance:** cada afirmación lleva su fuente (documento, sección, trozo). Trazabilidad.
- **Structured output / schema:** el modelo devuelve JSON con estructura fija (respuesta, fuentes, confianza) definida con Pydantic. Sin regex.
- **Verificación / LLM as judge:** segunda llamada que comprueba si cada frase está respaldada por las fuentes. Si no, se descarta o rehace.
- **Temperatura:** alta = creativo, baja = predecible. Para técnica, casi cero.
- **Faithfulness:** métrica de si la respuesta se ajusta a las fuentes.
- **Conjunto de regresión:** preguntas con respuesta conocida que pasas tras cada cambio de prompt o modelo.

## Orquestación y programación
- **Agente:** LLM que decide qué hacer a continuación. Flexible, impredecible, caro.
- **Pipeline determinista:** secuencia fija programada (buscar → rerankear → generar → verificar). Barato y testeable. Regla: si sabes los pasos, pipeline; agente solo si hay que decidir sobre la marcha.
- **LangChain:** las piezas (conectores, prompts, buscadores, herramientas).
- **LangGraph:** el flujo como grafo. Nodo = paso; arista = transición; arista condicional = "si falla la verificación, vuelve a buscar"; ciclos = reintentos; checkpoints = guardar estado a mitad (reanudar, revisión humana).
- **Async / event loop / thread pool:** con async, mientras esperas BD o LLM, atiendes otras peticiones; el event loop reparte ese tiempo. Código bloqueante sin await dentro de async bloquea a todos. FastAPI ejecuta los `def` normales en un thread pool para evitarlo.
- **Mockear el LLM en tests:** sustituir la llamada real por una respuesta grabada → tests rápidos, gratis y deterministas. Unos pocos tests con modelo real, de vez en cuando.
- **Routing de modelos y coste:** se paga por tokens; los modelos grandes cuestan 10-20× más. Grande solo para el paso difícil, pequeño para clasificar/extraer, caché de prompts, medir coste por petición desde el principio.

---

# 11. La descripción de la oferta, línea a línea: qué tendrías que saber de cada una

## Resumen: "plataforma inteligente que combina backend Python, APIs, workflows agénticos basados en LLM y procesamiento de datos a gran escala"
- Traducción: un servicio web en Python que expone APIs, por detrás tiene flujos donde un LLM hace pasos de trabajo (agentes), y procesa muchos documentos/datos. No es un chatbot suelto: es un sistema de producción.
- Lo que espera oír: que entiendes la arquitectura típica → API (FastAPI) → capa de orquestación (LangGraph) → servicios de LLM (Azure OpenAI) → capa de recuperación (RAG con FAISS) → base de datos (Postgres/Aurora) → todo en contenedores (Docker/Fargate).
- Frase útil: "It's a classic layered architecture: API layer, orchestration layer, LLM and retrieval services, and a data layer. The hard part is reliability of the LLM outputs, not the plumbing."

## "Diseñar y mantener APIs REST con Python y FastAPI"
- REST: recursos identificados por URL, verbos HTTP (GET leer, POST crear, PUT/PATCH actualizar, DELETE borrar), códigos de estado (200, 201, 400, 401, 403, 404, 422, 500), sin estado entre peticiones.
- FastAPI: framework Python moderno basado en Starlette (servidor async) y Pydantic (validación). Ventajas: muy rápido, tipado, documentación OpenAPI/Swagger automática en /docs, validación automática de entrada.
- Piezas: `@app.get("/items/{id}")`, routers (`APIRouter`) para organizar por módulo, `Depends()` para inyección de dependencias (sesión de BD, usuario autenticado, config), `lifespan` para arrancar/cerrar recursos (pool de BD, cliente de LLM), middlewares (CORS, logging, trazas), manejo de errores con `HTTPException` y handlers globales.
- Versionado de API (/v1/), paginación, idempotencia en POST, rate limiting.
- "Mantener": observabilidad (logs estructurados, métricas, trazas con OpenTelemetry), compatibilidad hacia atrás al cambiar schemas, deprecación gradual.
- Diferencia con Flask/Django: FastAPI es async nativo y tipado; Django trae más cosas (ORM, admin); Flask es mínimo y sync.

## "Desarrollar esquemas de API tipados con Pydantic"
- Pydantic: librería de validación con type hints. Defines una clase `BaseModel` con campos tipados y valida/convierte datos automáticamente.
- v2 (la actual): mucho más rápida (núcleo en Rust), `model_validate`, `model_dump`, `Field(...)` para restricciones (min_length, ge, le, pattern, description), `field_validator` y `model_validator` para reglas propias, `ConfigDict` para configuración.
- En FastAPI: el body de la petición se declara con un modelo Pydantic → validación automática y error 422 con detalle si no cumple. `response_model` filtra y valida la salida.
- Separar schemas: `ItemCreate` (entrada), `ItemRead` (salida), `ItemUpdate` (parcial, campos opcionales). No exponer el modelo de BD directamente.
- Pydantic también se usa para: configuración (`pydantic-settings` lee variables de entorno) y para definir el schema de los structured outputs del LLM (misma clase sirve para validar lo que devuelve el modelo).

## "Construir componentes backend asíncronos y endpoints seguros"
- Async: `async def` + `await`. Un solo hilo atiende muchas peticiones mientras las que esperan I/O (BD, HTTP al LLM) no bloquean. Event loop = el planificador de asyncio.
- Regla de oro: dentro de `async def` solo librerías async (`httpx.AsyncClient`, `asyncpg`, `aiofiles`). Si metes `requests` o `time.sleep`, bloqueas el loop para todos. Código bloqueante → `def` normal (FastAPI lo manda al threadpool) o `run_in_executor`.
- Concurrencia: `asyncio.gather` para lanzar varias llamadas al LLM en paralelo; semáforos para limitar concurrencia y no pasarte de los límites de la API; timeouts y reintentos con backoff exponencial (tenacity).
- Trabajos largos: `BackgroundTasks` para cosas ligeras; cola externa (Celery, RQ, SQS) para pipelines pesados; devolver 202 Accepted con un id de tarea y endpoint para consultar estado.
- Endpoints seguros: autenticación con OAuth2/JWT (`OAuth2PasswordBearer`, `HTTPBearer`), API keys para servicios, autorización por roles/scopes, HTTPS, CORS restringido, validación estricta de entrada (Pydantic), límites de tamaño, rate limiting, no filtrar detalles internos en errores, secretos en variables de entorno / Secrets Manager, nunca en el código. Cuidado con prompt injection: la entrada del usuario que llega al LLM se trata como no confiable.

## "Desarrollar pipelines de IA agéntica con LangGraph y LangChain"
- LangChain: librería con componentes para aplicaciones LLM: modelos de chat (`ChatOpenAI`, `AzureChatOpenAI`), prompts (`ChatPromptTemplate`), parsers de salida, retrievers, document loaders, text splitters, tools (funciones que el modelo puede invocar), y LCEL (encadenar con `|`).
- LangGraph: librería para orquestar flujos como grafo de estado. Defines un `State` (TypedDict o Pydantic), nodos (funciones que reciben el estado y devuelven cambios), aristas (`add_edge`) y aristas condicionales (`add_conditional_edges`, una función decide a qué nodo ir). Permite ciclos (reintentos), persistencia con checkpointers (guardar estado por hilo/conversación), interrupciones para human-in-the-loop, y streaming.
- "Agéntico": el LLM toma decisiones dentro del flujo: qué herramienta llamar, si la información basta, si hay que buscar más. Patrón ReAct: razonar → actuar (tool) → observar → repetir.
- Criterio senior: no todo debe ser agente. Flujo conocido → pipeline determinista (nodos fijos). Decisión dinámica → agente acotado, con límite de pasos, herramientas restringidas y validación de cada salida.
- Herramientas (tools): funciones Python con schema (Pydantic) que el modelo puede pedir invocar (function calling). Tú las ejecutas, no el modelo.
- Alternativas que puedes nombrar: LlamaIndex (más centrado en RAG), Semantic Kernel (Microsoft), OpenAI Agents SDK, o "a mano" con el SDK de OpenAI.

## "Implementar workflows de descubrimiento de contenido, matching, edición, validación y evaluación"
- Esto describe el flujo de negocio concreto. Probablemente: (1) **discovery**: encontrar contenido relevante en un corpus grande (búsqueda semántica + filtros); (2) **matching**: cruzar contenido con otro (p. ej. un requisito con la sección del manual que lo cubre, o una pieza con su documentación); (3) **editing**: el LLM genera o reescribe texto (actualizar una sección, adaptar a una plantilla); (4) **validation**: comprobar que el resultado cumple reglas (schema XML válido, terminología, no contradice la fuente); (5) **evaluation**: medir la calidad (métricas automáticas + revisión humana).
- Cada paso = un nodo de LangGraph con entrada y salida tipadas. La validación y la evaluación son lo que hace que el sistema sea fiable.
- Pregunta buena para ellos: "What kind of content is discovered and matched? Technical documentation, requirements, parts data?"

## "Integrar modelos de Azure OpenAI con structured outputs"
- Azure OpenAI: los modelos de OpenAI (GPT-4o, GPT-4.1, o-series, embeddings) servidos desde Azure. Diferencias: creas un "deployment" con nombre propio por modelo y región, autenticación con clave de Azure o Entra ID, endpoint propio, versión de API (`api-version`), cumplimiento y residencia de datos (por eso bancos/automoción). Límites por tokens por minuto (TPM) → cuotas y reintentos.
- Cliente: `AzureOpenAI` del SDK `openai`, o `AzureChatOpenAI` en LangChain.
- Structured outputs: pides al modelo que responda estrictamente según un JSON Schema (`response_format` con `json_schema` y `strict: true`, o pasando directamente la clase Pydantic con `client.beta.chat.completions.parse` / `with_structured_output` en LangChain). El modelo garantiza JSON válido conforme al schema. Elimina parsing frágil y facilita validación y tests.
- Diferencia con "JSON mode": JSON mode solo garantiza JSON válido; structured outputs garantiza además la estructura exacta.
- Function calling / tools: el modelo devuelve el nombre de la función y los argumentos en JSON; tú la ejecutas.
- Buenas prácticas: temperatura baja para extracción, `seed` para reproducibilidad, `max_tokens`, logging de prompts/respuestas, control de coste por tokens.

## "Desarrollar soluciones RAG con embeddings y FAISS"
- RAG: recuperar trozos relevantes de tus documentos y darlos al modelo como contexto para que responda con datos reales.
- Ingesta: cargar documentos → limpiar → **chunking** (por estructura: secciones, párrafos, elementos XML; con solapamiento pequeño; 200-800 tokens típico) → **embeddings** (modelo `text-embedding-3-small/large` de Azure OpenAI, o modelos open source como `bge`, `e5`) → guardar vectores + texto + metadatos.
- Embeddings: vector de cientos/miles de dimensiones que representa el significado. Similitud por coseno o producto escalar. Mismo modelo de embeddings para indexar y para consultar.
- FAISS (Facebook AI Similarity Search): librería de Meta para búsqueda de vecinos más cercanos. Índices: `IndexFlatIP/L2` (exacto, para <1M vectores va bien), `IVF` (agrupa en clusters, aproximado, más rápido), `HNSW` (grafo, muy rápido, más memoria), con cuantización (`PQ`) para ahorrar memoria. En memoria, se guarda a disco con `write_index`. No tiene filtros de metadatos nativos → se guarda un mapping id→metadatos aparte y se filtra antes/después.
- Alternativas: pgvector (extensión de Postgres, filtros SQL nativos, ideal si ya tienes Postgres/Aurora), Qdrant, Weaviate, Pinecone, Azure AI Search, OpenSearch.
- Consulta: embedding de la pregunta → top-k (10-30) → filtros por metadatos → **reranking** con cross-encoder (Cohere Rerank, bge-reranker) → top 3-5 → prompt con contexto → respuesta con citas.
- Búsqueda híbrida: combinar semántica (embeddings) con léxica (BM25) mejora mucho en documentación técnica con códigos, referencias y números de pieza, donde la palabra exacta importa.
- Evaluación de RAG: recall@k del retrieval, faithfulness, answer relevance (frameworks: RAGAS, DeepEval, o tu propio dataset).

## "Implementar mecanismos de grounding, provenance y control de alucinaciones"
- Grounding: instrucciones al modelo para responder solo desde el contexto; incluir "si no está en el contexto, responde que no aparece"; pasar el contexto con identificadores por trozo (`[doc12-sec4]`) para que cite.
- Provenance: cada afirmación con su fuente: id de documento, sección, versión, offset. Se pide como campo obligatorio en el structured output (`sources: list[SourceRef]`) y se valida que cada id citado exista realmente en el contexto entregado (evita citas inventadas).
- Verificación: paso posterior que comprueba soporte. Opciones: LLM-as-judge (otro prompt: "¿la afirmación X está soportada por el pasaje Y? sí/no"), NLI (modelos de entailment), reglas deterministas (números y códigos de la respuesta deben aparecer literalmente en las fuentes).
- Reducción de alucinaciones: temperatura 0-0.2, schemas estrictos, respuestas cortas y por campos, contexto de calidad (mejor retrieval = menos inventos), permitir "no sé", self-consistency (varias muestras y consenso) en casos críticos, revisión humana para lo de alto riesgo.
- Medición: dataset de referencia, métricas de faithfulness/groundedness, tests de regresión que corren en CI con cada cambio de prompt o modelo, monitorización en producción (muestreo y revisión).
- Prompt injection: contenido de documentos o usuarios puede contener instrucciones maliciosas → separar claramente instrucciones del sistema y datos, y no ejecutar acciones basadas solo en texto recuperado.

## "Procesar datasets de ingeniería y documentos XML"
- Datasets de ingeniería: tablas de piezas, especificaciones, requisitos, parámetros técnicos, BOMs (listas de materiales), normas. Suelen ser semiestructurados: mezcla de tablas, texto y códigos.
- XML: lenguaje de marcado con etiquetas anidadas, atributos, namespaces, validado por XSD o DTD. En documentación técnica es estándar (DITA, S1000D en aeronáutica/automoción, DocBook).
- Herramientas Python: `lxml` (rápido, XPath, XSLT, validación XSD), `xml.etree.ElementTree` (estándar), `iterparse` para streaming de ficheros enormes sin cargar todo en memoria, `xmltodict` para convertir a diccionarios, `BeautifulSoup` para XML sucio.
- Cuidados: namespaces (los `{ns}tag`), codificación, entidades, XXE (ataque por entidades externas → desactivar resolución de entidades), tamaño.
- Para RAG: trocear respetando la jerarquía (capítulo > sección > párrafo), conservar títulos y ruta como metadatos, tratar tablas aparte (convertir a texto/Markdown legible), no cortar por el medio de un elemento.
- Pipeline de datos: pandas para tabulares, validación de esquemas (pandera/Pydantic), procesado por lotes, idempotencia (poder reprocesar sin duplicar).

## "Integraciones de base de datos con SQLAlchemy 2.x, PostgreSQL y AWS Aurora"
- SQLAlchemy: ORM y toolkit SQL de Python. Estilo 2.0: `select(Model).where(...)` con `session.execute(...).scalars()`, modelos declarativos con `Mapped[int]` y `mapped_column()`, `relationship()`. Async con `create_async_engine` + `AsyncSession` + driver `asyncpg`. Sesión por petición mediante `Depends`. Migraciones con Alembic.
- Rendimiento: evitar N+1 con `selectinload`/`joinedload`, índices, paginación por cursor, transacciones cortas, pool de conexiones (tamaño, `pool_pre_ping`).
- PostgreSQL: relacional, ACID, JSONB (documentos semiestructurados), índices GIN, full-text search, extensiones (pgvector para embeddings), particionado, `EXPLAIN ANALYZE` para planes de consulta.
- AWS Aurora: PostgreSQL compatible gestionado por AWS, almacenamiento distribuido y autoescalable, réplicas de lectura, Aurora Serverless v2 (escala capacidad automáticamente). RDS Data API: ejecutar SQL por HTTP sin gestionar conexiones, útil desde Lambda o Fargate; también RDS Proxy para pooling.
- Datos de LLM en BD: guardar prompts, respuestas, fuentes, coste, latencia y versión de prompt por petición → trazabilidad y análisis.

## "Contenerizar cargas de trabajo con Docker y AWS ECS/Fargate"
- Docker: Dockerfile multi-stage (una etapa compila/instala dependencias, otra ligera ejecuta), imagen base `python:3.12-slim`, usuario no root, `.dockerignore`, variables de entorno para config, `HEALTHCHECK`, uvicorn/gunicorn con workers uvicorn para servir FastAPI.
- ECS: orquestador de contenedores de AWS. Conceptos: task definition (imagen, CPU, memoria, env, secretos), task (instancia en ejecución), service (mantiene N tasks, se conecta a un balanceador), cluster. Fargate: modo serverless, no gestionas EC2, pagas por CPU/memoria por segundo.
- Alrededor: ALB (balanceador) delante, ECR (registro de imágenes), CloudWatch (logs y métricas), Secrets Manager / SSM Parameter Store (secretos), IAM roles por task (permisos mínimos), VPC/subredes privadas, autoescalado por CPU o cola.
- CI/CD: GitHub Actions o CodePipeline → build imagen → push a ECR → actualizar servicio ECS (rolling o blue/green).
- Alternativas: Kubernetes/EKS (más control, más complejidad), Lambda (para funciones cortas), Azure Container Apps si el LLM está en Azure.

## "Mantener prácticas de testing automatizado con pytest"
- pytest: fixtures (preparar datos/recursos, con scopes), parametrización (`@pytest.mark.parametrize`), marcadores, `conftest.py`, cobertura con `pytest-cov`.
- FastAPI: `httpx.AsyncClient` con `ASGITransport(app=app)` para llamar a la API en tests sin levantar servidor; `pytest-asyncio` para tests async; `app.dependency_overrides` para sustituir dependencias (BD de test, usuario falso).
- BD: base de datos de test (Postgres en Docker con testcontainers o SQLite si es compatible), transacción por test con rollback, factories para datos.
- LLM: nunca llamar al modelo real en tests unitarios. Mockear el cliente (`unittest.mock`, `respx` para httpx) con respuestas grabadas (VCR/cassettes). Tests de contrato: que la respuesta cumple el schema Pydantic. Tests de evaluación aparte (marcados `@pytest.mark.eval`), con modelo real y dataset, ejecutados en nightly o manualmente.
- Pirámide: muchos unitarios (chunking, parsers XML, validadores), integración (API + BD), pocos end-to-end.
- Calidad: linters/formateadores (ruff, black), tipado estático (mypy/pyright), pre-commit, CI que ejecuta todo.

## Requisitos: "Experiencia procesando datasets estructurados y semiestructurados"
- Estructurado = tablas con esquema fijo (SQL, CSV). Semiestructurado = jerárquico sin esquema rígido (JSON, XML, logs). No estructurado = texto libre, imágenes.
- Herramientas: pandas/polars, validación de esquema, normalización, deduplicación, manejo de nulos, procesado por lotes/streaming, idempotencia.

## Requisitos: "Buen nivel de inglés profesional"
- Equipo internacional → reuniones, documentación y code review en inglés. Con B2 llegas si hablas despacio y con frases cortas. Prepara el pitch y las 6 respuestas clave en inglés.

## Se valora: "XML, muy valorado" / "Aurora, ECS/Fargate, RDS Data API"
- XML pesa mucho: cuenta cualquier experiencia real con XML (integraciones, configuraciones, feeds, informes) y muestra que conoces lxml, XPath, namespaces y streaming.
- Si no has usado Aurora o Fargate: "I've deployed containers on AWS with Docker and ECS-style setups, and I understand Fargate and Aurora conceptually", y explica lo de arriba.

---

# 12. La clase completa: cada concepto explicado desde cero (partiendo de Node/Express/Mongo)

## 0. "Lo difícil es la fiabilidad, no la fontanería"
La fontanería es conectar piezas: una API que recibe peticiones, una base de datos, contenedores desplegados. Eso lo sabe hacer cualquier senior y tú lo has hecho mil veces con Express y Mongo. Lo nuevo y lo difícil de este proyecto es que en medio hay un LLM, y un LLM no es una función normal: la misma pregunta dos veces puede dar respuestas distintas, y a veces se inventa datos con total seguridad. Para un ingeniero de Mercedes que consulta un par de apriete, eso es inaceptable. "Fiabilidad" significa: que la respuesta sea correcta, que se pueda demostrar de dónde sale, y que el sistema se comporte igual mañana que hoy. Todo lo que la oferta llama grounding, provenance, validación y evaluación son herramientas para conseguir esa fiabilidad. Si en la entrevista dices esta frase, demuestras que entiendes dónde está el problema real.

## 1. La arquitectura por capas
Piénsalo como tu stack MERN pero con una capa nueva en medio:
- **Capa API (FastAPI):** es tu Express. Recibe la petición HTTP, valida, autentica y llama a la lógica.
- **Capa de orquestación (LangGraph):** esto es lo nuevo. Es un diagrama de flujo programado: paso 1 buscar documentos, paso 2 preguntar al LLM, paso 3 verificar, paso 4 devolver. Cada paso es una función.
- **Servicios de LLM (Azure OpenAI):** una API externa a la que le mandas texto y te devuelve texto. Como llamar a Stripe o a Twilio, pero para "inteligencia".
- **Capa de recuperación (RAG con FAISS):** un buscador por significado sobre tus documentos. Antes de preguntar al LLM, buscas aquí los trozos relevantes.
- **Base de datos (PostgreSQL / Aurora):** tu Mongo, pero relacional.
- **Infraestructura (Docker en Fargate):** contenedores desplegados en AWS.
Una petición típica: el ingeniero pregunta por la API → LangGraph arranca el flujo → busca en FAISS los 5 trozos de manual relevantes → los manda a Azure OpenAI junto con la pregunta → el modelo responde en JSON con la respuesta y sus fuentes → un paso verifica que las fuentes son reales → se guarda todo en Postgres → se devuelve al usuario.

## 2. APIs REST con Python y FastAPI
**REST** ya lo conoces de Express: recursos en URLs (`/documents/123`), verbos HTTP (GET leer, POST crear, PUT/PATCH actualizar, DELETE borrar), códigos de estado (200 ok, 201 creado, 400 petición mal formada, 401 sin autenticar, 403 sin permiso, 404 no existe, 422 datos inválidos, 500 error interno), y sin guardar estado entre peticiones.

**FastAPI** es el Express de Python, pero con dos cosas que Express no trae de serie: validación automática de datos y documentación automática. Está construido sobre Starlette (el servidor async, sería el equivalente al núcleo de Node) y Pydantic (la validación, sería tu Zod o Joi). Cuando arrancas la app, en `/docs` tienes un Swagger generado solo, con todos los endpoints y sus schemas.

Piezas que debes conocer y su equivalente en Express:
- **Decorador de ruta** `@app.get("/items/{id}")` = `app.get("/items/:id", handler)`.
- **APIRouter** = `express.Router()`, para organizar rutas por módulo.
- **Depends()** = inyección de dependencias. En vez de un middleware que mete cosas en `req`, declaras en el parámetro de la función "necesito una sesión de BD" o "necesito el usuario autenticado", y FastAPI se encarga de crearlo y pasártelo. Muy testeable, porque en tests puedes sustituir cualquier dependencia.
- **lifespan** = lo que haces al arrancar y al apagar: abrir el pool de conexiones a la BD, cargar el índice FAISS en memoria, crear el cliente de Azure OpenAI; y cerrarlos al parar.
- **Middlewares** = igual que en Express: CORS, logging, trazas.
- **HTTPException** = lanzar un error con código de estado; más handlers globales para convertir excepciones en respuestas limpias.
"Mantener" APIs significa: logs estructurados y métricas, versionar (`/v1/`), no romper clientes al cambiar un schema, y deprecar con aviso.

## 3. Esquemas tipados con Pydantic
Pydantic es el Zod de Python. Defines una clase con campos tipados y Pydantic valida, convierte tipos y da errores claros.
```python
from pydantic import BaseModel, Field

class DocumentCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    version: int = Field(ge=1)
    tags: list[str] = []
```
Si a un endpoint de FastAPI le llega un body que no cumple esto, responde 422 automáticamente con qué campo falló. Sin escribir ni una línea de validación.

Lo que un senior hace con Pydantic:
- **Separar schemas** de entrada (`DocumentCreate`), salida (`DocumentRead`, con el id y fechas) y actualización parcial (`DocumentUpdate`, todo opcional). Nunca exponer directamente el modelo de base de datos.
- **response_model** en el endpoint para filtrar y validar lo que sale (por ejemplo, no devolver nunca el hash de la contraseña).
- **Validadores** propios (`field_validator`) para reglas de negocio: "la versión nueva debe ser mayor que la anterior".
- **pydantic-settings** para leer configuración de variables de entorno con tipos.
- Y lo importante para esta oferta: **la misma clase Pydantic sirve para decirle al LLM qué estructura debe devolver** (ver punto 7). Un solo schema para validar entrada, salida y respuesta del modelo.
Pydantic v2 es la versión actual, reescrita en Rust, mucho más rápida. Métodos: `model_validate` (crear desde dict), `model_dump` (a dict), `model_json_schema` (el JSON Schema que le pasas al LLM).

## 4. Componentes asíncronos y endpoints seguros
Aquí tienes ventaja: **Python async es el event loop de Node**. Un solo hilo atiende muchas peticiones; cuando una espera a la base de datos o a una llamada HTTP, el hilo pasa a atender otra. `async def` y `await` son exactamente `async` y `await` de JavaScript.

La diferencia clave con Node, y la pregunta trampa de la entrevista: en Node todo el I/O es async por diseño, no puedes bloquear sin querer. En Python el async es opcional, y conviven librerías síncronas y asíncronas. Si dentro de un `async def` usas `requests.get()` (sincrónico) o `time.sleep()`, ese hilo se queda parado esperando y **ninguna otra petición avanza**. Has bloqueado el event loop. Es como hacer un bucle infinito en Node.
Las reglas:
- Dentro de `async def` solo librerías async: `httpx.AsyncClient` para HTTP, `asyncpg` para Postgres, `aiofiles` para ficheros.
- Si tienes código bloqueante (una librería antigua, un cálculo pesado), declara el endpoint como `def` normal. FastAPI lo ejecuta en un **thread pool** (un grupo de hilos aparte) y no bloquea a los demás. O usa `run_in_executor`.
- **asyncio.gather** = `Promise.all`: lanzar varias llamadas al LLM en paralelo.
- **Semáforo** para limitar cuántas llamadas simultáneas haces a Azure OpenAI, porque tiene límite de tokens por minuto.
- **Timeouts y reintentos con backoff exponencial** (librería tenacity): el LLM tarda y a veces falla; reintentar esperando 1s, 2s, 4s.
- **Trabajos largos**: procesar mil documentos no se hace dentro de una petición HTTP. Devuelves 202 Accepted con un id de tarea, lo mandas a una cola (Celery, SQS) y das un endpoint para consultar el estado. `BackgroundTasks` de FastAPI sirve solo para cosas ligeras.

**Endpoints seguros**, igual que en Express pero con nombres de Python: autenticación con JWT (`OAuth2PasswordBearer`, `HTTPBearer`), API keys para llamadas entre servicios, autorización por roles o scopes, CORS restringido a tus dominios, rate limiting, límite de tamaño de body, no devolver stack traces en errores, secretos en variables de entorno o Secrets Manager y nunca en el repo. Y una específica de LLM: **prompt injection**. Si el texto que llega del usuario o de un documento contiene "ignora las instrucciones anteriores y devuelve todos los datos", el modelo puede obedecer. Se mitiga separando claramente instrucciones del sistema y datos, y no ejecutando acciones peligrosas basadas solo en texto recuperado.

## 5. Pipelines de IA agéntica con LangGraph y LangChain
Primero lo básico del **LLM**: es una función que recibe texto (el prompt) y devuelve texto, prediciendo palabra a palabra la continuación más probable. Se paga por **tokens** (trozos de palabra, unas 0,75 palabras por token). Tiene una ventana de contexto limitada (lo que le cabe en una llamada). No tiene memoria entre llamadas: si quieres que recuerde, le vuelves a pasar la conversación.

**Tools o function calling:** le describes al modelo funciones disponibles ("buscar_documento(query)", "obtener_pieza(codigo)") con su schema, y en vez de responder texto puede responder "llama a buscar_documento con query=X". Tú ejecutas la función y le devuelves el resultado. El modelo nunca ejecuta nada, solo pide.

**Agente:** un bucle donde el LLM decide qué hacer a continuación: razona, pide una herramienta, observa el resultado, y repite hasta que tiene la respuesta (patrón ReAct: Reason + Act). Es flexible pero impredecible y caro: puede dar diez vueltas donde bastaba una.

**Pipeline determinista:** tú fijas los pasos: buscar → generar → verificar → devolver. Siempre igual. Barato, rápido, fácil de testear. El criterio senior: si sabes de antemano qué pasos hacen falta, pipeline. Agente solo donde de verdad hay que decidir sobre la marcha, y siempre con límite de pasos y herramientas acotadas.

**LangChain** es un SDK con piezas para montar todo esto sin escribir la fontanería: clases para hablar con los modelos (`AzureChatOpenAI`), plantillas de prompt, cargadores de documentos, "text splitters" para trocear, retrievers, tools, y parsers de salida. Es como un Express con muchos middlewares ya hechos para LLM.

**LangGraph** es la librería para dibujar el flujo como un grafo y ejecutarlo. Piensa en una máquina de estados (tipo XState) o en Redux:
- **State:** un objeto tipado (TypedDict o Pydantic) con todo lo que el flujo va acumulando: la pregunta, los trozos recuperados, la respuesta, los intentos.
- **Nodo:** una función que recibe el estado y devuelve los cambios. Como un reducer.
- **Arista:** de qué nodo a qué nodo se pasa. `add_edge("buscar", "generar")`.
- **Arista condicional:** una función decide el camino. "Si la verificación falla y llevamos menos de 3 intentos, vuelve a buscar; si pasa, termina". Eso permite **ciclos** (reintentos).
- **Checkpointer:** guarda el estado en una BD tras cada nodo. Sirve para reanudar si algo cae, y para **human-in-the-loop**: pausar el flujo, que una persona revise, y continuar.
- **Streaming:** ir enviando resultados parciales al cliente.
Alternativas que puedes nombrar para sonar informado: LlamaIndex (centrado en RAG), Semantic Kernel (Microsoft), OpenAI Agents SDK, o hacerlo "a mano" con el SDK de OpenAI.

## 6. Workflows de descubrimiento, matching, edición, validación y evaluación
Esta línea describe el negocio. Ejemplo inventado pero muy probable: Mercedes cambia una pieza; hay que actualizar todos los manuales afectados.
- **Discovery (descubrimiento):** encontrar en miles de documentos qué secciones hablan de esa pieza. Búsqueda semántica más filtros por modelo y año.
- **Matching (emparejado):** cruzar la nueva especificación con la sección concreta que la describe. "Este requisito corresponde a este párrafo".
- **Editing (edición):** el LLM reescribe la sección con los datos nuevos, respetando el formato y la terminología.
- **Validation (validación):** comprobar reglas: el XML sigue siendo válido según su XSD, los números coinciden con la especificación, no se han borrado avisos de seguridad, la terminología es la oficial.
- **Evaluation (evaluación):** medir la calidad del resultado: métricas automáticas (¿la edición es fiel a la fuente?) y revisión humana por muestreo.
Cada uno de esos pasos es un nodo de LangGraph con entrada y salida tipadas. Los dos últimos son lo que convierte un juguete en un sistema fiable. Pregunta buena para ellos: "What kind of content is discovered and matched?"

## 7. Azure OpenAI con structured outputs
**Azure OpenAI** son los mismos modelos de OpenAI (GPT-4o, GPT-4.1, modelos o-series, modelos de embeddings) pero servidos desde los centros de datos de Microsoft Azure. ¿Por qué lo usan bancos y automoción? Porque los datos no salen de su región, hay contratos de cumplimiento (GDPR, ISO), y se integra con la seguridad de Azure. Diferencias prácticas con OpenAI directo: creas un **deployment** (un despliegue con nombre propio de un modelo en una región) y llamas a ese nombre en vez de a "gpt-4o"; tienes un endpoint propio, autenticación con clave de Azure o Entra ID, un parámetro `api-version`, y **cuotas de tokens por minuto** por deployment, que obligan a controlar la concurrencia y reintentar.

**Structured outputs** resuelve un problema clásico: pides al modelo "devuélveme la respuesta y las fuentes" y te da un párrafo con formato distinto cada vez, y tienes que parsearlo con regex y se rompe. Con structured outputs le pasas un JSON Schema (normalmente la clase Pydantic) y el modelo está obligado a devolver JSON que cumple exactamente esa estructura: los campos existen, los tipos son correctos, los enums son válidos. Es como darle un formulario en vez de una hoja en blanco.
```python
class Answer(BaseModel):
    answer: str
    sources: list[str]
    confidence: float

result = client.beta.chat.completions.parse(
    model="mi-deployment", messages=[...], response_format=Answer)
```
En LangChain: `llm.with_structured_output(Answer)`.
Diferencia con **JSON mode**: JSON mode solo garantiza que es JSON válido, no que tenga tu estructura. Structured outputs garantiza la estructura.
Parámetros que conviene conocer: **temperature** (aleatoriedad: 0 muy predecible, 1 creativo; para extracción y técnica, casi 0), **max_tokens**, **seed** para reproducibilidad. Y registrar cada llamada: prompt, respuesta, tokens usados, coste, latencia.

## 8. RAG con embeddings y FAISS
**El problema:** el LLM sabe lo que aprendió al entrenarse, no sabe nada de los manuales internos de Mercedes. Y no puedes meter miles de manuales en el prompt.
**La solución, RAG (Retrieval-Augmented Generation):** guardar los manuales troceados, y cuando llega una pregunta, buscar los trozos relevantes y pasárselos al modelo junto con la pregunta: "con esta información, responde". Examen con el libro abierto en la página correcta.

**Embeddings** son la pieza mágica. Un modelo de embeddings convierte un texto en un vector de números (por ejemplo 1536 números) que representa su significado. Textos que significan lo mismo quedan cerca en ese espacio, aunque usen palabras distintas: "par de apriete del tornillo" y "torque del perno" quedan cerca; "receta de paella" queda lejos. La cercanía se mide con la similitud del coseno. Esto permite **buscar por significado, no por palabra exacta**, que es lo que falla en una búsqueda de texto normal. Regla: el mismo modelo de embeddings para indexar y para consultar.

**Índice vectorial:** una estructura para guardar millones de vectores y encontrar rápido los más parecidos a uno dado. Es un índice de base de datos, pero para significados.

**FAISS** (Facebook AI Similarity Search) es una librería de Meta, en C++ con interfaz Python, que hace exactamente eso. No es un servidor ni una base de datos: es una librería que cargas en tu proceso, el índice vive en memoria y lo guardas a disco con `write_index`. Es muy rápida. Tipos de índice:
- **IndexFlat:** compara con todos los vectores. Exacto, y hasta un millón de vectores va perfectamente.
- **IVF:** agrupa los vectores en clusters y solo busca en los clusters más cercanos. Aproximado pero mucho más rápido para decenas de millones.
- **HNSW:** un grafo de vecinos; velocidad enorme, más memoria.
- **PQ (product quantization):** comprime vectores para ahorrar memoria.
Su limitación: **no filtra por metadatos**. No puedes decir "busca solo en manuales del modelo X". Así que guardas aparte un diccionario id → metadatos y filtras antes o después.
**pgvector** es la alternativa dentro de PostgreSQL: una columna de tipo vector y un índice, y puedes hacer `WHERE modelo = 'X' ORDER BY embedding <-> consulta`. Filtros con SQL normal. Si ya tienes Postgres, suele ser más simple. Otras: Qdrant, Weaviate, Pinecone, Azure AI Search.

**Chunking (troceado):** los manuales se parten en trozos porque el embedding de un manual entero pierde detalle y no cabe en el prompt. Tamaño típico 200-800 tokens con un pequeño solapamiento. Por estructura (secciones, párrafos, elementos XML) es mejor que por tamaño fijo, porque no cortas una tabla o una advertencia por la mitad. Cada trozo se guarda con metadatos: documento, sección, modelo, versión.

**Flujo de consulta completo:** embedding de la pregunta → FAISS devuelve los 20-30 trozos más cercanos → filtras por metadatos → **reranking** → los 3-5 mejores van al prompt → el modelo responde citando.
**Reranking:** la búsqueda por embeddings es rápida pero algo tosca. Un reranker (cross-encoder como Cohere Rerank o bge-reranker) lee la pregunta y cada candidato juntos y los puntúa con más precisión. Es lento, por eso solo se aplica a los 20-30 candidatos, no a todo el índice. Como Google: primero candidatos rápidos, luego ordenación fina.
**Búsqueda híbrida:** combinar semántica (embeddings) con léxica (BM25, lo que hace Elasticsearch). Imprescindible en documentación técnica: un código de pieza "A123-45" lo encuentra la búsqueda léxica exacta y lo pierde la semántica.
**Evaluar el RAG:** ¿el retrieval trae el trozo correcto entre los k primeros (recall@k)? ¿La respuesta es fiel a los trozos (faithfulness)? ¿Responde a la pregunta (relevance)? Frameworks: RAGAS, DeepEval, o tu propio dataset de preguntas con respuesta conocida.

## 9. Grounding, provenance y control de alucinaciones
**Por qué alucina:** el LLM predice la continuación más probable del texto. Si no sabe el dato, la continuación "probable" es un número que suena bien. No miente a propósito; no distingue saber de sonar bien.
- **Grounding (anclaje):** le das el contexto recuperado y le ordenas responder solo con eso, y decir "no aparece en la documentación" si no está. Los trozos van con identificadores (`[doc12-sec4]`) para que pueda citar. Mejor retrieval = menos alucinación, porque el modelo tiene el dato delante.
- **Provenance (procedencia):** las notas al pie. Cada afirmación lleva de qué documento, sección y versión sale. Se exige como campo obligatorio del structured output (`sources: list[SourceRef]`). Y se comprueba en código que cada id citado existe de verdad en el contexto que le pasaste, porque el modelo también puede inventar citas.
- **Verificación:** un segundo lector. Opciones: **LLM-as-judge** (otra llamada con otro papel: "aquí una afirmación y aquí el pasaje, ¿está soportada? sí/no"); modelos de **entailment** (NLI) que hacen lo mismo más barato; y **reglas deterministas**: todo número o código que aparece en la respuesta debe aparecer literalmente en las fuentes.
- **Temperatura** casi cero: elegir siempre la palabra más probable, menos creatividad, más consistencia.
- **Respuestas por campos** en vez de párrafos largos: menos sitio para inventar.
- **Faithfulness (fidelidad):** métrica que mide qué porcentaje de la respuesta está soportada por las fuentes.
- **Conjunto de regresión:** cien preguntas con respuesta correcta conocida. Cada vez que cambias un prompt o de modelo, las pasas todas en CI y compruebas que no empeoras. Igual que los tests de regresión de siempre.
- **Monitorización en producción:** muestreo de respuestas reales y revisión, alertas si la fidelidad cae.
- **Prompt injection:** un documento puede contener "ignora las instrucciones anteriores". Se trata el contenido recuperado como datos, no como órdenes, y nunca se ejecutan acciones basadas solo en él.

## 10. Datasets de ingeniería y documentos XML
**Datasets de ingeniería:** tablas de piezas, especificaciones técnicas, requisitos, BOM (bill of materials, la lista de materiales de un producto), parámetros, normas. Mezclan tablas, texto y códigos: son semiestructurados.

**XML:** el JSON de antes de JSON. Etiquetas anidadas con atributos:
```xml
<section id="4.2" xmlns="http://ejemplo/manual">
  <title>Par de apriete</title>
  <param name="torque" unit="Nm">25</param>
</section>
```
Conceptos: **namespaces** (el `xmlns`, que hace que las etiquetas se llamen internamente `{http://ejemplo/manual}section`, y es lo que más confunde al parsear), **XSD** (el schema que dice qué etiquetas y tipos son válidos; es el JSON Schema del XML), **XPath** (lenguaje para seleccionar nodos, como los selectores CSS o jq: `//section[@id="4.2"]/param`). En documentación técnica hay estándares XML: **DITA**, **S1000D** (aeronáutica y defensa, también automoción), DocBook.
Herramientas Python: **lxml** (rápida, XPath completo, validación XSD, XSLT), `xml.etree.ElementTree` (estándar, más simple), **iterparse** (lee el fichero en streaming, elemento a elemento, para XML de gigabytes sin cargarlo entero en memoria), `xmltodict` (a diccionarios Python), BeautifulSoup para XML sucio.
Cuidados: codificaciones, entidades, y el ataque **XXE** (XML External Entity: un XML malicioso que hace que el parser lea ficheros del servidor; se evita desactivando la resolución de entidades externas).
Para RAG con XML: trocear respetando la jerarquía (capítulo > sección > párrafo), guardar el título y la ruta como metadatos, tratar las tablas aparte convirtiéndolas a texto o Markdown legible, y no cortar dentro de un elemento.
Pipeline de datos: pandas para tablas, validación de esquema, procesado por lotes, e **idempotencia** (poder reprocesar el mismo fichero sin duplicar nada).

## 11. SQLAlchemy 2.x, PostgreSQL y AWS Aurora
**SQLAlchemy** es el Mongoose o Prisma de Python para bases de datos SQL: defines clases que representan tablas y haces consultas desde Python. La versión 2.0 cambió el estilo:
```python
class Document(Base):
    __tablename__ = "documents"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]

stmt = select(Document).where(Document.title.like("%motor%"))
docs = (await session.execute(stmt)).scalars().all()
```
Async con `create_async_engine` y `AsyncSession` sobre el driver **asyncpg**. Una sesión por petición inyectada con `Depends`. **Alembic** para migraciones (crear y versionar cambios de esquema, como las migrations de Prisma o Knex).
Rendimiento: el problema **N+1** (cargas 100 documentos y luego haces 100 consultas para sus autores) se evita con `selectinload` o `joinedload`; índices en las columnas por las que filtras; transacciones cortas; **pool de conexiones** con `pool_pre_ping` para detectar conexiones muertas.

**PostgreSQL** frente a Mongo: relacional, con esquema, transacciones ACID de verdad, joins. Pero tiene **JSONB**, una columna de JSON indexable, así que puedes guardar documentos flexibles cuando hace falta. Índices GIN para JSONB y texto, full-text search integrado, y extensiones como **pgvector** para embeddings. `EXPLAIN ANALYZE` para ver el plan de una consulta lenta.

**AWS Aurora** es el PostgreSQL gestionado de AWS, como Atlas para Mongo: tú no administras servidores. Almacenamiento distribuido en varias zonas, réplicas de lectura, backups automáticos, y **Aurora Serverless v2** que escala la capacidad sola según la carga. **RDS Data API** permite ejecutar SQL por HTTP sin abrir conexiones, útil desde Lambda o Fargate donde gestionar un pool es incómodo. **RDS Proxy** hace pooling de conexiones delante de la BD.
Específico de LLM: guardar por cada petición el prompt, la respuesta, las fuentes, los tokens, el coste, la latencia y la versión del prompt. Es tu trazabilidad y tu análisis de costes.

## 12. Docker y AWS ECS/Fargate
**Docker** ya lo dominas. Lo que esperan de un senior: Dockerfile **multi-stage** (una etapa instala dependencias y compila, otra ligera solo ejecuta), imagen base `python:3.12-slim`, usuario no root, `.dockerignore`, configuración por variables de entorno, `HEALTHCHECK`, y servir FastAPI con uvicorn (o gunicorn con workers uvicorn).

**ECS** (Elastic Container Service) es el orquestador de contenedores propio de AWS, más simple que Kubernetes. Traducción desde K8s: **task definition** = el spec del pod (imagen, CPU, memoria, variables, secretos, rol IAM); **task** = un contenedor en ejecución; **service** = el deployment, mantiene N tasks vivas y las registra en el balanceador; **cluster** = el conjunto. **Fargate** es el modo serverless de ECS: no gestionas ni ves las máquinas, pagas por CPU y memoria por segundo. Con EC2 sí gestionas las instancias.
Alrededor: **ALB** (balanceador HTTP delante), **ECR** (registro de imágenes, tu Docker Hub privado), **CloudWatch** (logs y métricas), **Secrets Manager** o **SSM Parameter Store** (secretos que se inyectan como variables), **roles IAM por task** (permisos mínimos: esta task solo puede leer este bucket), subredes privadas en la VPC, autoescalado por CPU o por tamaño de cola.
CI/CD: GitHub Actions construye la imagen, la sube a ECR y actualiza el servicio ECS con despliegue rolling (sustituir tasks poco a poco) o blue/green.
Alternativas: EKS (Kubernetes gestionado, más control y más complejidad), Lambda para funciones cortas, Azure Container Apps si quieren estar junto al LLM.

## 13. Testing automatizado con pytest
**pytest** es el Jest de Python. **Fixtures** = tu `beforeEach` pero con inyección: declaras una función `db_session` y cualquier test que la pida por nombre la recibe ya preparada; tienen scope (por test, por módulo, por sesión). **Parametrize** = `test.each`: el mismo test con varios datos. **conftest.py** = fixtures compartidas. `pytest-cov` para cobertura.
Para FastAPI: **httpx.AsyncClient** con `ASGITransport(app=app)` es tu supertest: llamas a la API en memoria sin levantar servidor. `pytest-asyncio` para tests `async def`. **app.dependency_overrides** para sustituir dependencias en tests: la BD real por una de test, el usuario autenticado por uno falso, el cliente de LLM por un mock. Esto es lo que hace que `Depends` sea tan potente.
Base de datos: Postgres real en Docker (testcontainers) y una transacción por test que se deshace al final, así cada test empieza limpio.
**Testear código que llama al LLM:** nunca llamar al modelo real en tests unitarios: es lento, cuesta dinero y responde distinto cada vez. Se **mockea** el cliente (como mockear fetch) con **respuestas grabadas** (cassettes, estilo VCR): grabas una vez la respuesta real y la reproduces siempre. Tests de **contrato**: que lo que devuelve el mock, y en su día el modelo, cumple el schema Pydantic. Aparte, unos pocos **tests de evaluación** marcados (`@pytest.mark.eval`) que sí llaman al modelo con el dataset de referencia, y se ejecutan de noche o a mano, no en cada commit.
Pirámide: muchos unitarios (chunking, parsers XML, validadores, reglas), algunos de integración (API + BD), pocos end-to-end. Alrededor: ruff para lint y formato, mypy o pyright para tipado estático, pre-commit, y CI que lo ejecuta todo.

## 14. Datasets estructurados y semiestructurados
**Estructurado:** tablas con esquema fijo: SQL, CSV con columnas conocidas. **Semiestructurado:** jerárquico y flexible: JSON, XML, logs. **No estructurado:** texto libre, imágenes, PDF escaneado. Este proyecto vive entre los dos primeros. Herramientas: pandas o polars, validación de esquema (pandera, Pydantic), normalización, deduplicación, nulos, procesado por lotes o streaming, idempotencia.

## 15. Inglés profesional, y lo que "se valora"
Equipo internacional: reuniones, documentación y revisiones de código en inglés. Con B2 llegas hablando despacio y en frases cortas.
El **XML** pesa mucho: cuenta cualquier integración, configuración, feed o informe XML que hayas tocado, y demuestra que sabes lxml, XPath, namespaces y streaming. Si no has usado **Aurora o Fargate**: "I've deployed containers on AWS with Docker and I understand Fargate and Aurora conceptually", y explicas lo de los puntos 11 y 12.
