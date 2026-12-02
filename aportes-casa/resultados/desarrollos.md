# Resultados de los desarrollos de la casa — instantánea 2026-12-01

Resultados que se comparan contra el atlas. Fuente: registro de repos de la casa (`~/workspace/infraestructura/repos-en-hpserver.md`) y matriz de validación de esta misma carpeta. Todo lo listado está clonado en hpserver salvo indicación contraria.

## Infraestructura de cadena propia

| Pieza | Resultado |
|---|---|
| web3.py (fork propio) | **Instalado y verificado en vivo** en el entorno del servidor contra BSC testnet (cadena 97): lecturas de bloque y saldos correctas. Es la herramienta de lectura y análisis de cadena de la casa; la firma permanece en la PC. |
| ecosdk (reconstrucción del SDK) | **En curso**: esqueleto propio y reducido derivado del estudio del SDK de thirdweb (archivado y deprecado en 2024): cliente, envoltorio genérico de contratos y envoltorios generados desde ABI, para BSC y los contratos de la casa. |

## Repos de estudio, con veredicto

| Repo | Veredicto de la casa |
|---|---|
| Ethernaut (OpenZeppelin) | Material de entrenamiento y auditoría de seguridad de contratos. Clonado. |
| project_web3.0 («Krypt») | Referencia de front Web3 completo (React + Solidity). Clonado. |
| web3-flashbots | Estudio de infraestructura MEV de Ethereum (bundles a validadores). En BSC no aplica como tal; valor de estudio junto a web3.py. |
| OpenAgent | Analizado en solo lectura. **No implementado**: su adopción exigiría orden expresa y contención en Docker. |
| Plamen (auditor autónomo) | Auditado en solo lectura. **No implementar**; se mina su metodología (fases, puntuación de confianza, puertas de verificación mecánica) para la batería de auditoría propia. |
| Pancakeswap BSC Sniper Bot | **No usar tal cual**: enruta las compras por un contrato del autor fuera del repo y pide claves en texto plano. Se mina solo el concepto (vigilancia de liquidez y verificación previa) para reimplementarlo en la casa. |
| arbitrage-kyber-uniswap-python | Espécimen histórico del patrón vigía → contrato ejecutor, con errores de tutorial y una pata (Kyber legado) retirada: no puede funcionar hoy. La casa ya supera el patrón con BatchSettlement. |
| monad-testnet | **Malicioso: eliminado.** El clon y el fork fueron borrados el 2026-12-01 tras detectar, en auditoría de solo lectura, un bloque oculto que descifraba y ejecutaba código no visible. Nada se ejecutó. |
| python-dapp (Greeter) | **En reconstrucción** con el estándar de la casa (diseño atómico y tokens Casa de Moneda, versiones actuales) como dApp de demostración. |
| web3map (este atlas) | Doctrina de contraste: valida amplitud y vocabulario de los desarrollos y del sistema monetario; no valida corrección ni seguridad. |

## Sistema de contratos (resumen)

- 34 contratos verificados en público (Sourcify y BSCScan testnet, exact_match), más la serie fiduciaria ISO_f: 161 clones sembrados desde una implementación maestra, con el FiatFRegistry como única fuente de verdad.
- Capa de usabilidad v2.1 con batería completa (477/0/1) y prueba de conformidad repetida y perfecta.
- Demostración viva en la consola Web3 de la casa y en el sitio del token; las piezas principales con dirección y explorador están en `../datos/modelo.json`.
