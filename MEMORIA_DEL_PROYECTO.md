# Memoria del proyecto · Árbol de Navidad EMEC 2026

> Esta es la memoria colectiva del proyecto: qué se decidió, por qué y cuándo. Sirve para que cualquiera del equipo, o una conversación nueva con una IA, pueda retomar el trabajo sin depender de chats viejos.
>
> **Regla:** si una decisión cambia, se corrige acá **y** en el README de la carpeta del frente, y se anota en `CHANGELOG.md`. Lo que dice este archivo manda sobre cualquier versión anterior de los documentos.

Última actualización: **01/12/2026**.

---

## 1. Qué es

Es el árbol de Navidad de la **Escuela Municipal de Economía Circular (EMEC)** para la **Plaza San Martín, en Córdoba**, frente a la Catedral.

- **Estructura:** metálica, de **5 módulos troncopiramidales** apilados, con el M2 y el M4 girados 45°.
- **Medidas:** unos **11,7 m de alto con la estrella** (10 m de estructura) y **6 m de base**.
- **Revestimiento:** contrachapado sobre listones de eucalipto, con una **ola pintada** en verde y rojo.
- **Decoración:** adornos de MDF con vinilo (motivos navideños e **íconos de Córdoba**), guirnalda LED y 12 lámparas colgantes.

La idea central es la **economía circular**: casi todo sale de material recuperado.
- Postes de alumbrado público.
- El árbol de 2025: su escalera y sus tubos.
- Retazos de contrachapado de la industria automotriz.
- Eucalipto de pallets.
- Retazos de MDF.

La presentación lo resume así: el **100 % del recubrimiento** y el **73 % de la estructura** son de material recuperado.

## 2. Cómo se ordena el trabajo: la cadena de dependencias

Un cambio arriba obliga a rehacer todo lo que está debajo:

```
1. Estructura V3 ─────────────► 01_Estructura
2. Listones (planes de corte) ► 02_Listones
3. Tablas (plan de revestimiento) ► 03_Revestimiento
4. Ola (kit, plantillas, etiquetas, láser) ► 04_Ola
5. Adornos (ya cortados: solo se reubican) ► 05_Adornos
6. Guirnalda y lámparas (largos y cantidades) ► 06_Electricidad
```

El traslado y el montaje (`07`) dependen de todo lo anterior, sobre todo de las medidas y los pesos de cada módulo.

## 3. Criterios acordados

1. **Primero que salga bien, después optimizar.** Es preferible gastar más material o tiempo antes que arriesgar errores en el taller.
2. **La planilla de costos "COSTOS ARBOL NAVIDAD" no se modifica.** Cualquier cambio se describe y se acuerda antes.
3. **Cada cambio de diseño se refleja también en el visor 3D.**
4. **Se respeta la nomenclatura** (`NOMENCLATURA.md`) en todos los documentos.
5. **Los planos V7 del taller no se rehacen:** las modificaciones se marcan **en rojo** sobre esas hojas (o con un aviso en rojo si cambia una vista) y se agregan hojas nuevas. Así salió la V9.
6. **La herrería está sobrecargada:** se prioriza lo que lleve menos tiempo y se reducen los cortes de caño.
7. **Firma profesional:** el cálculo, el izaje y el anclaje necesitan la firma de un ingeniero antes de ejecutarse.
8. **Seguridad en las escaleras:** no se sube sin estar sujeto a un soporte.

## 4. Decisiones vigentes (resumen)

El detalle de cada frente está en el README de su carpeta.

| Frente | Decisión vigente al 01/12 |
|---|---|
| **Estructura** | Modelo V3 definitivo. Todos los marcos de 100×40 de pared 2 mm (nuevos). Postes recuperados de Ø115/Ø90 (pared 9) y Ø75 (pared 6). El M1 sale en dos mitades (bulones M10 + soldadura interna). El M4 y el M5 se sueldan en el taller. Unión entre módulos: un ángulo de 2"×¼" por cruce, 8 por unión. Escalera prismática M1+M2 montada en la plaza; el M3 con escalera interior, el M4 con una de una sola cara y el M5 con un caño. Puerta solo en el M1 (cara A) |
| **Listones** | Eucalipto de 20×70 de pallet. Plan general de 62 + 20 intermedios del M1/M2 + 4 del M5 de 440 mm. 832 autoperforantes |
| **Revestimiento** | Contrachapado de 7 mm, 250×1250. 456 piezas de 366 tablas. Se corta una vez montado. Cetol en las dos caras y los cantos |
| **Ola** | Diseño v2: las 4 caras iguales. M1/M3/M5 en verde y M2/M4 en rojo. 17 plantillas láser. Se pinta en el piso |
| **Adornos** | MDF recuperado + esmalte + vinilo. 15 íconos de Córdoba (con 2 Municipalidades) + navideños. Los archivos de corte vigentes son los del chat de adornos (30/11–01/12) |
| **Electricidad** | Canaleta y caja estanca en el soporte de cada módulo, colas con conectores. Unos 63 m de guirnalda con 101 lámparas. 12 lámparas colgantes. 4 pruebas |
| **Traslado** | 4 viajes de plancha (3 son cargas anchas) y 2 camiones de caja, de noche |
| **Montaje** | En un día, 5 izajes de abajo hacia arriba, con las uniones desde adentro. Anclaje unos días antes |

