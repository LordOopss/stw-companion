<div align="center">
  <img src="icon-192.png" width="96" alt="STW Companion logo">
  <h1>STW Companion</h1>
  <p><strong>Mission Radar · Resource Atlas · Solo Storm Shield Defense</strong></p>
  <p>Tu centro de operaciones para Fortnite: Save the World.</p>
  <a href="https://lordoopss.github.io/stw-companion/"><strong>▶ ABRIR STW COMPANION</strong></a>
  <br><br>
  <a href="https://github.com/LordOopss/stw-companion/actions/workflows/pages.yml"><img src="https://github.com/LordOopss/stw-companion/actions/workflows/pages.yml/badge.svg" alt="Estado de publicación"></a>
  <p><code>GitHub Pages</code> · <code>PWA</code> · <code>Daily Rotation</code> · <code>ES / EN</code></p>
</div>

---

## Sobre el proyecto

**STW Companion** es una herramienta web de consulta no oficial para jugadores de Save the World. Reúne las misiones activas, recompensas de interés, ingredientes de fabricación, materiales de progresión y estrategias para defender el Storm Shield en solitario.

Los nombres de recursos, esquemas, regiones y misiones se mantienen en inglés para facilitar su identificación dentro del juego; las explicaciones y recomendaciones están en español. No requiere iniciar sesión en Epic Games ni conectar tu cuenta de Fortnite.

## Explora la herramienta

Cada módulo dispone de su propia página, navegación lateral y vistas interactivas, con una identidad cromática diferenciada.

