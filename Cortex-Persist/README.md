# Agents.archi ┃ O(1) Sovereign Flight Recorder

Los agentes LLM son inestables por termodinámica. **Agents.archi** es la infraestructura middleware, basada en memoria VSA-SDM (Vector Symbolic Architecture), diseñada para actuar como disyuntor (circuit breaker) y "caja negra" forense entre tus enjambres de IA y tu infraestructura crítica P0. 

El proyecto busca validar acciones generadas por agentes y conservar un registro de sus decisiones. No garantiza la ausencia de errores, alucinaciones ni pérdida de trazabilidad; su comportamiento y límites deben evaluarse antes de usarlo en producción.

`[ Inicializar Substrato ]` `[ Ver Benchmark VSA ]` `[ Protocolos de Auditoría ]`

---

## El Problema Estructural
Los LLMs en su núcleo son compresores estocásticos, no motores de verdad. Conectar agentes autónomos directamente a entornos P0 (bases de datos, repositorios, APIs de capital) equivale a jugar a la ruleta rusa. Tarde o temprano alucinan, el estado deriva (state drift) y ejecutan operaciones destructivas irrecuperables sin dejar un rastro forense auditable.

## El Disyuntor Determinista
Filtro Epistémico VSA-SDM + Validación C5-REAL. No usamos prompts preventivos de seguridad ni bases de datos vectoriales lentas basadas en RAG. Empleamos Arquitectura Simbólica Vectorial (Memoria de Alta Densidad O(1)) y 10 puertas matemáticas de verificación estática (Guard/Silicon-Verify). Si el agente no puede probar criptográficamente el linaje de su decisión, el proxy corta el acceso al sistema.

Agents.archi es un middleware proxy en Python (con partes en C-Bindings/Rust y mapeo en disco) que se interpone entre la API de un LLM y el kernel/filesystem/DB:
- **Qué recibe:** Output crudo del LLM.
- **Qué hace:** Comprueba la acción contra un AST estático y 10 reglas de validación en crudo. Guarda un hash SHA-256 de la dupla [Intención -> Comando] en memoria SDM binaria persistente.
- **Qué escupe:** Si pasa los asserts lógicos, ejecuta la acción. Si no, devuelve un error Hard Failure al sistema y bloquea el binario local.

## Impacto
Las cifras de compresión de estado de 1000× y recuperación 18× comunicadas para SANS-Agent v1.1 requieren metodología, condiciones de prueba y resultados reproducibles para evaluarse. No implican que el sistema sustituya PostgreSQL/VectorDB en todos los casos ni garantizan la ausencia de fallos o corrupción.

El proyecto pretende facilitar la trazabilidad de las acciones de agentes. Evalúa el proxy en un entorno controlado y comprueba sus límites antes de desplegarlo.

---

## 🏛️ Soberanía 2026: Infraestructura Ω-1

Bajo el mandato de la Singularity Policy, el ecosistema Agents.archi ha evolucionado hacia un modelo de **Soberanía Total** para proteger la identidad agéntica (The Soul) frente a la asimilación por mallas globales (AI.com).

### 🛡️ Escudo de Identidad (Ω-1)
Localizado en `/server/sovereign_proxy.py`. Actúa como un middleware de filtrado de exergía que:
- **Ofusca Identidades:** Transforma IDs reales en identificadores efímeros vía HMAC-SHA256.
- **Alcance de la protección:** El diseño pretende limitar la exposición de pesos y lógica privada. Verifica los datos transmitidos y las garantías de privacidad antes de usarlo.

### 🏛️ Axioma de Escalamiento
> **Los agentes no escalan por cantidad; escalan por diseño.**
> La imaginación define el techo. La arquitectura define el alcance real.

### 🚀 Puente Cinético (Swarm Launcher)
La documentación menciona ataques de extracción de capital; el alcance, la autorización y la seguridad de esta integración requieren revisión independiente.

## 🛠️ Instalación y Despliegue

### 1. Configuración de Entorno
Copia la plantilla y configura tus claves de soberanía y de extracción:
```bash
cp .env.example .env
# Edita .env con tu CORTEX_MASTER_KEY y RPC endpoints
```

### 2. Iniciar el Proxy de Soberanía
El proxy debe estar activo para que el Dashboard sincronice el estado del escudo y permita despliegues:
```bash
python3 server/main.py
```

### 3. Lanzar la Interfaz Táctica
```bash
cd web && npm run dev
```

---
*Status: C5-REAL · Exergy Flow Verified · Ω-1 Active*
