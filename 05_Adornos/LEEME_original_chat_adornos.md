# Adornos para el Árbol de Navidad · EMEC (BioCórdoba)

Resumen del proyecto y guía de los archivos finales. Actualizado al 01-12-2026.

Adornos grandes de **MDF recuperado** cortados en **router CNC**, pintados con **esmalte sintético** (color de base) y decorados con **vinilo de corte** en colores planos (los detalles). Hay dos familias de adornos: los **navideños** (regalos, campanas, esferas, pinos, estrellas, bastones) y los **íconos de Córdoba**.

---

## 1. Criterios generales (aplican a todo)

- **Material:** retazos de MDF de **1100 × 370 mm** y **1100 × 335 mm**.
- **División:** toda pieza que no entra en un retazo se parte **al medio con corte horizontal**: mitad **A abajo** y **B arriba**. Las mitades **no se giran ni se encastran**, aunque se use más material. Las mitades se unen por detrás (las uniones se hacen en otro material, no van en el archivo de corte).
- **Formato de los DXF de corte CNC:**
  - Grilla de 3 columnas, en orden de lectura.
  - Capas: `CORTE` (piezas), `RETAZO` (recuadro de cada retazo) y `TEXTOS` (número de retazo, medida y piezas, por ej. `RETAZO 01 - 1100x370 - Kempes A`).
  - Siempre se entrega también la versión **`_SOLO_CORTE`**, sin recuadros ni textos, para mandar directo al router.
- **Colores de vinilo disponibles:** saturados. Blanco, negro, amarillo brillante, rojo, celeste y verde (el choripán suma verde claro y naranja). Los tonos crema o maíz se reemplazan por blanco y amarillo.

---

## 2. Íconos de Córdoba

**15 íconos, 1 de cada uno:** Kempes, Rueda, Centro Cívico (Panal), Faro del Bicentenario, Catedral, AMO CBA, Fernet, Arco, Cabildo, Choripán, Bandera, Córdoba Capital, Sierras, Bandoneón y Municipalidad.

- **Municipalidad:** reducida al **87 %** para que salga en 2 mitades: **107,5 × 35 cm**. En el árbol van **2 Municipalidades** (ojo: el archivo de corte tiene 1, hay que cortarla dos veces).
- **Catedral (aprobada):** 3 puertas en arco, reloj en la torre izquierda, 4 ventanas con campana, flor de 4 puntas en cada torre y la figura central. Se mantiene la cruz.
- **Cabildo (aprobado):** base original + 6 jarrones arriba; arcos de la recova más grandes que las ventanas de arriba.
- **Choripán (final):** vista lateral, pan y chorizo, lechuga verde clara ondulada que cae por los costados y 4 rodajas de tomate de canto. Mide unos 80 × 39 cm.
- Se eliminaron del proyecto: Cuarteto, Capuchinos, Teatro y Buen Pastor.

**Archivos** (`01_Iconos_Cordoba_diseno/`):
- `Adornos_Iconos_de_Cordoba_v5.svg` / `.dxf`: lámina completa con todos los íconos, a escala 1:1 en mm.
- `Choripan_FINAL_lechuga_tomate.svg`: **versión final del choripán**. Cada color está en un grupo con nombre y el corte va aparte.
  - ⚠️ La lámina v5 tiene una versión anterior del choripán. **La que vale es este SVG.**

---

## 3. Corte CNC (router)

| Tanda | Contenido | Retazos | Carpeta |
|---|---|---|---|
| **Tanda 1 · Adornos navideños** | Regalo 586 ×6, Regalo 502 ×2, Regalo 419 ×2, Campana 709 ×4, Campana 608 ×3, Campana 506 ×2, Esfera 635 ×15, Pino 472 ×6 (todos en A+B), Bastón 800 ×8 y Bastón 700 ×2 (enteros) | **59** (46 de 1100×370 + 13 de 1100×335) | `02_Corte_CNC_router/A_Adornos_navidenos_tanda_1/` |
| **Tanda 2 · Íconos de Córdoba** | 15 íconos, 1 de cada uno, todos en A+B horizontal. AMO CBA: la mitad B sale en 2 piezas sueltas (la "A" y la "O", B1 y B2) | **22** (13 de 1100×370 + 9 de 1100×335) | `02_Corte_CNC_router/B_Iconos_Cordoba_tanda_2/` |
| **Estrellas** | 18 estrellas: 6 de 735×700, 6 de 630×600 y 6 de 525×500 mm, partidas en A+B sin girar, 2 mitades por retazo | **18** (15 de 1100×370 + 3 de 1100×335) | `02_Corte_CNC_router/C_Estrellas/` |

