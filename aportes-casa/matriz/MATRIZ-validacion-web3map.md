# Matriz de validación Web3Map × Sistema de la casa

**Fecha:** 2026-12-01 · **Encargo:** Edson Solorzano (decisión expresa en chat) · **Fuentes:** atlas `web3map` (LearnBlockchain, 513 entradas, clon en hpserver) cruzado contra el inventario verificado de la casa (contratos desplegados en BSC testnet, cadena 97; infraestructura hpserver / Hostinger / VPS Brasil; memoria y registro de repos de la casa).

## Método y escala

El mapa se agrupó en dominios (carpetas y temas), no en sus 513 entradas una a una. Cada dominio se cruza con el componente real de la casa y recibe un veredicto:

- **Cubierto** — existe componente propio alineado con el patrón estándar del mapa.
- **Parcial** — existe algo, pero incompleto, en construcción o solo como estudio.
- **No aplica (decisión)** — una decisión consciente de la casa lo excluye; se cita la decisión.
- **Hueco** — el mapa lo trata como parte del territorio y la casa no tiene nada: es un hallazgo.
- **Extensión propia** — invención de la casa que el mapa no contiene.
- **A verificar** — el estado real no consta en las fuentes consultadas; no se afirma cobertura.

Advertencia de lectura: casi todo el sistema de contratos vive hoy en **testnet** (cadena 97); el despliegue en mainnet tiene orden expresa de Edson (historia 0010) y espera el ejercicio de validación. «Cubierto» significa diseño construido y verificado en testnet, no operación en producción.

---

## Parte A — Todos los desarrollos

### A.1 Fundamentos (`basic/`)

