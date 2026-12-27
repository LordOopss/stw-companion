# STW Companion — Mission Radar
Centro de consulta no oficial de Fortnite: Save the World. Nombres de objetos, regiones y esquemas en inglés; explicaciones en español.

## Publicar gratis en GitHub Pages

1. Crea un repositorio **público** nuevo llamado `stw-companion` (GitHub Free).
2. Extrae el ZIP y sube el contenido completo a la raíz de la rama `main`, incluidos `.github/workflows/pages.yml`, `scripts/refresh_rotation.py` y `rotation.json`.
   Si subes por Git, utiliza una cuenta con permiso para modificar workflows; no pegues tokens en el repositorio.
3. Abre **Settings → Pages**. En **Build and deployment → Source**, selecciona **GitHub Actions** (no Deploy from a branch).
4. En **Actions → Publish STW Companion**, usa **Run workflow** si el primer despliegue no aparece. Espera que los jobs `build` y `deploy` terminen.
5. El resultado aparecerá en Settings → Pages. Normalmente la URL es `https://TU-USUARIO.github.io/stw-companion/`.

El workflow se ejecuta ante cambios en main, manualmente, y todos los días a las **00:17 UTC / 7:17 p. m. Colombia**. GitHub puede retrasar o desactivar ejecuciones programadas de repositorios inactivos. No se necesita una cuenta de Epic, API key o servidor externo.

## Qué se publica
- Mission Radar: misiones por región, PL, recompensa, tipo de misión y alertas.
- Catálogos de ingredientes y recursos de progresión (88 fichas).
- Tutorial Solo Storm Shield Defense (trampas, armas, héroes y farmeo).
- PWA instalable, caché sin conexión para la guía, preferencias y marcas locales.
- `rotation.json`: una copia normalizada de la rotación pública, actualizada en cada despliegue diario.
- No se incluye la captura de inventario personal ni sus cantidades. Los cuatro iconos que dependían de esa captura se sustituyen por símbolos orientativos.

## Instalación en Windows o Android
Abre la URL HTTPS publicada y utiliza «Instalar aplicación» cuando el navegador lo permita, o el menú de instalación de Edge/Chrome. La app instalada requiere conexión para datos recientes, pero la guía se conserva en caché. No es un ejecutable nativo.
Para probar el paquete local sin instalarlo, extrae todo y ejecuta `Abrir_STW_Radar.bat` (Windows) o abre `index.html`.

## Actualización y fuentes
- SlurpDB: https://slurpdb.com/developers/reference/stw — API pública de misiones; fuente del tablero y de la copia diaria.
- PennyDB: https://beta.pennydb.net/ — consulta del resumen público de recompensas cuando su HTML y CORS lo permiten; enlaces originales a misiones y catálogo.
- FortniteDB: https://fortnitedb.com/ — enlaces originales a Power Hour, Mission Finder, esquemas y builds. No se automatiza la extracción porque las pruebas devolvieron HTTP 403.
- El navegador consulta directamente SlurpDB cada 15 minutos en primer plano y al abrir. Si falla, utiliza la copia de GitHub Pages o la última rotación local y marca datos vencidos.
- En un fallo programado de la API, el workflow mantiene el último despliegue y no publica una rotación falsa.
- Las marcas de completado no modifican Fortnite y no se sincronizan entre dispositivos.
- Las imágenes de referencia pertenecen a sus respectivos titulares. Verifica las condiciones de uso antes de una redistribución pública.

## Desarrollo
```bash
python3 scripts/refresh_rotation.py
python3 -m http.server 8000
```
Abre http://localhost:8000/ en el navegador. El script solo consulta una API pública y escribe rotation.json cuando recibe una rotación vigente.
