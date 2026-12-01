# 05 · Adornos (MDF + vinilo)

Hay dos familias de adornos grandes, de **MDF recuperado** cortado en router CNC: los **navideños** y los **íconos de Córdoba**. Se pintan con esmalte sintético en el color de base y llevan los detalles en **vinilo de corte**.

**Estado al 01/12/2026:** los archivos de corte CNC de las tandas 1 y 2 y de las estrellas están listos (el Documento clave dice que las piezas ya están cortadas; confirmar si incluye la tanda 2 y las estrellas del 30/11). Los vinilos de los adornos navideños están listos para el plotter. Faltan los vinilos de los íconos y el diagrama de ubicación definitivo.

> El resumen completo del chat de adornos, tal como llegó, está en `LEEME_original_chat_adornos.md`.

## Archivos

| Carpeta | Contenido | ¿Vigente? |
|---|---|---|
| `01_Mapa_y_listado/Adornos_Arbol_EMEC.pdf` | Modelos, colores, mapa de caras y lista numerada del 1 al 74. Salió del chat general | ⚠️ **Desactualizado:** ver "A conciliar" más abajo |
| `02_Disenos/Adornos_Iconos_de_Cordoba_v5.svg` / `.dxf` | Lámina con todos los íconos a escala 1:1, en mm | ✅ Sí, salvo el choripán |
| `02_Disenos/Choripan_FINAL_lechuga_tomate.svg` | **Versión final del choripán**, con cada color en su grupo y el corte aparte | ✅ Es la que vale (la de la lámina v5 es anterior) |
| `02_Disenos/Adornos_navidenos_escala_1a1.svg` y `Iconos_Cordoba_escala_1a1.svg` | Archivos 1:1 del chat general | ⚠️ Versión anterior, no usar para cortar |
| `03_Corte_CNC_router/A_Adornos_navidenos_tanda_1/` | DXF de la tanda 1 y una vista PNG | ✅ Vigente |
| `03_Corte_CNC_router/B_Iconos_Cordoba_tanda_2/` | DXF con capas + versión `_SOLO_CORTE` | ✅ Vigente |
| `03_Corte_CNC_router/C_Estrellas/` | DXF con capas + versión `_SOLO_CORTE` | ✅ Vigente |
| `04_Bastones_vectores/` | Un SVG por tamaño (700 y 800) y color (rojo y verde), para Illustrator | ✅ |
| `05_Vinilos_ploter/` | Un DXF por color, más una vista PNG de cada uno | ✅ Adornos navideños |

## Criterios generales

- **Retazos de MDF:** de 1100 × 370 y 1100 × 335 mm.
- **División de piezas:** toda pieza que no entra en un retazo se parte al medio con un corte horizontal, con la mitad **A abajo** y la **B arriba**. Las mitades no se giran ni se encastran, y se unen por detrás.
- **DXF de corte:**
  - Están armados en una grilla de 3 columnas, con las capas `CORTE`, `RETAZO` y `TEXTOS`.
  - Siempre se entrega también la versión `_SOLO_CORTE`, que va directo al router.
- **Colores de vinilo:** blanco, negro, amarillo brillante, rojo, celeste y verde. El choripán suma verde claro y naranja.
- **Pintura:** esmalte sintético en una sola cara, 2 manos. El pedido es:
  - 2,5 L de blanco (4 L si los 15 blancos de 700×700 son casi cuadrados);
  - 2,5 L de amarillo;
  - 2 L de rojo;
  - 0,5 L de verde;
  - unos 3,5 L de fondo o sellador.

## Archivos de corte vigentes (chat de adornos, 30/11–01/12)

| Tanda | Contenido | Retazos |
|---|---|---|
| 1 · Navideños | Regalos (6 de 586, 2 de 502 y 2 de 419), campanas (4 de 709, 3 de 608 y 2 de 506), 15 esferas de 635 y 6 pinos de 472, todos en A+B. Bastones enteros: 8 de 800 y 2 de 700 | 59 |
| 2 · Íconos de Córdoba | 15 íconos, uno de cada uno, en A+B | 22 |
| Estrellas | 18 estrellas: 6 de 735×700, 6 de 630×600 y 6 de 525×500 | 18 |

**Los 15 íconos vigentes:** Kempes, Rueda, Centro Cívico (Panal), Faro del Bicentenario, Catedral, AMO CBA, Fernet, Arco, Cabildo, Choripán, Bandera, Córdoba Capital, Sierras, Bandoneón y Municipalidad.

Se **eliminaron** Cuarteto, Capuchinos, Teatro y Buen Pastor.

**Ojo:** en el árbol van **2 Municipalidades** y el archivo de corte trae una sola, así que hay que cortarla dos veces.

## ⚠️ A conciliar entre los dos chats

El PDF `Adornos_Arbol_EMEC.pdf` y el Documento clave hablan de **74 adornos** (15 íconos y 59 navideños). Pero ese mapa no coincide con lo que se cortó:

| Tema | Mapa (chat general) | Archivos de corte (chat de adornos) |
|---|---|---|
| Íconos | Incluye Cuarteto, Capuchinos, Teatro del Libertador y Buen Pastor | Esos cuatro se eliminaron. Se suman Choripán, Bandoneón, Córdoba Capital y Municipalidad (×2) |
| Estrellas | 9 | 18 en MDF (15 en vinilo blanco) |
| Copos de nieve / pinos | 6 copos | 6 pinos, sin copos |
| Total navideños | 59 | 10 regalos + 9 campanas + 15 esferas + 6 pinos + 10 bastones + 18 estrellas = **68** |

- **Qué hacer:** el **diagrama de ubicación lo arma Marian a mano**, y el que hizo el chat de adornos se descartó. Cuando esté listo:
  1. escanearlo o fotografiarlo y guardarlo en `01_Mapa_y_listado/`;
  2. actualizar la lista numerada;
  3. revisar los 10 adornos que se movieron por la ola v2 (n.º 1, 13, 51, 53, 55, 56, 59, 71, 72 y 74).
- **Por qué importa:** la cantidad de adornos por módulo (M1 24, M2 22, M3 15, M4 9, M5 4) se usa en el informe para los ganchos y los tiempos.

## Otros pendientes

1. **Ramitas del vinilo verde (campanas medianas):** son líneas abiertas y el plotter las corta como un trazo. Hay que decidir si se engrosan a tiras y de cuántos mm.
2. **Vinilos de los íconos de Córdoba:** todavía no están hechos. Los colores salen de la lámina v5 y del SVG del choripán.
3. **Cantidades a confirmar:**
   - bastones: hay 10 cortados en CNC, pero los juegos de rayas de vinilo son 6 rojos y 3 verdes;
   - estrellas: hay 18 en MDF y 15 en vinilo blanco.