- Tanda 1 se hizo en un formato anterior (un solo DXF con nombres y numeración A/B). Trae una vista PNG de referencia.
- Tandas 2 y estrellas: archivo completo con capas + versión `_SOLO_CORTE`.
- Margen al borde del retazo: 8 mm (tanda 2).
- Colores sugeridos para las estrellas: por cada tamaño, 2 doradas, 2 verdes y 2 rojas.

---

## 4. Bastones

- Dos tamaños: **299 × 800 mm** y **262 × 700 mm**.
- El MDF del bastón se **pinta blanco**; las **rayas van en vinilo** rojo o verde.
- `03_Bastones_vectores/`: un SVG por tamaño y color (rojo y verde) para Illustrator. Cada uno tiene la base blanca con el contorno de corte y las rayas como formas cerradas, listas para cortar en vinilo.

---

## 5. Pintura (pedido de compras)

Esmalte sintético, **solo una cara, 2 manos**, color de base (los detalles van en vinilo). El cálculo usa el área real de cada forma, ~10 m²/L por mano y 20 % de margen.

| Color | Pedido |
|---|---|
| Blanco | **2,5 L** (incluye bastones y 15 adornos blancos de 700×700 mm). Si esos 15 son casi cuadrados, pedir **4 L** |
| Amarillo | **2,5 L** |
| Rojo | **2 L** |
| Verde | **0,5 L** |
| Fondo / sellador para MDF | **~3,5 L** |

Si no se da fondo, sumar **un 30 % más de esmalte** por color.

---

## 6. Vinilos de ploteo (adornos navideños)

- Plotter de **60 cm**, cama de corte de **57 cm** de ancho × el largo necesario.
- Archivos con **solo contornos de corte**, en mm, sin textos ni marco. Piezas **ordenadas por figura, derechas** y con holgura para recortar a mano con tijera. **Los bastones van enteros** (no se separan sus franjas).
- El largo va en horizontal y los 57 cm en vertical. Si el software de ploteo espera el rollo al revés, girar 90°.
- **Separación estándar entre piezas: 20 mm** (rojo y verde se hicieron antes con 10 mm).

| Color | Largo × 57 cm | Separación | Archivo |
|---|---|---|---|
| Rojo | **6,31 m** (164 piezas) | 10 mm | `PLOTER_Adornos navidad rojo__01-12-2026.dxf` |
| Verde | **3,60 m** | 10 mm | `PLOTER_Adornos navidad verde__01-12-2026.dxf` |
| Amarillo | **2,26 m** (28 piezas) | 20 mm | `PLOTER_Adornos navidad amarillo__01-12-2026.dxf` |
| Blanco | **15,44 m** (52 piezas) | 20 mm | Completo + **3 partes** para Illustrator (máx. ~5,78 m por mesa de trabajo): parte 1 = bolas con agujeros, campanas y árboles (5,23 m); parte 2 = bolas con moño (5,23 m); parte 3 = estrellas (4,95 m) |

Cada DXF tiene su `vista_….png` de referencia (no es para cortar). Todo está en `04_Vinilos_ploter/`.

---

## 7. Pendientes y cosas a revisar

1. **Diagrama de ubicación en el árbol** (5 módulos): **lo arma Marian a mano.** La versión que hicimos se descartó y no va en este zip.
2. **Vinilo verde, ramitas (campanas medianas):** en el archivo original son **líneas abiertas**, así que el plotter las corta como un trazo y no como pieza. Hay que decidir si se engrosan a tiras y de cuántos mm.
3. **Vinilos de los íconos de Córdoba:** los archivos de ploteo por color de los íconos **todavía no están hechos**. Los colores salen de la lámina v5 y del SVG del choripán.
4. **Segunda Municipalidad:** cortarla 2 veces (el archivo trae 1).
5. **Cantidades a confirmar:**
   - Bastones: el corte CNC tiene 10 (8 de 800 y 2 de 700). Los vinilos se armaron con las cantidades de los archivos de Marian (6 juegos de rayas rojas y 3 verdes).
   - Estrellas: en MDF son 18 (6 por tamaño), pero el vinilo blanco tiene 15 (6 + 6 + 3), según la cantidad indicada en el archivo de Marian.
