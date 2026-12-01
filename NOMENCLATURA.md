# Nomenclatura

Todos los documentos, planos, archivos y etiquetas usan los mismos códigos. **No inventar otros**: si hace falta uno nuevo, se agrega acá primero.

## Módulos
- **M1** es el de abajo y **M5** el de arriba. La **punta** y la **estrella** van sobre el M5.
- El **M2** y el **M4** van girados 45°.

## Caras
- Son **A, B, C y D**, como en el plan de listones.
- La cara A mira a 90° en el M1, el M3 y el M5, y a 45° en el M2 y el M4.
- Mirando una cara desde afuera, la que está a la derecha sigue el orden **A → D → C → B**.
- La cara C del M1 y del M2 lleva el caño vertical que sostiene la caja eléctrica.
- La puerta va en la cara A del M1, en su media cara derecha.

## Filas de tablas
Cada cara tiene dos filas de tablas: la **1** es la de abajo y la **2**, la de arriba.

## Códigos

| Elemento | Formato | Ejemplo | Significa |
|---|---|---|---|
| Tabla | `M{módulo}-{cara} {fila}·{posición}` | `M1-A 2·08` | Módulo 1, cara A, fila 2, tabla 8 contando desde la izquierda, mirando de afuera |
| Plantilla de ola | `M{módulo}-{n.º}` | `M1-03` | Plantilla 3 del M1. Sirve para las cuatro caras |
| Listón | `M{módulo}-{cara}{fila}` (+ `i` si es intermedio) | `M5-A3`, `M1-A1i` | Listón de la fila 3 de la cara A del M5; listón intermedio de la fila 1 de la cara A del M1 |
| Adorno | Número del 1 al 74 | n.º 51 | Se repite en el mapa de caras y en la lista |
| Pieza de corte CNC | `{Nombre} {A/B}` | `Kempes A` | Mitad de abajo (A) o de arriba (B) del adorno partido |
| Retazo de MDF | `RETAZO {n.º} - {medida} - {pieza}` | `RETAZO 01 - 1100x370 - Kempes A` | Texto de la capa `TEXTOS` del DXF |

## Etiquetas y medidas
- **Etiqueta de tabla:** va atrás, en el extremo de abajo y con la flecha hacia ese borde.
- **TOPE:** es la distancia en mm desde la regla (los extremos de abajo de las tablas) hasta el borde recto de la plantilla. Se mide en los dos lados.

## Nombres de archivo
- **Formato:** `Tema_Detalle_vN.ext` o `Tema_Detalle_DD-MM-AAAA.ext`.
- **Caracteres:** sin tildes ni eñes en los nombres, para evitar problemas entre Windows, Mac y GitHub.
- **Versiones:** una versión nueva **reemplaza** a la anterior en la misma carpeta, con el número subido. No hace falta guardar la vieja, porque Git conserva el historial. A `99_Archivo` va solo lo que convenga tener a mano como referencia.
- **Para el router:** los DXF que van directo a la máquina terminan en `_SOLO_CORTE`.
