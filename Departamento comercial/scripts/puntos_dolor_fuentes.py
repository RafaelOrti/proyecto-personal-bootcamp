"""Fuentes citadas en los documentos de puntos de dolor: clave -> (título, organización y año, URL).

Todas abiertas y comprobadas en octubre de 2026. Cuando la cifra viene de un medio que cita el
estudio, o de un proveedor de software, se dice en la organización para que el comercial lo sepa.
"""

FUENTES = {
    # ------------------------------------------------------------- normativa (BOE)
    'rd513': ('Real Decreto 513/2017, Reglamento de instalaciones de protección contra incendios (arts. 21-23 y anexo II)', 'BOE, texto consolidado', 'https://www.boe.es/buscar/act.php?id=BOE-A-2017-6606'),
    'ley21': ('Ley 21/1992 de Industria, art. 34 (cuantía de las sanciones)', 'BOE, texto consolidado', 'https://www.boe.es/eli/es/l/1992/07/16/21/con'),
    'rite': ('Real Decreto 1027/2007, Reglamento de instalaciones térmicas en los edificios (RITE), art. 27', 'BOE, texto consolidado', 'https://www.boe.es/buscar/act.php?id=BOE-A-2007-15820'),
    'rd88': ('Real Decreto 88/2013, ITC AEM 1 Ascensores (apartado 5.4)', 'BOE, texto consolidado', 'https://www.boe.es/eli/es/rd/2013/02/08/88/con'),
    'rd1215': ('Real Decreto 1215/1997, equipos de trabajo, art. 4.4', 'BOE, texto consolidado', 'https://www.boe.es/buscar/act.php?id=BOE-A-1997-17824'),
    'lau': ('Ley 29/1994 de Arrendamientos Urbanos, art. 36 (fianza)', 'BOE, texto consolidado', 'https://www.boe.es/buscar/act.php?id=BOE-A-1994-26003'),
    'ley15': ('Ley 15/2009 del contrato de transporte terrestre de mercancías, arts. 73-79 (mudanzas)', 'BOE, texto consolidado', 'https://www.boe.es/eli/es/l/2009/11/11/15/con'),
    'rd1457': ('Real Decreto 1457/1986, talleres de reparación de vehículos, arts. 14 y 16', 'BOE, texto consolidado', 'https://www.boe.es/eli/es/rd/1986/01/10/1457/con'),
    'et': ('Estatuto de los Trabajadores, art. 34.9 (registro de jornada)', 'BOE, texto consolidado', 'https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430'),
    'lisos': ('Ley sobre Infracciones y Sanciones en el Orden Social (LISOS), arts. 7.5 y 40.1.b', 'BOE, texto consolidado (actualizado a 3-10-2026)', 'https://www.boe.es/buscar/act.php?id=BOE-A-2000-15060'),
    'rd1007': ('Real Decreto 1007/2023 (Verifactu), disposición final cuarta tras el Real Decreto-ley 15/2025', 'BOE, texto consolidado', 'https://www.boe.es/buscar/act.php?id=BOE-A-2023-24840'),
    'lgt': ('Ley 58/2003 General Tributaria, art. 201 bis (sistemas de facturación)', 'BOE, texto consolidado', 'https://www.boe.es/buscar/act.php?id=BOE-A-2003-23186'),
    'ley56': ('Ley 56/2007, art. 2 bis (factura electrónica entre empresas, introducido por la Ley 18/2022)', 'BOE, texto consolidado', 'https://www.boe.es/eli/es/l/2007/12/28/56/con'),
    'cuatrecasas': ('Reglamento de facturación electrónica obligatoria en operaciones entre empresas (RD 238/2026)', 'Cuatrecasas, 2026', 'https://www.cuatrecasas.com/es/spain/fiscalidad/art/reglamento-facturacion-electronica-obligatorio-operaciones'),
    'ley1_2025': ('Ley 1/2025 de prevención de las pérdidas y el desperdicio alimentario, arts. 5, 6 y 21', 'BOE, texto consolidado', 'https://www.boe.es/eli/es/l/2025/04/01/1/con'),
    # ------------------------------------------------------------- estadística y estudios
    'ine_tic': ('Encuesta sobre el uso de TIC y del comercio electrónico en las empresas 2024-1T 2025', 'INE, 22-10-2025', 'https://www.ine.es/dyngs/Prensa/ETICCE20241T2025.htm'),
    'eurostat_erp': ('Use of ERP, CRM and BI software by enterprises, 2025', 'Eurostat, 20-5-2026', 'https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260520-1'),
    'salesforce': ('Field service trends (encuesta a 6.500 profesionales de 40 países)', 'Salesforce, enero de 2026', 'https://www.salesforce.com/resources/articles/field-service-trends'),
    'uv_calidad': ('Modelo de costes de calidad (revisión de estudios sobre el coste de la no calidad)', 'S. Climent, Universitat de València, 2004', 'https://www.uv.es/~scliment/investigacion/2004/asepuc-modelo.pdf'),
    'conepa': ('Informe sectorial de talleres, en el dossier de prensa de Motortec 2025', 'CONEPA / IFEMA, 2025', 'https://www.ifema.es/motortec/doc/dossier-prensa-motortec-2025/dossier-prensa-motortec-2025_esp.pdf'),
    'faconauto': ('La rentabilidad de los concesionarios sube medio punto en el segundo trimestre hasta el 1,4 % (datos Faconauto)', 'Europa Press en Bolsamanía, 2025', 'https://www.bolsamania.com/noticias/ultimas/economiamotor--la-rentabilidad-de-los-concesionarios-sube-medio-punto-en-el-segundo-trimestre-hasta-el-14--20894040.html'),
    'itss': ('La Inspección de Trabajo elevó un 9 % las multas por infracciones por tiempo de trabajo en 2024 (datos del Ministerio de Trabajo)', 'El Derecho, febrero de 2025', 'https://elderecho.com/inspeccion-de-trabajo-elevo-un-9-las-multas-por-infracciones-por-tiempo-de-trabajo-en-2024'),
    'epa_horas': ('EPA, tabla 4364: horas extraordinarias pagadas y no pagadas por semana (4.º trimestre de 2023)', 'INE', 'https://www.ine.es/jaxiT3/Tabla.htm?t=4364'),
    'regdig': ('La reforma del registro horario se aplaza hasta septiembre', 'Onda Vasca, 24-7-2026', 'https://www.ondavasca.com/la-reforma-del-registro-horario-se-aplaza-hasta-septiembre/'),
    'adecco': ('XV Informe Adecco sobre absentismo (nota de prensa)', 'The Adecco Group, 14-7-2026', 'https://www.adeccogroup.com/-/media/project/adecco-group/adeccogroup/spain-content/2026-press-releases/2026-07-14-ndp-xv-informe-anual-adecco-empresa-saludable-gestion-absentismo.pdf'),
    'ardent': ('What does it cost to process an invoice? (cita el informe AP Metrics That Matter 2025 de Ardent Partners)', 'WEX (proveedor de pagos), 20-7-2026', 'https://www.wexinc.com/resources/blog/what-does-it-cost-to-process-an-invoice-ap-benchmarks-every-finance-team-should-know/'),
    'reaf': ('Los asesores creen que el sistema fiscal es en 2025 el peor de la historia (encuesta REAF)', 'Vozpópuli, 2025', 'https://www.vozpopuli.com/economia/los-asesores-creen-que-el-sistema-fiscal-es-en-2025-el-peor-de-la-historia-y-cargan-contra-el-trato-a-mutualistas.html'),
    'panko': ('Errors in operational spreadsheets (Powell, Baker y Lawson; recoge a Panko 2005)', 'Journal of Organizational and End User Computing / Dartmouth, 2009', 'https://mba.tuck.dartmouth.edu/spreadsheet/product_pubs_files/Errors.pdf'),
    'evocon': ('World-class OEE: benchmarks from more than 50 countries (más de 3.500 máquinas)', 'Evocon, 2024', 'https://evocon.com/articles/world-class-oee-industry-benchmarks-from-more-than-50-countries/'),
    'anuario_host': ('Anuario de la Hostelería de España 2025', 'Hostelería de España, 2025', 'https://otea.es/wp-content/uploads/2025/12/ANUARIO-HOSTELERIA-2025.pdf'),
    'eurostat_waste': ('Food waste and food waste prevention - estimates', 'Eurostat, 2024', 'https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Food_waste_and_food_waste_prevention_-_estimates'),
    # ------------------------------------------------------------- formación (FUNDAE)
    'fundae25': ('Balance de situación 2025 (datos a 31-3-2026)', 'FUNDAE, 2026', 'https://www.fundae.es/docs/default-source/publicaciones-y-evaluaciones/informes-y-balances/balance-de-situaci%C3%B3n-2025.pdf'),
    'rd694': ('Real Decreto 694/2017 (formación profesional para el empleo), arts. 4, 7 y 18', 'BOE, texto consolidado', 'https://www.boe.es/buscar/act.php?id=BOE-A-2017-7769'),
    'sepe_syc': ('Instrucciones sobre seguimiento y control de acciones de formación programada por las empresas', 'SEPE, 12-4-2019', 'https://www.fundae.es/docs/default-source/empresas/documentos/report_instrucci%C3%B3n-syc-fpe-2019-1-4-2019-firmadas.pdf'),
    'itss_fpe': ('Campaña de control de bonificaciones de formación en el trabajo (ejercicio 2023)', 'Inspección de Trabajo y Seguridad Social, 27-7-2026', 'https://oeitss.gob.es/content/dam/oeitss/documentos/6-0-comunicaci%C3%B3n/6-1-noticias/2026/Campa%C3%B1a%20FPE%202023%20WEB%20ITSS%20y%20Graduados%20sociales.pdf'),
    # ------------------------------------------------------------- formación, versiones en/de/fr/it (sin FUNDAE)
    'eurostat_cvt': ('Statistics on continuing vocational training in enterprises (CVTS 2020, data extracted in November 2022)', 'Eurostat, Statistics Explained', 'https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/107287.pdf'),
    'eurostat_online': ('More internet users turn to online learning in 2024', 'Eurostat, 24-1-2025', 'https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20250124-1'),
    'osha_fd': ('Directive 89/391/EEC, OSH “Framework Directive” (employer obligations: adequate safety and health training for each worker)', 'EU-OSHA', 'https://osha.europa.eu/en/legislation/directives/the-osh-framework-directive/1'),
    # ------------------------------------------------------------- llamadas
    'hbr': ('The Short Life of Online Sales Leads (Oldroyd, McElheran y Elkington, Harvard Business Review, 2011), resumido en «How fast are you?»', 'CustomerThink, 17-3-2011', 'https://customerthink.com/how_fast_are_you/'),
    'j2': ('Poor communications continue to hold back UK business (encuesta de J2 Global a 1.000 personas)', 'Business Matters, 8-3-2013', 'https://www.bmmagazine.co.uk/news/poor-communications-continue-to-hold-back-uk-business/'),
    'doctoralia': ('Doctoralia: llamadas de cliente misterioso a más de 400 clínicas', 'Medicina S/A (Brasil)', 'https://medicinasa.com.br/doctoralia-phone/'),
    'converso': ('Análisis de 3.557 llamadas a clínicas dentales del Reino Unido', 'Dentistry.co.uk, 1-7-2011', 'https://dentistry.co.uk/?p=9218'),
    'klinikare': ('Las ausencias a citas médicas cuestan hasta 7.500 euros al mes a las clínicas privadas', 'El Independiente, 29-9-2025', 'https://www.elindependiente.com/sociedad/2025/09/29/las-ausencias-a-citas-medicas-cuestan-hasta-7-500-euros-al-mes-a-las-clinicas-privadas/'),
    # ------------------------------------------------------------- IA y documentos
    'gartner': ('Gartner: 47 % of digital workers struggle to find information to be effective (encuesta a 4.861 empleados, 2022)', 'CFOtech, 10-5-2023', 'https://cfotech.co.uk/story/47-digital-workers-struggle-for-information-to-be-effective-gartner'),
    'eurostat_ia': ('Use of artificial intelligence in enterprises', 'Eurostat, 2025', 'https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Use_of_artificial_intelligence_in_enterprises'),
    # ------------------------------------------------------------- banca
    'esma_costs': ('Public statement on the 2022 Common Supervisory Action on costs and charges (ESMA35-43-3547)', 'ESMA, 6-7-2023', 'https://www.esma.europa.eu/sites/default/files/2023-07/ESMA35-43-2725_-_Public_Statement_on_2022_CSA_and_MSE.pdf'),
    'esma_suit': ('Public statement on the 2020 Common Supervisory Action on suitability (ESMA35-43-2748)', 'ESMA, 21-7-2021', 'https://www.esma.europa.eu/sites/default/files/library/esma35-43-2748_public_statement_on_2020_csa_on_suitability.pdf'),
    'esma_sost': ('Statement on the CSA on MiFID II sustainability aspects of suitability', 'ESMA, 6-5-2026', 'https://www.esma.europa.eu/sites/default/files/2026-05/ESMA35-915049491-6291_Statement_on_the_CSA_on_MiFID_II_sustainability_aspects.pdf'),
    'esma_guid': ('ESMA publishes final guidelines on MiFID II suitability requirements (ESMA35-43-3172)', 'ESMA, 23-9-2022', 'https://www.esma.europa.eu/press-news/esma-news/esma-publishes-final-guidelines-mifid-ii-suitability-requirements-0'),
    'r565': ('Reglamento Delegado (UE) 2017/565, art. 50.9 (información ex post anual de costes y gastos)', 'Texto en legislation.gov.uk, versión idéntica a la de la UE', 'https://www.legislation.gov.uk/eur/2017/565/article/50/2020-01-31'),
    'cnmv24': ('Informe anual 2024, resumen', 'CNMV, 2025', 'https://www.cnmv.es/DocPortal/Publicaciones/Informes/ResumenInformeAnualCNMV2024.pdf'),
    'boe_db': ('Resolución de la CNMV: sanción de 5.000.000 € a Deutsche Bank SAE (información, conveniencia e idoneidad)', 'BOE-A-2025-2497, 10-2-2025', 'https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-2497'),
    'boe_sab': ('Resolución de la CNMV: sanción de 1.500.000 € a Banco Sabadell (costes implícitos no informados)', 'BOE-A-2026-4960, 2-3-2026', 'https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-4960'),
    'ris': ('Call for technical advice on the Retail Investment Strategy', 'ESMA / Comisión Europea, agosto de 2026', 'https://www.esma.europa.eu/sites/default/files/2026-08/Call_for_advice_on_RIS_to_ESMA.pdf'),
    'efama': ('EFAMA-SWIFT Standardisation Survey 2016, annual report', 'EFAMA y SWIFT, 2017', 'https://efama.org/sites/default/files/press_releases/170612_Joint%20EFAMA%20SWIFT%20Standardisation%20Survey%202016%20Annual%20Report.pdf'),
    # ------------------------------------------------------------- salud
    'oms': ('Failure to take prescribed medicine for chronic diseases is a massive, world-wide problem', 'Organización Mundial de la Salud, 2003', 'https://www.who.int/news/item/01-07-2003-failure-to-take-prescribed-medicine-for-chronic-diseases-is-a-massive-world-wide-problem'),
    'swift': ('Premature discontinuation in adult psychotherapy: a meta-analysis (Swift y Greenberg)', 'Journal of Consulting and Clinical Psychology 80(4), 2012', 'https://clinica.ispa.pt/sites/default/files/37._dropout_meta_analysis.pdf'),
    'infocop_def': ('El déficit de psicólogos en la sanidad pública, un problema latente y sin solución inmediata', 'Infocop (Consejo General de la Psicología), 21-1-2025', 'https://www.infocop.es/el-deficit-de-psicologos-en-la-sanidad-publica-un-problema-latente-y-sin-solucion-inmediata/'),
    'infocop_col': ('Sigue en aumento la cifra de psicólogos colegiados en España, según el INE', 'Infocop, 27-5-2024', 'https://www.infocop.es/sigue-en-aumento-la-cifra-de-psicologos-colegiados-en-espana-segun-el-ine/'),
    'idis': ('Observatorio del sector sanitario privado 2026 (infografía)', 'Fundación IDIS, 30-4-2026', 'https://www.fundacionidis.com/uploads/informes/INFOG._Observatorio_IDIS_2026_20260430.pdf'),
    'lopdgdd': ('Ley Orgánica 3/2018 de Protección de Datos (LOPDGDD), arts. 9 y 34', 'BOE, texto consolidado', 'https://www.boe.es/buscar/act.php?id=BOE-A-2018-16673'),
    'aepd_clinica': ('Resolución de recurso de reposición, procedimiento PS/00122/2023 (multa de 7.000 € a un instituto oftalmológico)', 'Agencia Española de Protección de Datos, 2023', 'https://www.aepd.es/documento/reposicion-ps-00122-2023.pdf'),
    # Enlace Fiscal (Verifactu y factura electrónica entre empresas)
    'rd238': ('Real Decreto 238/2026, de 25 de marzo, reglamento de la factura electrónica entre empresarios y profesionales', 'BOE, 31-3-2026', 'https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-7295'),
    'hac1028': ('Orden HAC/1028/2026, de 2 de octubre, solución pública de facturación electrónica', 'BOE, 5-10-2026 (texto consolidado)', 'https://www.boe.es/buscar/pdf/2026/BOE-A-2026-20587-consolidado.pdf'),
    'hac1177': ('Orden HAC/1177/2024, especificaciones técnicas de los sistemas de facturación (Verifactu)', 'BOE, texto consolidado', 'https://www.boe.es/buscar/act.php?id=BOE-A-2024-22138'),
    'aeat_rd238': ('Real Decreto 238/2026: novedades de la factura electrónica', 'Agencia Tributaria, 2026', 'https://sede.agenciatributaria.gob.es/Sede/iva/novedades-iva/novedades-normativa-2026/real-decreto-238-2026-25-marzo.html'),
    'asest_erp': ('¿Cuánto cuesta un ERP para pymes? (entre 6.000 y 200.000 €; en el 70 % de los casos, entre 12.000 y 50.000 €)', 'ASEST (consultora de software), 12-11-2025', 'https://asest.es/story/cuanto-cuesta-un-erp-para-pymes/'),
}
