# Cómo trabajar en este repositorio

## 1. Subirlo a GitHub por primera vez

La forma más simple, sin consola, es con **GitHub Desktop** (Windows o Mac).

1. Instalar [GitHub Desktop](https://desktop.github.com) e iniciar sesión.
2. Descomprimir el zip en una carpeta fija, por ejemplo `Documents\EMEC Proyectos 2026\arbol-emec-2026`. La carpeta ya trae Git inicializado y un primer commit.
3. En GitHub Desktop: **File → Add local repository…** y elegir esa carpeta.
4. Tocar **Publish repository**. Dejar marcado **Keep this code private**.
5. En github.com, en el repositorio, ir a **Settings → Collaborators** y sumar a cada persona del equipo.

Para cada compañero, la primera vez: **File → Clone repository…**, elegir `arbol-emec-2026` y una carpeta local.

## 2. El día a día

1. **Antes de empezar:** tocar **Fetch origin** y después **Pull** para traer lo último.
2. **Trabajar normal:** abrir los PDF y DXF, reemplazar archivos, editar los `.md`.
3. **Al terminar:**
   - En GitHub Desktop aparecen los archivos cambiados.
   - Escribir un resumen corto en *Summary* (por ejemplo: `Ola: plantillas M2 corregidas (v3)`).
   - Tocar **Commit to main** y después **Push origin**.
4. **Anotar el cambio en `CHANGELOG.md`.** Si cambió una decisión, actualizar también `MEMORIA_DEL_PROYECTO.md` y el README de la carpeta.

> **Para no pisarse:** si dos personas tocan el mismo archivo binario (PDF, DXF o Excel), Git no puede mezclarlos. Avísense antes de editar el mismo archivo. Los `.md` sí se mezclan solos la mayoría de las veces.

## 3. Archivos grandes

- **Límite de GitHub:** 100 MB por archivo. Hoy el repositorio pesa unos 18 MB y el archivo más grande tiene 4,6 MB.
- **Archivos pesados:** para SolidWorks, renders o `.blend`, usar **Git LFS** o dejarlos en Drive con el link en el README de la carpeta.
- **Git LFS en GitHub Desktop:** se activa solo cuando el repositorio tiene `.gitattributes` con reglas `filter=lfs`. Hay un ejemplo comentado en el `.gitattributes` de este repositorio.

## 4. Qué no subir

- Planillas con datos personales o precios que no deban circular.
- Contraseñas o tokens.
- Archivos temporales: `~$*.xlsx`, `*.bak`, `*.SLDPRT.bak`, `Thumbs.db`. Ya están en `.gitignore`.

## 5. Trabajar con Claude (u otra IA)

La memoria del proyecto está en archivos y no en los chats, así que cualquier conversación nueva puede retomar el trabajo.

1. **Dale contexto:** al empezar, pasale `MEMORIA_DEL_PROYECTO.md`, `NOMENCLATURA.md`, `PENDIENTES.md` y el README de la carpeta del frente. Si podés, también el Documento clave.
2. **Pedile que respete las decisiones vigentes y la nomenclatura**, y que te avise si algo contradice la memoria.
3. **Antes de cerrar la conversación,** pedile:
   > "Resumí lo que cambió hoy en formato de línea de CHANGELOG, y decime qué líneas de MEMORIA_DEL_PROYECTO.md, PENDIENTES.md y del README de la carpeta hay que actualizar."
4. **Guardá en el repositorio** los archivos que produjo, en su carpeta, y hacé commit.

En claude.ai, el proyecto **"EMEC - Árbol de Navidad 2026"** tiene copia de la memoria y del índice, así que las conversaciones dentro de ese proyecto ya los ven.

## 6. Versiones

- **Archivos del proyecto:** cuando sale una versión nueva, se reemplaza el archivo en su carpeta (subiendo `vN` en el nombre si corresponde). No hace falta guardar la vieja, porque Git la conserva.
- **Hitos:** para entregas importantes (por ejemplo, "lo que se mandó al taller"), crear un *tag* en GitHub (`taller-2026-12-01`) o una *release*. Así se puede volver a ver exactamente qué se entregó.
