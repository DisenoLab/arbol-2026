# 🎄 Árbol de Navidad EMEC 2026

**Escuela Municipal de Economía Circular · Plaza San Martín, Córdoba**

Este es el repositorio unificado del proyecto: estructura, revestimiento, ola, adornos, electricidad, traslado, montaje y presentación. Acá vive la **memoria colectiva del equipo**: las versiones vigentes de cada archivo, las decisiones tomadas y lo que falta.

> **¿Llegás nuevo?** Leé en este orden:
> 1. [`00_General/Documento_clave_Arbol_EMEC_2026.pdf`](00_General/Documento_clave_Arbol_EMEC_2026.pdf): 7 páginas con todo el estado del proyecto.
> 2. [`MEMORIA_DEL_PROYECTO.md`](MEMORIA_DEL_PROYECTO.md): decisiones, criterios, cronología y contradicciones a resolver.
> 3. [`PENDIENTES.md`](PENDIENTES.md): lo que falta, ordenado por urgencia.
> 4. El README de la carpeta del frente en el que vas a trabajar.

---

## Estado al 01/12/2026

| Frente | Estado | Carpeta |
|---|---|---|
| Estructura | Modelo V3 definitivo. Legajo V9 (cambios en rojo sobre la V7 del taller) | [`01_Estructura`](01_Estructura/) |
| Listones | Plan general en fabricación, más las filas intermedias del M1/M2 y la fila de arriba del M5 | [`02_Listones`](02_Listones/) |
| Revestimiento | Contrachapado de 7 mm, 456 piezas, plan por módulo y cara | [`03_Revestimiento`](03_Revestimiento/) |
| Ola | Diseño v2, 17 plantillas láser | [`04_Ola`](04_Ola/) |
| Adornos | Archivos de corte CNC y vinilos navideños listos. ⚠️ El mapa de ubicación está pendiente | [`05_Adornos`](05_Adornos/) |
| Electricidad | Unos 63 m de guirnalda con 101 lámparas y 12 colgantes. 4 pruebas | [`06_Electricidad`](06_Electricidad/) |
| Traslado y montaje | 4 planchas + 2 camiones, 5 izajes. ⚠️ El anclaje está en definición | [`07_Traslado_y_Montaje`](07_Traslado_y_Montaje/) |
| Presentación y costos | Presentación A3, renders y costos | [`08_Presentacion_y_Costos`](08_Presentacion_y_Costos/) |

## Índice de documentos importantes

### Para entender el proyecto
| Documento | Qué es |
|---|---|
| [Documento clave](00_General/Documento_clave_Arbol_EMEC_2026.pdf) | El punto de partida: qué es, dónde estamos, decisiones vigentes, nomenclatura y pendientes (7 págs.) |
| [Informe de fabricación y montaje](00_General/Informe_Fabricacion_y_Montaje_Arbol_EMEC.pdf) | Guía de 17 páginas en tres partes: estructura, revestimiento y electricidad, traslado y montaje |
| [Memoria del proyecto](MEMORIA_DEL_PROYECTO.md) | Decisiones, criterios, cronología y fuentes |
| [Nomenclatura](NOMENCLATURA.md) | Códigos de módulos, caras, tablas, listones, plantillas y adornos |

### Para fabricar
| Documento | Frente |
|---|---|
| Legajo técnico V9 (59 hojas A3), **por copiar** | [`01_Estructura`](01_Estructura/) |
| [Plan de corte de listones v10](02_Listones/Plan_corte_listones_EMEC_v10.pdf) y [filas intermedias M1–M2](02_Listones/Plan_corte_filas_intermedias_M1_M2.pdf) | Listones |
| [Plan de tablas](03_Revestimiento/Plan_tablas_revestimiento.pdf) | Revestimiento |
| [Kit de la ola para operarios](04_Ola/Kit_ola_operarios_Arbol_EMEC.pdf), [etiquetas](04_Ola/Etiquetas_tablas_Arbol_EMEC.pdf) y [hojas láser](04_Ola/Laser_1000x800/) | Ola |
| [Corte CNC](05_Adornos/03_Corte_CNC_router/), [vinilos](05_Adornos/05_Vinilos_ploter/) y [bastones](05_Adornos/04_Bastones_vectores/) | Adornos |

### Presentaciones y páginas online
| | |
|---|---|
| Presentación A3 para los superiores | [`ARTEFACTOS.md`](ARTEFACTOS.md) |
| Visor 3D del árbol decorado | [`ARTEFACTOS.md`](ARTEFACTOS.md) |
| Revisor de planos del legajo V9 | [`ARTEFACTOS.md`](ARTEFACTOS.md) |
| **Mapa de adornos** (2D + 3D, editable por el equipo) | https://claude.ai/artifact/KM6go1PYV8zYqRHVQJkpFC · cómo abrirlo: [`09_Herramientas/mapa-adornos/COMO_ABRIRLO.md`](09_Herramientas/mapa-adornos/COMO_ABRIRLO.md) |

## Estructura de carpetas

```
arbol-emec-2026/
├── README.md                  ← este índice
├── MEMORIA_DEL_PROYECTO.md    ← memoria colectiva: decisiones y cronología
├── PENDIENTES.md              ← lista viva de lo que falta
├── NOMENCLATURA.md            ← códigos comunes
├── ARTEFACTOS.md              ← links a visores, presentación y revisor
├── CHANGELOG.md               ← registro de cambios (fecha · quién · qué)
├── COMO_TRABAJAR.md           ← cómo usar GitHub en equipo y con Claude
├── 00_General/                ← Documento clave + informe de fabricación y montaje
├── 01_Estructura/             ← legajo, modelo SolidWorks/STEP, referencias
├── 02_Listones/
├── 03_Revestimiento/
├── 04_Ola/                    ← kit, etiquetas, láser 1000×800
├── 05_Adornos/                ← mapa, diseños, CNC, bastones, vinilos
├── 06_Electricidad/
├── 07_Traslado_y_Montaje/
├── 08_Presentacion_y_Costos/
├── 09_Herramientas/           ← mapa de adornos: fuentes y guía para Claude
└── 99_Archivo/                ← versiones superadas (no mandar al taller)
```

Las carpetas siguen el **orden de la cadena de dependencias**: un cambio en una carpeta puede obligar a rehacer las de número mayor (ver `MEMORIA_DEL_PROYECTO.md` §2).

## Reglas del repositorio

1. **Solo versiones vigentes** en las carpetas 00 a 08. Lo superado va a `99_Archivo` o se borra (Git guarda el historial).
2. **Cada cambio, una línea en `CHANGELOG.md`.** Si cambia una decisión, también se actualizan `MEMORIA_DEL_PROYECTO.md` y el README de la carpeta.
3. **Nomenclatura común:** no inventar códigos nuevos sin sumarlos a `NOMENCLATURA.md`.
4. **La planilla de costos no se toca** sin acordarlo antes.
