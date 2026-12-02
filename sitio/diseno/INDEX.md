# Índice de componentes — sitio documental Chainstack

Regla de la casa: antes de crear un componente, buscar aquí. Al crear o modificar uno, actualizar su fila en el mismo commit. Los componentes de este sitio estático se implementan como funciones de renderizado en `sitio/generar.py` y clases en `sitio/activos/estilos-v1.css`; ningún componente usa valores fuera de `activos/tokens-v1.css` (Nivel 0).

| Nombre | Nivel | Dónde vive | Parámetros | Usado en |
|---|---|---|---|---|
| Etiqueta (kicker) | átomo | CSS `.etiqueta` | texto | Todas las páginas |
| ReglaOro | átomo | CSS `.regla-oro` / `.regla-fina` | grosor | Portada, secciones |
| ChipVeredicto | átomo | `generar.py: chip()` + CSS `.chip--*` | veredicto (Cubierto, Parcial, No aplica (decisión), Hueco, Extensión propia, A verificar) | Validación |
| DireccionContrato | átomo | CSS `.direccion` | dirección EVM | Demostración |
| AvisoTestnet | átomo | CSS `.aviso-testnet` | texto | Portada, Demostración |
| TarjetaModelo | molécula | `generar.py: tarjeta_modelo()` + CSS `.tarjeta` | número, título, texto | Portada |
| FichaPieza | molécula | `generar.py: ficha_pieza()` + CSS `.ficha-pieza` | nombre, rol, dirección, URL del explorador | Demostración |
| TablaValidacion | molécula | `generar.py: tabla_validacion()` + CSS `.tabla` | filas de la matriz | Validación |
| AreaMapa | molécula | `generar.py: area_mapa()` + CSS `.area-mapa` | nombre, cuenta, descripción, grupos de entradas | El mapa |
| BandaCifras | molécula | CSS `.banda-cifras` | cifras (número, etiqueta) | Portada, Demostración |
| Cabecera | organismo | `generar.py: cabecera()` + CSS `.cabecera` | página activa | Todas |
| Pie | organismo | `generar.py: pie()` + CSS `.pie` | fecha de instantánea | Todas |
| PaginaBase | template | `sitio/plantillas/pagina.html` | título, descripción, canónica, cabecera, contenido, pie | Todas |
| Portada | página | `generar.py: pagina_portada()` | datos del modelo, hallazgos | index.html |
| Mapa | página | `generar.py: pagina_mapa()` | árbol del repositorio, datos del mapa | mapa.html |
| Validacion | página | `generar.py: pagina_validacion()` | matriz parseada | validacion.html |
| Demostracion | página | `generar.py: pagina_demostracion()` | datos de demostración | demostracion.html |
| Cumplimiento | página | `generar.py: pagina_cumplimiento()` | textos de cumplimiento | cumplimiento.html |
| Aportes | página | `generar.py: pagina_aportes()` | estructura de aportes-casa | aportes.html |

## Decisiones

- 2026-12-01: CSS en dos archivos versionados (`tokens-v1.css`, `estilos-v1.css`) por la caché de ~7 días del CDN de Hostinger: un cambio visual futuro exige subir la versión del nombre, no pelear con la caché.
- 2026-12-01: enlaces internos relativos para que el mismo `dist/` funcione en el subdominio y en la ruta provisional del dominio principal.
