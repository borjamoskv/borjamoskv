# ARCHITECTURE

> **Topology:** Internal node mapping and dependency structures.


## Mapa del repositorio

Inventario de orientación revisado sobre `9a710a2` el 23 de diciembre de 2026. La raíz reúne varias funciones; este mapa no demuestra que todos los archivos estén activos o desplegados.

### Perfil y recursos

[README.md](../README.md) es la superficie del perfil de GitHub. [assets/](../assets/) reúne recursos y otros artefactos; en la raíz también están [banner.png](../banner.png), [banner_animated.svg](../banner_animated.svg) y [divider.svg](../divider.svg). El [diseño del perfil](profile-design.md) documenta esa superficie.

### Galería y proyecto

[galeria-virtual.html](../galeria-virtual.html) contiene la galería 3D; [vercel.json](../vercel.json) es configuración de Vercel. [Cortex-Persist/](../Cortex-Persist/) contiene un proyecto con su propio [README](../Cortex-Persist/README.md), distinto del perfil.

### Automatización y verificación

[.github/workflows/](../.github/workflows/) contiene automatizaciones. [profile-agent.yml](../.github/workflows/profile-agent.yml) comprueba rutas del perfil. [swarm100-ledger.yml](../.github/workflows/swarm100-ledger.yml) está configurado para generar y hacer commit de [FLEET_LEDGER.md](../FLEET_LEDGER.md) semanalmente; su configuración no garantiza que haya ejecutado. [tests/](../tests/) reúne pruebas. En la raíz están también [verify.sh](../verify.sh), [sync_ontology.py](../sync_ontology.py) y [cortex-ontology.yaml](../cortex-ontology.yaml).

### Documentación y gobierno

[TECHNICAL_SPEC.md](TECHNICAL_SPEC.md) y [threat-model.md](threat-model.md) tienen alcance distinto de [profile-design.md](profile-design.md). En la raíz permanecen [SECURITY.md](../SECURITY.md), [VERIFICATION.md](../VERIFICATION.md), [CHANGELOG.md](../CHANGELOG.md), [LICENSE.md](../LICENSE.md), [AGENTS.md](../AGENTS.md) y [CODEOWNERS](../CODEOWNERS), además de `.gitignore` y `.gitattributes`.

## Orden gradual

Antes de mover o retirar archivos, comprobar referencias en el README, la galería, pruebas, configuración de despliegue y workflows. En particular, trasladar el ledger requiere actualizar su workflow y comprobar sus consumidores. Separar cambios por función, conservar enlaces y verificar las rutas afectadas antes de fusionar. La ubicación futura de Cortex-Persist y la galería queda por decidir; este inventario no mueve ni elimina archivos.
