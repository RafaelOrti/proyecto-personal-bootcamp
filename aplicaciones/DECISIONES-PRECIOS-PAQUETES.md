# Decisiones de precio y composición de los 5 productos de salida (31-oct-2026)

Salen de preparar el material comercial de los 5 productos. `marketing/precios-oficiales.md` es el que manda,
pero hoy no recoge ninguno de los paquetes: los dossieres usan los precios de `PRODUCTO.md`, del catálogo y de
`VENDIBILIDAD-ESPANA.md`. Cuando decidas, se pasa a `precios-oficiales.md` y se regeneran los PDF
(`node build-pdf.mjs` en cada carpeta).

## Precios que llevan hoy los dossieres

| Producto | Implantación | Cuota | Material |
|---|---|---|---|
| Enlace Fiscal | 4.000-6.000 € (Verifactu) / 8.000-12.000 € (Completo B2B) | 190 / 390 / 690 €/mes | `projects/codeintime/sectores/transversal/enlace-fiscal/comercial/` |
| Pedidia | 9.000-12.000 € | 400 €/mes | `projects/codeintime/sectores/transversal/pedidia/comercial/` |
| Fabricante 24/7 | 16.000-26.000 € | 750-1.400 €/mes | `empresa/aplicaciones/industria-manufactura/fabricante-24-7/` |
| Clínica llena | 8.000-12.000 € (una clínica) | 500-700 €/mes | `projects/codeintime/sectores/salud-clinicas/retoma/comercial/` |
| Promotora | 10.000-14.000 € (hasta 2 promociones) + 1.500 € por promoción más | 550-750 €/mes + 90 €/mes por promoción más | `empresa/aplicaciones/construccion-inmobiliaria/promotora/` |

## Conflictos por decidir

### Generales
- [ ] **Pasar los 5 paquetes a `precios-oficiales.md`** (hoy no está ninguno).
- [ ] **Contacto del cierre de los dossieres:** todos ponen «Codeintime · info@codeintime.com». ¿Empresa nueva y otro correo? Se cambia con `CONTACTO="..." node build-pdf.mjs`.

### Fabricante 24/7 (Ofertec + configurador 3D, Conformia, Averix)
- [ ] La cuota mínima del paquete (750 €/mes) es menor que la suma de los mínimos de las apps sueltas (~1.250 €/mes).
- [ ] `SECTOR.md` incluye Planta 3D; el catálogo no. El dossier sigue el catálogo.
- [ ] El perfil B (~21.000 € + 1.100 €/mes) es un punto intermedio inventado, no un tramo publicado.

### Clínica llena (Pacientia con Anamnia, Portal Doc, Retoma, Descuelga)
- [ ] La cuota por clínica del grupo es de 125-175 €/mes según `retoma/PRODUCTO.md` y de 300-500 €/mes según VENDIBILIDAD 8.2. Los 125-175 € quedan por debajo de Retoma sola (300 €/mes).
- [ ] ¿Los tramos del grupo cubren las 5 apps o solo Retoma?
- [ ] La veterinaria cobra 300-500 €/mes por centro: más que el grupo dental y con menos apps.
- [ ] El precio de grupo llega hasta 13 clínicas, pero se vende a grupos de 3-50.
- [ ] `retoma/PRODUCTO.md` dice que el paquete es Pacientia + Llamadas + Retoma + Portal Doc; el catálogo dice Anamnia + Descuelga.

### Pedidia
- [ ] «Planta y pedidos» y «Administración sin teclear» llevan apps distintas en `PRODUCTO.md`, VENDIBILIDAD y el catálogo.
- [ ] El conector para un segundo ERP (1.500-3.000 €) solo sale del PLAN.

