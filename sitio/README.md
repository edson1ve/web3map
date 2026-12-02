# Sitio documental — generador

Generador estático **determinista** en Python (solo biblioteca estándar) del sitio documental del modelo monetario de la casa, publicado en **chainstack.criptoinversiones.net**.

## Uso

```bash
python3 sitio/generar.py
```

Reconstruye `sitio/dist/` desde cero con:

- el árbol de entradas del atlas (las carpetas del repositorio),
- la matriz de validación de `aportes-casa/matriz/MATRIZ-validacion-web3map.md`,
- los datos de `aportes-casa/datos/` (`modelo.json`, `mapa.json`, `cumplimiento.json`).

La salida es HTML y CSS estáticos, sin JavaScript y sin frameworks. Mismo insumo, misma salida: para actualizar el sitio se edita la fuente (matriz o datos), se ejecuta el generador y se publica el nuevo `dist/`.

## Estructura

| Ruta | Qué es |
|---|---|
| `generar.py` | El generador (componentes de renderizado por niveles atómicos). |
| `plantillas/pagina.html` | Template base de todas las páginas. |
| `activos/tokens-v1.css` | Nivel 0: tokens Casa de Moneda. |
| `activos/estilos-v1.css` | Átomos → moléculas → organismos → páginas. |
| `diseno/INDEX.md` | Registro de componentes del sistema de diseño. |
| `dist/` | Salida generada (no editar a mano). |

Los nombres de CSS llevan versión (`-v1`) porque el CDN del alojamiento cachea estáticos durante días: una nueva versión visual se publica con un nombre nuevo.