| Módulo | Qué encontrarás |
| --- | --- |
| [Mission Radar](https://lordoopss.github.io/stw-companion/) | Rotación diaria, filtros por región, Power Level, dificultad y recompensas; misiones recomendadas y seguimiento local. |
| [Resource Atlas](https://lordoopss.github.io/stw-companion/ingredientes.html) | Atlas visual de ingredientes, niveles de estrellas, fuentes de obtención, biomas, usos y rutas de farmeo. |
| [Progression Resources](https://lordoopss.github.io/stw-companion/recursos.html) | Materiales de evolución, PERK-UP!, RE-PERK!, Flux, supercargadores, monedas y recursos de progresión. |
| [Solo SSD Guide](https://lordoopss.github.io/stw-companion/defensa.html) | Preparación, túneles de trampas, esquemas prioritarios, ventajas, héroes, armas y estrategias por región. |
| [Sources](https://lordoopss.github.io/stw-companion/fuentes.html) | Fuentes de consulta, enlaces a bases de datos y referencias del juego. |

## Mission Radar

Consulta el mapa de misiones sin abrir Fortnite y decide qué merece tu tiempo.

- **Regiones:** Stonewood, Plankerton, Canny Valley, Twine Peaks, Ventures y Events.
- **Recompensas:** Pure Drop of Rain, materiales de evolución, PERK-UP!, esquemas, héroes, Gold y otras recompensas disponibles.
- **Filtros:** nivel de poder máximo, búsqueda, modo 4-player, alertas y orden por prioridad.
- **Seguimiento:** marca misiones completadas y ocúltalas de la lista. Las marcas se guardan en tu navegador y no modifican el juego.
- **Fuentes externas:** consulta los destacados de PennyDB y accede a las herramientas de FortniteDB.

> [!NOTE]
> La disponibilidad de V-Bucks depende de la elegibilidad de la cuenta. Los paquetes de recompensas pueden representar multiplicadores o conjuntos de objetos, no cantidades finales garantizadas. Verifica siempre la misión en Fortnite.

## Resource Atlas & Progression

El catálogo reúne **88 fichas** entre ingredientes y recursos de progresión. Cada ficha incluye nombre, referencia visual cuando está disponible, ubicación, método de obtención, utilidad y recomendaciones. Puedes buscar, filtrar, guardar favoritos y consultar rutas de farmeo para preparar tus próximas defensas.

## Solo Storm Shield Defense

Una guía práctica para defender tu escudo sin depender de otros jugadores:

- Lista de preparación interactiva y planificación por región.
- Diagramas de túneles, distribución de trampas y alturas de colocación.
- Prioridades de mejora de schematics y sus perks.
- Opciones de Constructor, B.A.S.E., armas de emergencia y héroes de farmeo.
- Consejos sobre elementos, materiales de construcción, enemigos y supervivencia durante las oleadas.

Las estrategias se adaptan al terreno, el nivel de poder y los esquemas que tengas desbloqueados. No constituyen una garantía de defensa AFK.

## Rotación y actualización automática

| Proceso | Frecuencia |
| --- | --- |
| Consulta de misiones desde el navegador | Al abrir la web y cada 15 minutos en primer plano |
| Copia estática de la rotación en GitHub Pages | Diariamente a las 00:17 UTC (7:17 p. m. en Colombia) |
| Actualización manual | Botón **Actualizar ahora** |
| Publicación del sitio | GitHub Actions, al cambiar la rama main o mediante ejecución manual |

La API de **SlurpDB** proporciona el tablero de misiones. El workflow valida la fecha y vigencia de los datos, genera una copia de respaldo y publica el sitio. Si la API no responde, el radar puede recuperar la última rotación disponible y señalar si está vencida; un fallo en una actualización programada conserva el último despliegue correcto. GitHub Actions puede retrasar las ejecuciones programadas o suspenderlas por inactividad.

## Instala STW Companion

La aplicación es una **Progressive Web App (PWA)**. Puedes abrirla en una ventana independiente, sin descargar un ejecutable ni instalar software adicional.

1. Abre [STW Companion](https://lordoopss.github.io/stw-companion/) desde Chrome o Microsoft Edge.
2. Selecciona la opción de instalar sitio como aplicación, si está disponible en tu navegador.
3. Accede desde el escritorio, el menú Inicio o la barra de tareas.

También puedes añadirla a la pantalla de inicio en dispositivos móviles compatibles. La guía se puede consultar con su caché disponible; las misiones recientes necesitan internet.

## Desarrollo local

El proyecto utiliza HTML, CSS y JavaScript sin frameworks, Python para normalizar la rotación y GitHub Actions para el despliegue.

```bash
git clone https://github.com/LordOopss/stw-companion.git
cd stw-companion
python3 -m http.server 8000
```

Abre http://localhost:8000/. Para descargar una rotación nueva manualmente, ejecuta `python3 scripts/refresh_rotation.py` (requiere Python 3, curl y acceso a la API pública). En Windows también está disponible el archivo `Abrir_STW_Radar.bat` para abrir el paquete local.

```text
stw-companion/
├── index.html                 # Mission Radar
├── ingredientes.html          # Catálogo, atlas y biomas
├── recursos.html              # Progresión y farmeo
├── defensa.html               # Guía SSD en solitario
├── fuentes.html               # Referencias y créditos
├── app.css                    # Sistema visual compartido
├── rotation.json              # Datos de respaldo del radar
├── manifest.webmanifest       # Configuración PWA
├── sw.js                      # Service worker y caché
├── icon-192.png
├── icon-512.png
├── Abrir_STW_Radar.bat         # Lanzador local para Windows
├── scripts/
│   └── refresh_rotation.py    # Descarga y valida las misiones
└── .github/workflows/
    └── pages.yml              # Publicación y actualización diaria
```

## Fuentes y créditos

| Fuente | Uso |
| --- | --- |
| [SlurpDB](https://slurpdb.com/developers/reference/stw) | API pública de misiones y copia de la rotación. |
| [PennyDB](https://beta.pennydb.net/) | Destacados cuando su consulta está disponible, base de datos y referencias de esquemas. |
| [FortniteDB](https://fortnitedb.com/) | Enlaces directos a Mission Finder, Power Hour, builds y recompensas destacadas. No se extrae automáticamente por restricciones de acceso. |
| [Epic Games](https://www.fortnite.com/) | Documentación y mecánicas del juego. |

Las imágenes y marcas de Fortnite pertenecen a sus respectivos titulares. STW Companion es un proyecto no oficial, independiente de Epic Games. Las fuentes gráficas y referencias específicas están vinculadas dentro de la guía.

## Contacto y mejoras

¿Encontraste un dato incorrecto, una recompensa mal clasificada o una sugerencia para mejorar el radar? Abre un [issue](https://github.com/LordOopss/stw-companion/issues).

---

<div align="center">
  <strong>STW Companion</strong> · Developed by <a href="https://github.com/LordOopss">LordOopss</a>
  <br>Farm smarter. Build better. Survive the storm.
</div>
