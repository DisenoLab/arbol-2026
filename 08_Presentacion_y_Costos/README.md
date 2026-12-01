# 08 · Presentación, renders y costos

La presentación es para los superiores de la EMEC. Hay una **versión impresa**, la lámina A3, y una **interactiva**, el visor 3D. Lo que está publicado online figura en `../ARTEFACTOS.md`.

## Presentación

- **"Árbol de Navidad EMEC · Presentación A3"**, en Claude Design. Son 8 láminas; entre ellas están:
  - 02 · Datos (6 tarjetas)
  - 03 · Elementos del árbol
  - 04 · Día y noche
  - 05 · Íconos de Córdoba
  - 07 · Armado
  - 08 · Mejoras y beneficios
- **Estilo del equipo:** tipografía Maven Pro en todos sus espesores, la paleta EMEC y el rótulo inferior de RECURSOS_EMEC.
- **Datos que muestra la presentación** (hay que revisarlos contra lo vigente antes de volver a imprimir):
  - 10 m de alto, 11,06 m con la estrella (el informe actual dice unos 11,7 m);
  - 6 × 6 m de base;
  - unos 1.530 kg de material recuperado;
  - 100 % del recubrimiento y 73 % de la estructura de material recuperado.
- **Renders:** no se vuelven a renderizar. Las imágenes se mejoran a partir de capturas.

## Renders (Blender)

Están en la PC de diseño, en `arbol_emec/render/`. Se hicieron con Blender 5.3 y el add-on MCP de Blender Lab.

| Archivo | Qué hace |
|---|---|
| `construir_arbol_blender.py` | Arma el árbol, los adornos, las luces y el espacio de interacción |
| `construir_entorno_cordoba.py` | Arma el entorno de Plaza San Martín: Catedral, Cabildo, calle lateral, faroles y adoquín |
| `iluminacion.py` | Configura la iluminación de día y de noche |
| `render_todo.py` | Pone en cola 19 renders; salen en `out/final/` |

> Si querés versionarlos acá, copiá los `.py` a `08_Presentacion_y_Costos/render/`. Las imágenes finales (PNG o JPG) también se pueden subir. Los `.blend` y los HDRI conviene dejarlos en Drive.

## Costos

- **Planilla oficial: "COSTOS ARBOL NAVIDAD".** **No se modifica:** cualquier cambio se describe y se acuerda antes.
- **Detalle generado:** `Costos_Arbol_EMEC_detalle.xlsx`, en la PC, carpeta `salida/`. Da estos valores:
  - árbol: $5,64 M;
  - espacio de interacción (opcional): $0,93 M;
  - valor del material recuperado: $5,39 M.

  No incluye mano de obra. La hidrogrúa y el transporte los pone la municipalidad.

> Copiá acá la planilla oficial (o un PDF exportado) cuando quieran que quede en la memoria del proyecto.