| Dominio del mapa | Componente de la casa | Veredicto | Evidencia / nota |
|---|---|---|---|
| Conceptos base: cadena, cuentas, claves (基础概念） | Billetera creadora 0x1C59…3F49; doctrina de llaves (la DEV solo vive en la PC) | Cubierto | Práctica operativa en todos los despliegues de la serie de contratos |
| Consenso: PoW, PoS, DPoS, PBFT y otros （共识） | Usuario de BSC (Parlia); no opera validadores | Cubierto | El sistema se construye sobre el consenso de BSC, no lo implementa |
| Red P2P y nodos (P2P网络） | Sin nodo BSC propio verificado; se opera contra RPC públicos | Parcial | La lectura de cadena depende de semillas públicas de BSC |
| Estructura de bloques y datos; árbol de Merkle (区块结构 / 默克尔树） | Hash de documentos anclado en cadena (proyecto de contratos respaldados) | Cubierto | El anclaje por hash es pieza central del LegalContractRegistry |
| Tokens: clasificación, emisión y estándares (Token) | GOLDT, GOLDVE, serie _g (CommodityRegistry), serie _f (FiatF) | Cubierto | GoldTokenBase propia; 34 contratos verificados + 161 clones FiatF |
| RWA: activos del mundo real tokenizados (RWA) | Oro (GOLDT, GOLDVE gramo) y 77 símbolos de mercancías | Cubierto | La entrada del mapa cubre tokenización, divisibilidad y cumplimiento: los tres ejes del diseño propio |
| Seguridad de contratos inteligentes （智能合约安全） | Batería de pruebas derivada de la documentación antes de desplegar | Cubierto | Suite completa 477/0/1 en la capa de usabilidad v2.1; PDC repetida y perfecta |
| Auditoría de contratos （合约审计） | Verificación pública Sourcify + BSCScan (exact_match), panel interdisciplinario | Cubierto | 34 contratos verificados en ambas fuentes; Ethernaut y Plamen como material de estudio |
| Monitorización de contratos （合约监控） | Vigilantes deterministas (scripts sin LLM, alerta ntfy) | Parcial | La vigilancia cubre servicios y procesos; la monitorización de eventos de contratos es parcial |
| Billeteras multifirma y multisig (多签 / 多签钱包） | — | Hueco | Tesorería y despliegues operan con la llave única del creador; no hay multisig (Safe u otro) en uso |
| Billeteras de hardware (Ledger, Trezor, KeyStone…) | — | A verificar | No consta en las fuentes si Edson usa una billetera de hardware |
| Billeteras de navegador y custodia (插件钱包 / 托管钱包 / 钱包） | MetaMask (ceremonia de firma por QR); custodia propia en la PC | Cubierto | La firma ocurre solo en la PC de Edson; nada de custodia de terceros |
| Préstamos flash （闪电贷） | — | No aplica (decisión) | Concepto DeFi excluido por la doctrina de 2026-12-01: sin modelos DeFi (nada de AMM/LP/yield) |
| Servicios de nodos (Alchemy, Infura, QuickNode) | RPC públicos de BSC + infraestructura propia | Parcial | Sin proveedor de nodos contratado que conste; la regla de replicabilidad prefiere infraestructura propia |
| Plataformas de despliegue （部署平台） | Docker en hpserver; Hostinger para lo .net; regla «toda versión nueva solo en Docker» | Cubierto | Doctrina de despliegue escrita y aplicada (2026-11-28) |
| DApp y desarrollo de DApp (DApp / DAPP开发） | Consola Web3 contratos.criptoinversiones.org; python-dapp-casa (en curso) | Cubierto | Consola viva sobre la capa v2.1; dApp propia en reconstrucción con el estándar de la casa |
| Escalado básico: rollups, canales de estado, cadenas laterales (Rollup / 状态通道 / 侧链） | — | No aplica (decisión) | El sistema vive en la L1 de BSC; no hay L2 ni cadena lateral propia ni plan de tenerla |

### A.2 Ethereum y EVM (`eth/`)

| Dominio del mapa | Componente de la casa | Veredicto | Evidencia / nota |
|---|---|---|---|
| EVM y bytecode (EVM / EVM字节码） | Contratos Solidity compilados y verificados por bytecode | Cubierto | Verificación exact_match en Sourcify contra el bytecode desplegado |
| Clientes de Ethereum (Geth, Reth, Besu, Nethermind…) | — | No aplica (decisión) | La casa opera en BSC, no mantiene clientes de Ethereum |
| Gas y EIP-1559 (gas) | Estimado de gas medido desde el bytecode real para mainnet | Cubierto | Estimado 2026-12-01: ecosistema completo ≈ 57,5 M de gas ≈ 1,63 USD a 0,05 gwei |
| Mempool (mempool) | Bots del ejercicio de validación; estudio de bundles | Parcial | Conocimiento aplicado en testnet; sin infraestructura de mempool propia |
| MEV y front-running (MEV Boost / defi/Front-running) | Fork web3-flashbots clonado como estudio | Parcial | Solo estudio (en BSC no hay Flashbots como tal); sin estrategia MEV propia |
| Layer 2 y rollups (OP Rollup, ZK Rollup, layer2s/) | — | No aplica (decisión) | Fuera del perímetro: la casa es BSC L1 |
| Modularidad y disponibilidad de datos (modular, DA, Celestia, EigenDA) | — | No aplica (decisión) | Arquitectura monolítica de BSC asumida; sin componente modular propio |
| Solidity (Solidity) | Toda la pila de contratos de la casa | Cubierto | 34 contratos + serie FiatF escritos en Solidity con Foundry |
| Foundry (Foundry) | forge / cast / anvil: batería, despliegues y simulaciones | Cubierto | Herramienta de trabajo diaria verificada en PC y VM |
| Hardhat (Hardhat) | — | No aplica (decisión) | Foundry es la herramienta de la casa; Hardhat no se usa |
| OpenZeppelin (OpenZeppelin) | — | A verificar | No consta uso directo de librerías OZ en el código propio (base propia GoldTokenBase); Ethernaut es su fork de estudio |
| Fábricas de contratos （合约工厂） | FiatFFactory idempotente; FiatGFactory; siembra del CommodityRegistry | Cubierto | Patrón central de la serie fiduciaria: una implementación maestra y clones |
| Actualización de contratos y proxies （合约升级 / ERC1967) | — | No aplica (decisión) | Doctrina de inmutabilidad: base congelada y redespliegue por series versionadas, sin proxies |
| CREATE2 (create2) | — | A verificar | No consta si las fábricas usan CREATE2 o CREATE convencional |
| delegatecall y clones mínimos (delegatecall) | Clones EIP-1167 de FiatF (161 monedas desde una maestra) | Cubierto | El patrón de clonación por delegatecall es la base de la serie ISO_f |
| Optimización de gas (gas优化） | Clones mínimos; siembras por tramos medidas en testnet | Cubierto | Lecciones registradas: tope de gas por transacción de la semilla BSC y pausas entre tramos |
| Herramientas de seguridad en desarrollo （安全工具） | Batería propia + panel; metodología de Plamen minada como referencia | Parcial | La batería propia existe y se ejecuta; la capa de análisis estático tipo Slither está en integración |
| web3.py (web3.py) | Fork propio de web3.py (v8.0.0b4) instalado en hpserver | Cubierto | Verificado en vivo contra BSC testnet; es la herramienta de lectura del servidor |
| Librerías JS: ethers.js, Web3.js (ethers / Web3.js) | Lector Web3 propio de la consola y del sitio goldt (addresses-v3.js) | Parcial | Front propio en JS directo, sin librería mayor de por medio |
| Wagmi, RainbowKit, Viem （开发） | — | No aplica (decisión) | La consola Web3 es desarrollo propio; no se adoptan frameworks de conexión ajenos |
| MetaMask (MetaMask) | Ceremonia de firma humana por QR con MetaMask | Cubierto | Diseño de firma de contratos respaldados: un rol, un equipo, una sesión |
| WalletConnect (WalletConnect) | — | A verificar | Aparece en el estudio de plugins (donaciones), no consta integrado en la pasarela propia |
| Firma fuera de línea （离线签名） | Firma solo en la PC de Edson, con la llave que nunca sale de ella | Cubierto | Regla de custodia aplicada en todos los despliegues |
| ERC-20 (erc20) | Toda la familia de tokens de la casa | Cubierto | GOLDT, GOLDVE, USD_g, serie _f: variantes ERC-20 con base propia |
| ERC-721 y ERC-1155 (NFT) | — | No aplica (decisión) | Perímetro monetario y documental; no hay línea NFT en el sistema |
| ERC-4626 (bóvedas con rendimiento) | — | No aplica (decisión) | Las bóvedas propias no pagan rendimiento: yield excluido por doctrina 2026-12-01 |
| ERC-2612 (permit) | — | A verificar | No consta si GoldTokenBase implementa permit |
| ERC-4337 (abstracción de cuentas) | — | Hueco | La identidad avanza por passkeys propias (Validador), sin capa de cuentas inteligentes ERC-4337 |
| Resto de EIP/ERC (1271, 165, 2535, 2771, 404, 6551, 6909, 7702…) | — | No aplica (decisión) | Fuera del perímetro actual del sistema |
| EIP-712 (firmas tipadas) | BatchSettlement: intenciones firmadas EIP-712 a precio uniforme | Cubierto | Patrón de liquidación del FOREX y de las peticiones |
| EIP-191 (firma de mensajes) | Firmas personales en la ceremonia y la consola | Cubierto | La validez de la firma es criptográfica, no de sesión (historia 0005) |
| AMM y DEX (defi/AMM, 生态应用/DEX, Uniswap) | — | No aplica (decisión) | Doctrina 2026-12-01: sin modelos DeFi en los modelos ni en los códigos de la casa |
| Préstamos DeFi, LSD y restaking (Lending, LSD, Restaking) | — | No aplica (decisión) | Misma exclusión doctrinal; el estudio Kyber/Uniswap quedó solo anotado |
| Agregadores de DEX (DEX聚合器） | — | No aplica (decisión) | Sin agregadores: el canje propio es el FOREX de firmas |
| Intenciones (defi/Intent) | BatchSettlement de intenciones firmadas con ventana de 60 s | Cubierto | La casa implementa el patrón de intenciones con diseño propio |
| Oráculos en DeFi (defi/预言机） | Oráculo propio (ver capa de aplicación) | Cubierto | No depende de oráculos DeFi de terceros |
| Monedas estables de terceros (DAI, USDC, USDT) | Referencia de precio y pares del Oráculo (USDT/USD) | Parcial | Se usan como referencia de cotización; no son activo interno del sistema |

### A.3 Bitcoin (`bitcoin/`)

| Dominio del mapa | Componente de la casa | Veredicto | Evidencia / nota |
|---|---|---|---|
| Fundamentos: UTXO, script, Taproot, BIP 32/39/44 (基础概念 / bips) | Uso indirecto: billeteras estándar y operación P2P en Binance | Parcial | Conocimiento operativo como usuario; sin desarrollo sobre Bitcoin |
| Lightning Network y L2 de Bitcoin （二层扩容 / 闪电网络） | — | No aplica (decisión) | Sin pagos por Lightning ni L2 de Bitcoin en el sistema |
| Protocolos sobre Bitcoin (Ordinals, BRC-20, Runes, RGB) | — | No aplica (decisión) | Fuera del perímetro EVM de la casa |

### A.4 Solana, Move, Starknet y otras cadenas (`solana/`, `move/`, `Starknet/`, `other/`)

| Dominio del mapa | Componente de la casa | Veredicto | Evidencia / nota |
|---|---|---|---|
| BNB Chain (other/BNB) | Toda la pila: contratos, Oráculo, pasarela, consola | Cubierto | Es la cadena de la casa (testnet 97 hoy; mainnet 56 por orden expresa) |
| Solana: SVM, Anchor, SPL, Token-2022 (solana/) | — | No aplica (decisión) | Casa exclusivamente EVM; Solana es territorio ajeno |
| Move: Aptos y Sui (move/) | — | No aplica (decisión) | Sin desarrollo en Move |
| Starknet y Cairo (Starknet/) | — | No aplica (decisión) | Sin desarrollo en Starknet |
| Otras L1 (Avalanche, Polkadot, Cosmos, TON, TRON, Polygon) | — | No aplica (decisión) | Concentración deliberada en BNB Chain |

### A.5 Criptografía y conocimiento cero (`密码学/`)

| Dominio del mapa | Componente de la casa | Veredicto | Evidencia / nota |
|---|---|---|---|
| Criptografía base: hash, curvas elípticas, firmas （密码学 / 椭圆曲线 / hash) | ECDSA y keccak en firmas EIP-712/EIP-191 y anclajes | Cubierto | La firma es la garantía de validez en todo el sistema documental |
| ZKP: zkSNARK, zkSTARK, circuitos, zkVM (ZKP/) | — | Hueco | Ninguna capacidad de pruebas de conocimiento cero (p. ej., KYC con privacidad) en el diseño vigente |
| MPC y Shamir: custodia distribuida (MPC / Shamir密钥共享） | Invento del custodio de claves (fase de idea) | A verificar | El custodio usa cifrado local y ventanas temporales; no consta MPC ni Shamir en su diseño |
| Criptografía post-cuántica （后量子密码学） | — | Hueco | Sin ruta post-cuántica; hueco compartido con casi toda la industria, de baja urgencia |
| Cifrado homomórfico (FHE / HE) | — | No aplica (decisión) | Fuera del perímetro del sistema |

### A.6 Datos e indexación (`data/`)

| Dominio del mapa | Componente de la casa | Veredicto | Evidencia / nota |
|---|---|---|---|
| Exploradores (Etherscan, Blockscout, OKLink) | Verificación y lectura en BSCScan testnet | Cubierto | 34 contratos verificados; la consola enlaza al explorador |
| Indexación y subgrafos (The Graph, 数据索引） | Tubería propia: web3.py en hpserver + diarios JSONL | Parcial | Sin subgrafos; la indexación es propia y aún inmadura |
| Servicios y analítica de datos (Dune, 数据服务） | Dashboard del ecosistema (pendiente del ejercicio de validación) | Parcial | El tablero se construirá con los datos del ejercicio de 60 minutos y los bots |

### A.7 Almacenamiento descentralizado (`去中心化存储/`)

| Dominio del mapa | Componente de la casa | Veredicto | Evidencia / nota |
|---|---|---|---|
| IPFS, Arweave, Filecoin | Documentos en infraestructura propia (hpserver, Hostinger, Drive) | No aplica (decisión) | Regla de replicabilidad: la fuente de verdad vive en infraestructura propia y portable, sin depender de IPFS |

### A.8 Capa de aplicación (`应用生态/`)

| Dominio del mapa | Componente de la casa | Veredicto | Evidencia / nota |
|---|---|---|---|
| Oráculos (Oracle/: Chainlink, Pyth como referencia) | Oráculo propio: API v2 (236 tasas), MCP público, pares en cadena | Cubierto | Componente de primera clase del sistema; no se consume Chainlink ni Pyth |
| Billeteras de aplicación (Safe, imToken) | MetaMask + Validador propio con passkeys | Parcial | La identidad propia avanza; Safe/multisig no adoptado (ver A.1) |
| Exchanges centralizados （交易所： Binance, OKX) | Uso como usuario: P2P de Binance; Deriv/MT5 en trading | Parcial | Relación de usuario, sin integración técnica propia con CEX |
| DAO y gobernanza (DAO/, Snapshot) | Gobernanza propia en cadena: GOLDG + GovernanceMint + GovernanceVault | Parcial | Gobernanza por contrato propio; sin DAO comunitaria ni Snapshot |
| Marketplaces de NFT (Marketplace/) | — | No aplica (decisión) | Sin línea NFT |
| SocialFi （社交： Lens, Farcaster…) | Administración de redes sociales propias (Facebook, Instagram, Threads) | No aplica (decisión) | Se publican contenidos en redes Web2; no se usan protocolos SocialFi |
| Puentes y cross-chain （跨链： LayerZero, Wormhole, CCIP) | — | No aplica (decisión) | Sistema cercado en una sola cadena; los puentes quedan fuera por diseño |
| Cultura meme (Meme) | — | No aplica (decisión) | Contrario a la línea del sistema monetario respaldado |
| DeFi de aplicación (DEFI/: Aave, Compound, Pancake…) | — | No aplica (decisión) | Exclusión doctrinal 2026-12-01 (ver A.2) |

---

## Parte B — El sistema monetario (cruce fino)

| Dominio del mapa | Componente de la casa | Veredicto | Evidencia / nota |
|---|---|---|---|
| Emisión de tokens y estándares (Token: 发行和标准） | GoldTokenBase propia, 6 decimales, base congelada | Cubierto | Una sola base para _g y _f; la base no se toca entre series |
| Respaldo en activos reales (RWA) | Oro tokenizado por gramo (GOLDT, GOLDVE) y mercancías | Cubierto | Respaldo físico declarado como fundamento del sistema |
| Ancla de valor del respaldo | Ancla desplegada de prueba (1 000 g); la real ≈ 100 769 331 g espera fijación de Edson vía anchorValue | Parcial | La fijación del ancla real es potestad expresa de Edson, aún pendiente |
| Registro de mercancías | CommodityRegistry 0x9B2C…aB33: 77 símbolos _g y 6 índices | Extensión propia | El mapa trata RWA en genérico; un registro propio de mercancías con índices no existe en el mapa |
| Serie fiduciaria por código ISO 4217 | FiatF: 161 monedas `<ISO>_f` sembradas, lista congelada con hash | Extensión propia | Cobertura ISO universal con isoListHash 0x08c4…f95 en FiatFRegistry 0x0126…214a |
| Nomenclatura de la serie fiduciaria | Nombre descriptivo corto sin «fiduciario» («Dólar estadounidense», «Bolívar») | Extensión propia | Decisión de Edson 2026-12-01, 17:12 EST |
| Oráculo de precios （预言机 / Oracle) | Oráculo propio: pares en cadena, API v2, MCP; doble tasa BCV y paralelo | Cubierto | Toda respuesta de intercambio muestra tasa oficial y paralela (regla de la casa) |
| Frescura del precio del Oráculo | Validez por «marca del día»; corrección en preparación | Parcial | Hallazgo del ejercicio: a medianoche los pares quedan «no actualizados» y la cristalización revierte |
| Firmas tipadas EIP-712 (eips/EIP712) | BatchSettlement e intenciones del FOREX | Cubierto | Liquidación atómica a precio uniforme bajo premisa de firmas |
| Fábricas y clones EIP-1167 （合约工厂 / delegatecall) | FiatFFactory + implementación maestra bloqueada | Cubierto | 161 clones desde una sola implementación verificada |
| Registro como fuente de verdad | FiatFRegistry: lista ISO, flag `deprecated`, `tienePar` derivado del Oráculo | Cubierto | El registro manda; la pasarela se regenera desde él con paridad de forma |
| Bóvedas de custodia del respaldo | Vault perpetua sin retiro (99 %), GovernanceVault 0x02b2…529C sin función de retiro | Extensión propia | Bóveda que no se puede vaciar: no es un patrón del mapa |
| Cristalización (BNB → token _g) | MesaCristalizacion 0xeb0a…7327; reparto 99/1; mínimo 1 BNB en producción | Extensión propia | Mecanismo canónico fijado por Edson (historia 0059); en testnet opera con mBNB |
| Comisión del 1 % en transferencias | CommissionVault solo-creador; 1 % también por encima en servicios | Extensión propia | El 1 % es el motor de demanda: se captura en BNB y se recoloca dentro de la cerca |
| Canje entre monedas (FOREX) | Ventana de 60 s, precio uniforme, liquidación por lotes firmados | Extensión propia | Equivalente a pool sin AMM: diseño propio sobre BatchSettlement |
| Puertas de acuñación con KYC | Mint de _f solo contra ingreso de fondos con KYC (en Venezuela, VES en efectivo o bancario) | Extensión propia | Premisa vigente del mecanismo (historia 0070); el mapa no contempla puertas KYC |
| Cumplimiento y KYC/AML como capa | Declaración del aporte _f con KYC, no reembolsable | Extensión propia | El mapa apenas cubre cumplimiento: aquí es capa fundacional, no accesorio |
| Política monetaria (emisión contra respaldo, señoreaje) | Emisión solo contra cristalización o ingreso KYC; el 1 % se monetiza como renta de señoreaje | Extensión propia | El mapa no tiene teoría monetaria: la doctrina es de la casa |
| Gobernanza del sistema | GOLDG 0x5cb2…1A35 + GovernanceMint 0xbb62…Ba810 + GovernanceVault | Cubierto | Gobernanza en cadena con bóveda sin retiro; modelo propio sobre el patrón DAO del mapa |
| Pagos y pasarela | GOLDT Pay (v1.8.5 publicada; v1.9.0 candidata), gateway Web3, registro v2 | Cubierto | Pasarela propia con registro regenerable desde FiatFRegistry |
| Escrow de pagos | ExpedientePaymentEscrow 0xEc01…a02A con doble confirmación y árbitro inmutable | Cubierto | Invocación obligada: ninguna liberación de fondos sin pasar por el contrato |
| Escrow de consignación de mercancías | CommodityConsignmentEscrow 0x3904…98D + LotRegistry 0x56bE…fcdb | Cubierto | Caso rector: consignación de maíz a 30 días con precio del Oráculo al inicio y al cierre |
| Escrow de campañas y registro de activos | CampaignEscrow (n.º 7) y AssetRegistry (n.º 8) de la capa de usabilidad | Parcial | Diseñados y en espera; aún no desplegados |
| Contratos legales en cadena | LegalContractRegistry 0x331d…8fC7 + documento PDF con hash anclado | Extensión propia | Proyecto de contratos respaldados por tokens: el PDF y la instancia en cadena son una sola captura |
| Garantías unilaterales | HoldVault: bloqueo 99/1 como garantía (no es escrow entre partes) | Extensión propia | Distinción doctrinal propia: garantía ≠ escrow |
| Crédito de gas | GasCreditVault: patrón de crédito redimible ya desplegado | Cubierto | Reutilizado como patrón del dólar administrativo redimible por el creador |
| Custodia operativa de claves | Llave de despliegue solo en la PC; firma nunca fuera de ella | Parcial | Práctica sólida pero de llave única: sin multisig ni respaldo distribuido |
| Custodio de claves por ventanas (invento) | Medio extraíble cifrado, firma remota sin exportar, ventanas con latido | Extensión propia | Fase de idea, confidencial; entregas de X1/X2/X3 vencen 2026-12-04 |
| Identidad de participantes | Validador (id.criptoinversiones.org) con passkeys | Parcial | Falta solo la ceremonia de passkey de Edson; no se generan más enlaces hasta que la pida |
| Datos e indexación del sistema monetario | Diarios JSONL del ejercicio + tubería web3.py; dashboard pendiente | Parcial | El tablero del ecosistema se construye tras el ejercicio de validación |
| Seguridad del sistema monetario | Batería previa a despliegue + verificación pública doble | Cubierto | Ningún despliegue sin batería derivada de la documentación (regla de la casa) |
| Liquidez externa y puentes （跨链 / AMM) | — | No aplica (decisión) | La cerca impide listar los tokens fuera: la liquidez es interna por diseño |
| Rendimiento al tenedor (yield) | — | No aplica (decisión) | Sin yield ni intereses: exclusión doctrinal expresa |
| Nodo propio e independencia de RPC | — | Hueco | El sistema monetario lee la cadena por RPC públicos; no hay nodo BSC propio verificado |

---

## Hallazgos — los huecos reales, por importancia

1. **Sin nodo BSC propio verificado** (A.1, B). El sistema monetario lee y verifica la cadena a través de RPC públicos de terceros. Implicación: la disponibilidad y la confianza en los datos dependen de fuera; un nodo propio (o un proveedor contratado y auditado) es la pieza de infraestructura que falta para hablar de soberanía completa.
2. **Llave única sin multisig** (A.1, B). Tesorería, despliegues y gobernanza cuelgan de una sola llave en una sola PC. Implicación: es el punto único de fallo de todo el sistema; el mapa lo da por resuelto con multifirma y la casa aún no tiene respuesta operativa (el custodio está en fase de idea).
3. **Frescura del Oráculo por marca del día** (B, Parcial). La validez del precio expira a medianoche y las operaciones revientan hasta que alguien refresca la marca. Implicación: un sistema monetario no puede depender de un refresco manual diario; la corrección ya está en preparación y es previa a mainnet.
4. **Indexación y analítica inmaduras** (A.6, B). Sin subgrafos ni capa de indexación consolidada: el dashboard del ecosistema depende de una tubería propia aún bloqueada tras el ejercicio de validación. Implicación: sin datos propios ordenados no hay supervisión monetaria seria ni tablero público.
5. **Sin cuentas inteligentes (ERC-4337)** (A.2). La identidad avanza por el Validador con passkeys, pero los participantes no tienen cuentas programables. Implicación: límites futuros en recuperación de cuentas, pagos patrocinados y experiencia de usuario del ecosistema.
6. **Sin capacidad ZKP** (A.5). No hay forma de probar cumplimiento (KYC) sin exponer los datos del participante. Implicación: la privacidad del cumplimiento queda apoyada en procesos, no en criptografía; es una deuda si el sistema escala a terceros.
7. **Sin ruta post-cuántica** (A.5). Hueco menor y casi universal en la industria. Implicación: ninguna hoy; conviene solo dejarlo registrado para revisión anual.

## Extensiones propias — donde el sistema supera al mapa

- **La cerca**: membresía personal e intransferible, con todo el intercambio firmado en cadena dentro del perímetro.
- **El 1 % como motor de demanda**: comisión en transferencias y servicios, capturada y recolocada a manos nuevas dentro de la cerca; señoreaje como renta del sistema.
- **La cristalización 99/1**: emisión contra BNB con el 99 % preso en una bóveda perpetua sin función de retiro.
- **La serie ISO_f universal**: 161 monedas fiduciarias por código ISO 4217, con lista congelada por hash y registro como única fuente de verdad.
- **La doble tasa por regla**: toda respuesta de intercambio muestra la tasa oficial BCV y la paralela, siempre juntas.
- **El FOREX de firmas**: ventana de 60 segundos a precio uniforme con liquidación atómica por lotes, sin AMM ni pools.
- **El CommodityRegistry propio**: 77 símbolos de mercancías y 6 índices como capa del sistema, no como tokens sueltos.
- **Las puertas KYC de acuñación**: ningún _f nace sin ingreso de fondos identificado; en Venezuela se recibe VES en efectivo o bancario contra esa puerta.
- **Los contratos respaldados por tokens**: documento PDF e instancia en cadena como una sola captura, con liquidación contra el hash del contrato.
- **El custodio de claves por ventanas**: custodia local cifrada con firma remota sin exportar la llave y ventanas temporales con latido (fase de idea).

## Límites de esta validación

Esta matriz valida **amplitud y terminología**: que ningún dominio entero del territorio Web3 falte sin decisión, y que cada pieza de la casa se nombre con el vocabulario estándar. **No valida corrección ni seguridad**: eso lo hacen la batería de pruebas, la verificación pública de contratos y el panel interdisciplinario, caso por caso. El mapa es un wiki comunitario de profundidad desigual, escrito en chino y centrado en Ethereum, mientras la casa vive en BSC: varios «No aplica» son consecuencia de esa diferencia de territorio, no carencias. Donde las fuentes no constaban, el veredicto es «A verificar» y no una afirmación.