### Promotora (Promora, Zaguán, Repasa + Diligens AMLR de serie)
- [ ] El catálogo no nombra Diligens; el resto de fuentes dicen que va de serie.
- [ ] Puesta en marcha AMLR de 1.500 €: ¿va aparte o incluida? Hoy no se cobra aparte.
- [ ] «Una venta más paga el año» no cuadra; el material dice «dos ventas pagan el primer año».
- [ ] Postventa (15 h/mes) y hora a 35 € son estimaciones.
- [ ] `promora/PRODUCTO.md` sigue diciendo mercado «Valencia, Alicante y Costa Blanca» (ahora es nacional).

### Planta 3D / paquete «Planta y pedidos»
- [ ] «Planta y pedidos» sale a 19.200-30.800 € en `planta-3d/PRODUCTO.md` y a 12.000-18.000 € + 600-800 €/mes en `industria-manufactura/SECTOR.md` (fila Ritmia). El dossier de Planta 3D usa el de PRODUCTO.md.

### Carbonia
- [ ] `CATALOGO-ABRIL-2027.md` pone 9.000-14.000 € («transitario más»); `PRODUCTO.md` da 6.000-9.000 € + 250 €/mes al importador y 9.000-14.000 € al transitario. El dossier usa PRODUCTO.md.

### Lotea
- [ ] `lotea/PRODUCTO.md` da «Planta y pedidos» a 12.000-18.000 € + 600-800 €/mes (estudio del 21-oct) y a 12.000-20.000 € + 600-900 €/mes (sección del 23-oct).
- [ ] La implantación de Lotea dice incluir «configuración EUDR», pero el módulo EUDR se cobra aparte (3.000-5.000 € + 150 €/mes); VENDIBILIDAD dice «incluido o 3.000 € como módulo».

### Gobernalle
- [ ] `PRODUCTO.md` dice «incluido en los paquetes grandes (más de 25.000 €)» pero cita «Administración sin teclear» (12.000-15.000 €) y «Planta y pedidos» (12.000-30.800 € según la fuente), que cuestan menos. La cifra sale en la pág. 12 del dossier.

### Conectores ERP
- [ ] Pedidia dice que su implantación (9.000-12.000 €) incluye un conector; Conectores ERP lo cobra aparte (1.500-3.000 €).
- [ ] El PRODUCTO.md del conector da Cobria a 300 €/mes; el de Cobria la vende con Caja y conciliación a 8.000-10.000 € + 380 €/mes.
- [ ] `precios-oficiales.md` llama «Conector estándar 2.900 €» al paquete Verifactu de Enlace Fiscal: mismo nombre que otro producto.

### Cobria
- [ ] `precios-oficiales.md` paga a la gestoría un 10 % por cliente derivado (mín. 250 €); `PRODUCTO.md` dice que revende a 70-110 €/mes y se lleva un 20 %.
- [ ] `VENDIBILIDAD-ESPANA.md` mantiene el precio viejo (6.000-9.000 € + 300 €/mes); PRODUCTO.md: 8.000-10.000 € + 380 €/mes.

### Facturnia
- [ ] `precios-oficiales.md` (sección 2, Verifactu) da mantenimiento a 190/390/690 €/mes; Facturnia se vende a 79/149/249 €/mes por número de clientes (PRODUCTO.md).

### Resilienza
- [ ] `banca-seguros/SECTOR.md` línea 55 mantiene el precio viejo (4.500-7.500 € + 1.900-3.900 €/año); el resto: 8.000-10.000 € + 2.900 €/año.

### Otras decisiones abiertas
- [ ] **Rescate de software:** auditoría a 3.000 € (VENDIBILIDAD) o 490 € (`precios-oficiales.md`, línea 42).
- [ ] **Programa piloto:** implantación a mitad, 3 meses de cuota incluidos, cuota congelada 2 años (`programa-piloto/`). Hablar con Christian.
- [ ] **Demos en línea:** segundo servidor `t4g.medium` (~30 €/mes) para Fabricante 24/7, Clínica llena y Promotora.
- [ ] **SSH del EC2** abierto a la IP 84.78.251.196: ¿se queda o se cierra?
