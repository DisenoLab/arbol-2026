# 01 · Estructura metálica

Primer eslabón de la cadena: **si cambia algo acá, hay que revisar todo lo que está debajo**: listones, tablas, ola, adornos y guirnalda.

**Estado al 01/12/2026:** el modelo **V3** es el definitivo. Los planos de taller son el **legajo V7**, que ya se entregó al taller. La **V9** es esa misma V7 con los cambios marcados en rojo, más hojas nuevas para la parte central.

> ⚠️ **Faltan los archivos de esta carpeta.** El legajo V9, el modelo de SolidWorks y el STEP están en la PC de diseño, en `Documents\EMEC Proyectos 2026\Arbol Navidad\arbol_emec\` (subcarpeta `Claude outputs`), y no venían en los paquetes. Copialos acá con estos nombres:
>
> | Archivo | Qué es |
> |---|---|
> | `legajo/Arbol_EMEC_Legajo_Tecnico_Estructura_V9.pdf` | Legajo completo, 59 hojas A3 |
> | `legajo/Arbol_EMEC_Legajo_Tecnico_V9_imprimir_A3.pdf` | Versión para imprimir al 100 %, en color |
> | `modelo/` | SolidWorks (ensamblaje y piezas) y STEP final |
>
> Los archivos de SolidWorks pesan mucho. Si alguno supera los 100 MB, subilo con Git LFS (ver `COMO_TRABAJAR.md`) o dejá un link a Drive en este README.

## Qué es

Cinco módulos troncopiramidales de base cuadrada, apilados. El **M2** y el **M4** van girados 45°. Son autoportantes: se fabrican en el taller y en la plaza se apilan con grúa.

| Módulo | Lado inferior → superior (sobre el revestimiento) | Alto | Peso aproximado con revestimiento |
|---|---|---|---|
| M1 | 5,90 → 4,52 m | 2,40 m | 1.270 kg (sale en dos mitades de unos 635 kg) |
| M2 (girado 45°) | 4,49 → 3,32 m | 2,16 m | 710 kg |
| M3 | 3,30 → 2,23 m | 1,86 m | 470 kg |
| M4 (girado 45°) | 2,24 → 1,32 m | 1,61 m | 280 kg |
| M5 | 1,30 → 0,46 m | 1,46 m | 130 kg |
| Punta | base 0,46 m | 2,05 m | 70 kg |

- **Alto total:** unos 11,7 m con la estrella. La estructura sola mide 10 m.
- **Base:** 6 m (5,96 m entre ejes de apoyos).
- **Apoyos:** 12 al piso, en las esquinas y los montantes del M1.

Fuente: el informe de fabricación y montaje (`00_General`), páginas 3 a 7.

## Decisiones vigentes

**Materiales**
- **Caños rectangulares y cuadrados:** todos de pared 2 mm.
- **Marcos (anillos):** todos de **100×40**. Se compran nuevos, porque los 100×40 del árbol viejo resultaron de pared 1,6 mm. Los recuperados se usan en los travesaños de la escalera del M3.
- **Postes de alumbrado recuperados:** Ø115 y Ø90 de pared 9 mm y Ø75 de pared 6 mm.
- **Ø40 y Ø45:** pared 3,2 mm.
- **Planchuelas:** cartelas y marcos de apoyo de la escalera en planchuela de 2"×¼". Ninguna barra es maciza, salvo las planchuelas.
- **Stock recuperado:** 40 barras de Ø40 de 2 m y 40 barras de Ø45 de 1,5 m. Las 8 barras de 40×40 que había acopiadas ya se usaron.

**Uniones**
- **Entre módulos:** un ángulo de 2"×¼" por cruce, 8 puntos por unión. Va soldado sobre el anillo superior del módulo de abajo y abulonado al lado interior del anillo inferior del módulo de arriba, con 2 bulones M12 por cruce que se perforan en obra. La unión se hace desde adentro.
- **Mitades del M1:** bulones M10 cada unos 300 mm y cordón de soldadura interno.
- **M4 y M5:** se sueldan entre sí en el taller y viajan y se izan como una sola pieza.

**Aletitas (orejitas) para los listones:** de 3,2 mm, sin perforar, fijadas con autoperforante con aletas.

**Escaleras centrales**
- **M1 + M2:** una sola escalera prismática de unos 4,7 m, una jaula de unos 80 cm con peldaños cada 30 cm. Se fabrica aparte y se monta en la plaza después del M2, con los travesaños soldados en el lugar (con soldadora, generador, manta ignífuga y matafuego).
- **M3:** escalera interior, sostenida con 100×40 al marco y no a las escuadras.
- **M4:** escalera de una sola cara, soldada.
- **M5:** solo un caño.
- **Uso:** no se sube a ninguna escalera sin estar sujeto a un soporte.

**Antes de pintar, la estructura tiene que traer soldado:**
- las escaleras;
- el soporte de la caja eléctrica: una planchuela con 4 agujeros a 30 cm de la base;
- los ganchos de las lámparas, en cada esquina que sobresale del M2, el M3 y el M4;
- las 32 planchuelas nuevas para listones en los esquineros del M1 y el M2;
- 4 calces de 3 mm en el caño central de las caras A y C del M1.

El detalle está en el informe, página 6.

**Puerta:** va solo en el M1, en la media cara derecha de la cara A, de alto completo. Son tablas desmontables, sin bastidor.

## Anclaje al piso (en definición)

Ver `07_Traslado_y_Montaje/README.md`. Hay dos versiones que no coinciden y falta elegir una.

## Referencias

- `referencias/Arbol_2025_original_analisis.md`: geometría del árbol viejo, que es de donde salen la escalera central y los 100×40 recuperados.
- **Artefacto "Revisión del legajo EMEC":** página para marcar notas sobre las 59 hojas de la V9. El link está en `ARTEFACTOS.md`.

## Historia (resumen)

| Fecha | Cambio |
|---|---|
| 17/11 | Primer diseño con postes de alumbrado (9,5 m), descartado. Se pasa a 5 módulos de 10 m, con marcos de 80×40. |
| 20–21/11 | Esquinas del M1 y el M2 en Ø115→Ø90. El M1 se parte en dos mitades. Listones de eucalipto. STEP de SolidWorks. |
| 25/11 | Estructura cerrada en STEP. Se pide el legajo con el formato EMEC. |
| 26/11 | Todos los marcos pasan a 100×40. Se suma la escalera central recuperada del árbol 2025. |
| 27/11 | Espesores definitivos. Modelo completo de SolidWorks con los ángulos de montaje. |
| 30/11 | Escaleras definidas. Secuencia de montaje. La V7 queda en el taller y los cambios se marcan en rojo (V9). |
| 01/12 | Anclaje químico: se discute la chapa de apoyo y el dado de hormigón bajo los adoquines. |