**Diseño general** (definido en noviembre; confirmar que sigue vigente):
- Decoración de Navidad tradicional con identidad cordobesa, **sin renos ni Papá Noel**.
- Logo de **BioCórdoba** (solo las letras "biocba", en su color) en el centro superior del M1.
- **Opcional:** espacio de interacción con tótems. Del lado de la calle lateral, opuesto a la Catedral, van un arco y un tótem; del lado opuesto, solo un tótem.

## 5. Cronología

| Fecha | Qué pasó |
|---|---|
| 16–17/11 | Primera idea: pirámide de 9,5 m con postes de alumbrado y anillos articulados. Se descarta y se pasa a **5 módulos apilados a 45°**, 10 m y 6 m de base. Motor paramétrico en Python, visor 3D y primera documentación (marcos de 80×40) |
| 17–18/11 | Revestimiento de tablas, decoración con olas, renders en Blender en Plaza San Martín y presentación A3. Cambia la decoración: más íconos de Córdoba y nada de Navidad estadounidense |
| 19/11 | Primer desarrollo de fabricación de los adornos (MDF 18 mm + capas). Visor "Árbol de Navidad de Economía Circular" |
| 20/11 | Falla la macro de SolidWorks: la estructura la modela el equipo a mano. Se suman Ø115 en las esquinas del M1 y el M2, 100×40 en los marcos y el M1 partido |
| 21/11 | STEP de SolidWorks por módulo. El M2 viaja entero. Silletas para los listones; 3 listones por cara |
| 25/11 | Estructura cerrada en STEP. Se pide el legajo técnico con el formato EMEC |
| 26/11 | **Todos los marcos pasan a 100×40.** Se incorpora la escalera central del árbol 2025. Unión con un ángulo por cruce |
| 27/11 | Espesores definitivos (rectangulares de pared 2; postes de pared 9 y 6). Listones de 70×20. Modelo completo con los ángulos de montaje |
| 30/11 | Los 100×40 viejos son de pared 1,6: se compran nuevos. Escaleras definidas. **Secuencia de montaje:** M1 → M2 → escalera M1+M2 → M3 → M4+M5+estrella. Los planos V7 ya están en el taller: la **V9** marca los cambios en rojo y suma la parte central (59 hojas). Archivos de corte CNC de la tanda 2 (íconos) y de las estrellas |
| 01/12 | **Documento clave** e informe de fabricación y montaje (ola v2, traslado en 4 planchas). Vinilos de ploteo de los adornos navideños. Discusión del anclaje sobre adoquines (dado de hormigón reponible). **Se unifica todo en este repositorio** |

## 6. De dónde sale cada cosa (fuentes)

El trabajo se hizo en varias conversaciones de Claude y en trabajo manual del equipo:

| Conversación / fuente | Qué produjo |
|---|---|
| Estructura y legajo (cuenta de diseño, proyecto "EMEC - Árbol de Navidad 2026") | Diseño de módulos, materiales, uniones, escaleras, legajo V7 → V9, revisor de planos, presentación A3, renders |
| General: recubrimiento, electricidad, armado y montaje ("Árbol navidad aprobado", otra cuenta) | Documento clave, informe de fabricación y montaje, listones, tablas, ola v2, etiquetas, láser, traslado, mapa de adornos |
| Adornos (otra conversación) | Íconos de Córdoba v5, choripán, corte CNC (tandas 1 y 2 y estrellas), bastones, vinilos, pedido de pintura |
| Equipo | Modelo de SolidWorks (V3), mapa de ubicación de adornos (Marian), informe de montaje (un amigo del equipo) |

**Para retomar con una IA:**
- Pasarle este repositorio, o al menos este archivo, `NOMENCLATURA.md`, `PENDIENTES.md` y el README del frente.
- Pedirle que respete las decisiones vigentes y la nomenclatura.
- Ver `COMO_TRABAJAR.md`.

## 7. Contradicciones detectadas al unificar (01/12)

Al juntar los tres frentes aparecieron diferencias. Hasta resolverlas, vale lo que dice la columna "Qué hacer".

| Tema | Una fuente dice | La otra dice | Qué hacer |
|---|---|---|---|
| Anclaje | Informe: 24 varillas M16, placa de 200×200×12, contrapiso de hormigón | Charla del 01/12: 12 anclajes químicos (1 por chapa), chapa de planchuelas, dado de hormigón bajo adoquines reponibles | Definir con el ingeniero y actualizar el informe |
| Íconos de Córdoba | Mapa de adornos (paquete general): incluye Cuarteto, Capuchinos, Teatro y Buen Pastor | Chat de adornos: esos 4 se eliminaron; se suman Choripán, Bandoneón, Córdoba Capital y Municipalidad ×2 | Vale el chat de adornos. Rehacer el mapa (Marian) |
| Cantidad de adornos navideños | Mapa: 59 (9 estrellas y 6 copos) | Corte: 68 (18 estrellas y 6 pinos, sin copos) | Confirmar cuántos van en el árbol y renumerar |
| Espesor del contrachapado | Notas de estructura (27/11): 6 mm | Documento clave (01/12): 7 mm | Vale 7 mm; confirmar con las tablas reales |
| Altura con estrella | Presentación: 11,06 m | Informe: unos 11,7 m | Corregir la presentación si se vuelve a imprimir |
