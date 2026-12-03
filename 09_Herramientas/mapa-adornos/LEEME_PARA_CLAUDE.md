# Mapa de adornos EMEC: traspaso para otro Claude

Es un artefacto para reubicar los 77 adornos del árbol EMEC 2026 sobre las caras de los 5 módulos. Tiene una vista 2D para editar y una vista 3D para mirar. Leé este archivo entero antes de tocar algo.

## Datos del artefacto

| | |
|---|---|
| Título | Mapa de adornos EMEC |
| Link | https://claude.ai/artifact/KM6go1PYV8zYqRHVQJkpFC |
| Slug | `9492e01d-f78b-432d-bb88-36576d7103fb` |
| Carpeta en claude.ai | "Árbol EMEC 2026" |
| Archivos publicados | `index.html` (página y lógica) y `data.json` (geometría, siluetas, diseños, adornos y posiciones de partida) |
| Capacidades | `db` (mapa compartido), `user` y `downloads` (CSV y láminas SVG) |
| Fuentes en este proyecto | `herramientas/mapa-adornos/index.html`, `data.json` y `scripts/` |

## Qué hace
- **2D:** para cada módulo muestra las 4 caras desplegadas en verdadera magnitud, con las tablas y la ola v2 de fondo (no se editan) y la guirnalda sobre la línea de la ola. Los adornos se arrastran dentro de una cara, a otra cara o a la bandeja. También se pueden ubicar con un toque: se toca un adorno de la bandeja y después el lugar en la cara.
- **3D:** el árbol entero (three.js r128) con los adornos texturizados. Al tocar un adorno en el 3D, se selecciona.
- **Ficha de cada adorno:** módulo, cara, x y altura en mm, giro, diseño (cuando hay variantes) y color de pintura (por defecto, el del informe de pintura).
- **Giro:** se aplica alrededor del centro de la silueta, en grados (positivo = antihorario mirando la cara desde afuera, entre −180 y 180). Se controla con los botones de 15° o la tecla R (Shift+R gira al otro lado). Los avisos usan el rectángulo de la silueta ya girada.
- **Avisos:** se sale de la cara (con 30 mm de margen), se superpone con otro, lo cruza la guirnalda o queda sobre un fondo de su mismo color.
- **Lista numerada:** por módulo, cara, altura y posición. Se exporta como CSV o como SVG de 20 caras.

## Modelo de datos
- **Coordenadas por adorno:** `[módulo 1..5, cara 'A'..'D', x, y]` en mm.
  - `x` se mide desde el eje de la cara, positivo hacia la derecha mirando desde afuera.
  - `y` se mide sobre la cara inclinada, desde el borde de abajo del módulo hasta la base del adorno (el centro de abajo de su silueta).
- **Cómo se orientan las caras:** la cara A mira a 90° en el M1, el M3 y el M5, y a 45° en el M2 y el M4. A la derecha de A siguen D, C y B (ver `NOMENCLATURA.md` del repo).
- **Mapa compartido:** un solo documento de la base, `mapa/v2`, con estos campos:
  ```
  { p: {id: [m,f,x,y]}, c: {id: color}, v: {id: diseño}, r: {id: giro en grados}, by: <id del navegador>, at: <ms> }
  ```
  Los adornos que no están en `p` están en la bandeja.
- **`data.json`:**
  - `faces[1..5]`: medidas, polígono de la ola, tablas y curva de la guirnalda (`wave`, en muestras cada 25 mm).
  - `shapes[nombre]`: silueta en mm y `art[variante]`, con los paths SVG del diseño.
  - `items`: los 77 adornos, con id, forma, etiqueta, familia, color del informe y variante.
  - `seed`: las posiciones del mapa anterior (PDF "Adornos_Arbol_EMEC").
- **localStorage:** guarda una copia por navegador en `mapaAdornosEMEC2`.

