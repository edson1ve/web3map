# Aportes de la casa

Esta carpeta es el área de aportes de la casa (Edson Solorzano — Cripto Inversiones) dentro de este fork del atlas Web3 de la comunidad LearnBlockchain.

El atlas original **no se modifica**: sus 513 entradas quedan intactas en las carpetas del repositorio. Sobre esa base, la casa deposita aquí sus propios resultados para compararlos, dominio a dominio, contra la documentación original.

## Contenido

| Ruta | Qué es |
|---|---|
| `matriz/` | La matriz de validación Web3Map × Sistema de la casa: cada dominio del mapa cruzado contra el componente real de la casa, con veredicto (Cubierto, Parcial, No aplica por decisión, Hueco, Extensión propia, A verificar). Es un documento vivo: se actualiza cuando cambia el sistema o el mapa. |
| `resultados/` | Instantáneas de los resultados de los desarrollos de la casa (repos estudiados e implementados, con sus veredictos) que alimentan la comparación. |
| `datos/` | Datos pequeños y auditables que consume el generador del sitio: el resumen del modelo monetario, las piezas desplegadas en testnet con sus direcciones, las etiquetas del mapa y los textos de cumplimiento. |

## El sitio

El sitio documental **chainstack.criptoinversiones.net** se genera desde este repositorio con el generador determinista de `sitio/`:

```bash
python3 sitio/generar.py
```

El comando reconstruye `sitio/dist/` (HTML y CSS estáticos, sin frameworks) leyendo el árbol del atlas, la matriz de `matriz/` y los datos de `datos/`. Si la matriz cambia, basta con volver a ejecutar el generador y publicar de nuevo el contenido de `dist/`.

## Reglas del área

- Nada de secretos: ni claves, ni credenciales, ni datos personales de participantes. Solo direcciones públicas de contratos en red de pruebas y documentación.
- Todo lo afirmado debe ser verificable: direcciones con enlace al explorador, cifras con fuente en el propio repositorio.
- Los textos van en español (es-419), con ortografía cuidada.
- Los aportes se trabajan en la rama `aportes-casa`; la rama principal del fork sigue al atlas original.