## De dónde salen los datos (no inventar)
- **Siluetas y diseños:** de los archivos finales de Illustrator, "Adornos Iconos de Córdoba.ai" y "Adornos tanda 1 tanda 2 desarrollo.ai". Las siluetas son las formas marrones, en escala 1:1 (pt ÷ 2,8346 = mm). La Municipalidad está reducida al 87 %, como en el corte.
- **Cantidades y colores:** del "Informe pintura producción adornos A3" (01/12). Son 77 piezas: 25 blancas, 26 amarillas, 13 rojas, 12 verdes y 1 negra.
- **Caras, tablas y ola:** del "Kit ola operarios", páginas 2, 6, 9, 12 y 15.
- **Posiciones de partida:** del PDF "Adornos_Arbol_EMEC", página 4. Se adaptaron al juego vigente: las esferas rojas van donde estaban las esferas con copo de nieve, los pinos donde estaban los copos de nieve, y los íconos nuevos en los lugares de los que se eliminaron.
- **Scripts para regenerar `data.json`:** están en `scripts/`. Usan pymupdf, shapely y ezdxf. Las rutas de entrada están escritas dentro de cada script: ajustalas antes de usarlos.

## Reglas para modificarlo
1. **No pisar el mapa del equipo.** El documento `mapa/v2` es el trabajo de las personas. No escribirlo con `db_write` salvo que lo pidan. Para leerlo, usar `db_get`.
2. **La base entrega los datos congelados** (`Object.freeze`). Cualquier dato que llegue por `onSnapshot` se clona antes de usarlo (`JSON.parse(JSON.stringify(...))`). Si no, todo cambio posterior se pierde en silencio. Ya pasó: fue el error del 02/12.
3. **El eco del propio guardado se ignora.** Se ignoran los snapshots con `by === CLIENT` y los que llegan mientras hay cambios locales sin confirmar (`ackRev < rev`).
4. **El arrastre usa captura de puntero en `body`** y se cierra solo si el mouse se suelta fuera del marco (`buttons === 0`). No volver a dibujar el elemento capturado durante el arrastre.
5. **Para cambiar ids de adornos o la forma del documento**, usar un documento nuevo (por ejemplo `mapa/v3`) y migrar desde `mapa/v2`.
6. **Cómo publicar:**
   - Leer antes la versión publicada (`get_artifact` o `list_files`), editar y publicar con `publish_files` en modo `patch` y `base_version`.
   - Si no sos el dueño, usar `edit_version` o `publish_version` sobre `index.html`. Solo el dueño puede cambiar `data.json`.
7. **Botones de pestañas:** los de módulo llevan `data-m` y los de cara (`#ftabs`) llevan la clase `fsel`. En el clic, la cara se resuelve primero (el 03/12, un botón de cara tomado como módulo rompía la vista ampliada).
8. **Probar en el visor real antes de entregar:** con la skill de emulador de artefactos, o al menos simulando una base con datos congelados. Comprobar que se puede arrastrar, escribir coordenadas, cambiar de cara, ubicar desde la bandeja y deshacer.
9. **Estilo del equipo:** tipografía Maven Pro, paleta EMEC y textos en castellano rioplatense.

## Recomendaciones y pendientes
- Las recomendaciones de diseño se anotan en `herramientas/mapa-adornos/RECOMENDACIONES.md` de este proyecto: fecha, quién, qué y por qué. No van dentro del mapa.
- Si piden que las notas se vean dentro del artefacto, sumar una colección `notas/<id>` en la base y mostrarla en la ficha del adorno.
- Pendientes conocidos:
  - Al 03/12 a la mañana, 12 de las 77 piezas seguían en la bandeja: Faro, Bandoneón, Municipalidad 1, Campana 709-04, una esfera amarilla, una roja y 6 estrellas. Para ver cuáles, usar `db_get` sobre `mapa/v2`: son los ids de `items` que no figuran en `p`.
  - La silueta de AMO CBA y la de la Campana 506 de las tandas CNC eran aproximadas. Con los archivos `.ai` quedaron reemplazadas por las reales.
  - Todavía faltan los vinilos de los íconos de Córdoba (frente 05 · Adornos).
