"""Texto del contrato de agencia comercial de Codeintime LLC (es, en y variante Ecuador). Lo usa generar_contratos.py.

Redactado como contrato estándar el 14-oct-2026 siguiendo lo que dijo Scala Value (correos del 23-sep al 13-oct-2026):
firma por el Manager de la LLC (nunca Rafa), sin EIN ni nombre de banco, factura sin IVA, pago desde una cuenta a
nombre de la LLC, agente independiente sin poder de firma. La comprobación punto por punto está en
Revision-Scala-2026-10-14.md.
"""

LLC = {
    'es': 'CODEINTIME LLC, sociedad de responsabilidad limitada constituida el 8 de julio de 2025 conforme a la ley del Estado de Wyoming (Estados Unidos), con domicilio en 407 Lincoln Road, Suite 708, Miami Beach, FL 33139 (Estados Unidos) y correo info@codeintime.com, representada por Dña. Andrea Donoso, en su condición de Manager y con facultades suficientes para este acto (en adelante, «la Empresa»).',
    'en': 'CODEINTIME LLC, a limited liability company formed on 8 July 2025 under the laws of the State of Wyoming (United States), with its address at 407 Lincoln Road, Suite 708, Miami Beach, FL 33139 (United States) and email info@codeintime.com, represented by Ms Andrea Donoso, in her capacity as Manager, duly authorised for this purpose (hereinafter, "the Company").',
}

T = {
'es': dict(
    titulo='Contrato de agencia comercial',
    reunidos='REUNIDOS',
    de_una='De una parte,',
    de_otra='Y de otra parte,',
    capacidad='Ambas partes se reconocen mutuamente capacidad legal suficiente para obligarse y, a tal efecto,',
    exponen_t='EXPONEN',
    exponen=[
        'Que la Empresa se dedica al desarrollo de software a medida, a las soluciones de inteligencia artificial y a la comercialización de las herramientas de su catálogo, y desea ampliar su clientela mediante agentes comerciales independientes.',
        'Que el Agente es un profesional independiente con experiencia comercial y cartera de contactos propia, interesado en promover los servicios de la Empresa.',
        'Que ambas partes acuerdan formalizar este contrato de agencia comercial, que se rige por las siguientes',
    ],
    clausulas_t='CLÁUSULAS',
    clausulas=[
        ('Objeto', [
            'El Agente se obliga, de manera continuada y a cambio de la comisión pactada, a promover por cuenta de la Empresa la contratación de sus servicios (desarrollo de software a medida, inteligencia artificial y las herramientas de su catálogo) entre empresas y profesionales, actuando como intermediario independiente.',
            'La actividad del Agente consiste en identificar clientes potenciales, presentarles la Empresa y sus servicios, recabar sus necesidades y trasladar cada oportunidad a la Empresa. La solución, el precio, los plazos y las condiciones los fija siempre la Empresa, que es quien contrata directamente con el cliente.',
        ]),
        ('Ausencia de representación', [
            'El Agente no ostenta poder de representación de la Empresa. No puede negociar en firme, aceptar ni firmar contratos, presupuestos, pedidos u ofertas en nombre de la Empresa, ni comprometer precios, plazos, alcances o condiciones, ni recibir cobros ni anticipos de clientes.',
            'Toda propuesta la emite, firma y remite al cliente la Empresa, que decide libremente si contrata o no.',
            'El Agente se presenta ante los clientes como «Agente comercial independiente» de Codeintime y no como empleado, directivo o apoderado de la Empresa. No dispone de local ni instalaciones de la Empresa.',
        ]),
        ('Independencia y no exclusividad', [
            'El Agente organiza su actividad con sus propios medios, organización y horarios, sin sujeción a jornada ni a instrucciones de la Empresa más allá de las indicaciones comerciales razonables sobre sus servicios. No existe relación laboral ni retribución fija.',
            'El contrato no es exclusivo para ninguna de las partes. El Agente puede trabajar para otras empresas y la Empresa puede tener otros agentes y vender directamente.',
            'Mientras dure el contrato, el Agente no ofrecerá a los clientes que presente a la Empresa servicios de terceros que compitan con los que la Empresa les haya propuesto.',
            'El Agente está dado de alta como trabajador autónomo o actúa mediante su propia sociedad, y es el único responsable de sus impuestos, cotizaciones y obligaciones formales.',
        ]),
        ('Cliente aportado', [
            'Se considera cliente aportado por el Agente el que este comunique a la Empresa por correo electrónico, con el nombre de la empresa y de la persona de contacto, siempre que la Empresa no tuviera ya una relación o conversación abierta con él. La Empresa confirmará o rechazará el registro en un plazo de cinco días hábiles; si no contesta, el registro se entiende aceptado.',
            'El registro vale doce meses desde su confirmación. Si en ese tiempo no se firma ningún proyecto, el Agente puede renovarlo si sigue trabajando la oportunidad.',
        ]),
        ('Comisión', [
            'Por cada proyecto que la Empresa firme con un cliente aportado, el Agente recibe una comisión del 30 % del importe del proyecto según el presupuesto aceptado por el cliente, sin impuestos.',
            'Si el Agente presenta a la Empresa a un tercero (por ejemplo, una gestoría, una agencia o un profesional) que a su vez le aporte clientes, cada proyecto de esos clientes genera un 30 % en total: un 20 % para el tercero y un 10 % para el Agente. La Empresa paga a cada uno su parte directamente y firma con el tercero su propio acuerdo.',
            'La comisión se devenga cuando el cliente realiza el primer pago del proyecto. Si el cliente no llega a pagar el primer pago, no hay comisión.',
            'Sobre las cuotas de mantenimiento o suscripción que un cliente aportado pague a la Empresa durante los doce meses siguientes al primer pago de su proyecto, el Agente recibe una comisión del 10 % del importe facturado, sin impuestos. Esta comisión se devenga con cada cobro del cliente y se factura y paga como las demás. Pasados esos doce meses, el mantenimiento no genera comisión.',
        ]),
        ('Gastos', [
            'Los gastos del Agente (desplazamientos, comidas, eventos, herramientas) corren de su cuenta, salvo que la Empresa autorice por escrito un gasto concreto antes de que se produzca.',
        ]),
        ('Facturación y pago', [
            'Los clientes de la Empresa pagan normalmente un primer pago de alrededor del 40 % al empezar el proyecto y el resto en pagos posteriores. La Empresa comunica al Agente por correo electrónico la recepción de ese primer pago dentro de los cinco días hábiles siguientes.',
            'El Agente emite por cada comisión una factura a nombre de Codeintime LLC, con los datos de la Empresa que figuran en este contrato, su NIF, su domicilio fiscal, el concepto y la cuenta bancaria (IBAN) en la que quiere cobrar. La factura no lleva IVA por tratarse de servicios prestados a una empresa establecida fuera de la Unión Europea (artículo 69 de la Ley 37/1992), y la Empresa no practica retención alguna.',
            'La Empresa paga la factura por transferencia bancaria, en euros, desde una cuenta a nombre de Codeintime LLC, dentro de los quince días siguientes a su recepción, de modo que el Agente cobra su comisión completa, el 30 % del proyecto, poco después del primer pago del cliente.',
            'Si el proyecto se cancela y el cliente acaba pagando menos del presupuesto aceptado, la comisión se recalcula sobre lo efectivamente cobrado y la diferencia se descuenta de las siguientes comisiones del Agente o, si no las hay, el Agente la devuelve en un plazo de treinta días.',
        ]),
        ('Forma de trabajar', [
            'El Agente usa el correo de empresa que la Empresa le facilita para escribir a los clientes en su nombre, y lo emplea solo para esa finalidad.',
            'El Agente solo envía correos personalizados, uno a uno. No hace envíos masivos ni compra o usa bases de datos sin el consentimiento que exige la normativa de protección de datos.',
            'El Agente no hace promesas sobre plazos, precios, resultados o características que la Empresa no haya confirmado por escrito.',
            'El Agente informa a la Empresa de las oportunidades en curso con la periodicidad que acuerden, y las partes pueden celebrar reuniones de seguimiento de común acuerdo.',
        ]),
        ('Material, marca y propiedad intelectual', [
            'La Empresa entrega al Agente vídeos, dossieres y demás material comercial, y le autoriza a usar la marca Codeintime solo para promover sus servicios mientras dure el contrato. Al terminar, el Agente deja de usarlos y borra o devuelve el material.',
            'Todos los derechos sobre el material, las marcas, el software y las propuestas de la Empresa son y siguen siendo de la Empresa. Este contrato no cede al Agente ningún derecho sobre ellos.',
        ]),
        ('Confidencialidad y protección de datos', [
            'Cada parte guarda en secreto la información de la otra y de sus clientes a la que tenga acceso (precios, propuestas, código, datos de clientes) durante el contrato y dos años después.',
            'Cada parte cumple por su cuenta la normativa de protección de datos en el tratamiento de los datos personales que maneje. El Agente solo comparte con la Empresa los datos de contacto necesarios para preparar la propuesta al cliente, y los trata conforme al Reglamento (UE) 2016/679.',
        ]),
        ('Duración y terminación', [
            'El contrato empieza en la fecha de su firma y dura tres meses. Si al terminar ese plazo las partes siguen trabajando juntas, se convierte en un contrato por tiempo indefinido.',
            'Cualquiera de las partes puede terminarlo por correo electrónico con el preaviso que marca la Ley 12/1992, sobre el Contrato de Agencia: un mes por cada año de vigencia, con un máximo de seis meses. Durante el primer año, el preaviso es de un mes.',
            'Cualquiera de las partes puede terminarlo sin preaviso si la otra incumple gravemente el contrato.',
            'Tras la terminación, el Agente sigue cobrando la comisión de los proyectos que la Empresa firme con sus clientes aportados dentro de los tres meses siguientes, cuando se deban principalmente a su trabajo.',
        ]),
        ('Disposiciones generales', [
            'Este contrato recoge el acuerdo completo entre las partes sobre su objeto y sustituye cualquier acuerdo o comunicación anterior sobre el mismo.',
            'Cualquier modificación se hace por escrito y con la aceptación de ambas partes.',
            'Si alguna cláusula resultara nula o inaplicable, el resto del contrato sigue en vigor.',
            'El Agente no puede ceder este contrato ni los derechos que nacen de él a terceros sin el consentimiento escrito de la Empresa.',
            'Las comunicaciones entre las partes se hacen por correo electrónico a las direcciones indicadas en este contrato.',
        ]),
        ('Ley y tribunales', [
            'El contrato se rige por la ley española, en particular por la Ley 12/1992, de 27 de mayo, sobre el Contrato de Agencia. Para cualquier conflicto son competentes los juzgados del domicilio del Agente.',
        ]),
    ],
    cierre='Y, en prueba de conformidad, las partes firman este contrato por duplicado, a un solo efecto, en la fecha de la última firma.',
    firma_llc='Por CODEINTIME LLC',
    firma_llc_cargo='Andrea Donoso, Manager',
    firma_ag='El Agente',
    firma_lineas=['Firma', 'Nombre', 'Fecha'],
),
'en': dict(
    titulo='Commercial agency agreement',
    reunidos='PARTIES',
    de_una='On the one hand,',
    de_otra='And on the other hand,',
    capacidad='Both parties acknowledge that they have sufficient legal capacity to enter into this agreement and, to that end,',
    exponen_t='RECITALS',
    exponen=[
        'The Company develops custom software and artificial intelligence solutions and markets the tools in its catalogue, and wishes to expand its client base through independent commercial agents.',
        'The Agent is an independent professional with commercial experience and his own network of contacts, and is interested in promoting the Company\'s services.',
        'Both parties agree to enter into this commercial agency agreement, which is governed by the following',
    ],
    clausulas_t='CLAUSES',
    clausulas=[
        ('Purpose', [
            'The Agent undertakes, on a continuing basis and in exchange for the agreed commission, to promote on behalf of the Company the contracting of its services (custom software development, artificial intelligence and the tools in its catalogue) among companies and professionals, acting as an independent intermediary.',
            'The Agent\'s activity consists of identifying potential clients, introducing the Company and its services to them, gathering their needs and passing each opportunity on to the Company. The solution, price, timeline and terms are always set by the Company, which contracts directly with the client.',
        ]),
        ('No authority to represent', [
            'The Agent has no authority to represent the Company. The Agent may not negotiate on a binding basis, accept or sign contracts, quotes, orders or offers on behalf of the Company, commit to prices, timelines, scope or terms, or receive payments or advances from clients.',
            'Every proposal is issued, signed and sent to the client by the Company, which freely decides whether or not to contract.',
            'The Agent presents himself to clients as an "Independent commercial agent" of Codeintime and not as an employee, officer or authorised representative of the Company. The Agent does not have premises or facilities of the Company.',
        ]),
        ('Independence and non-exclusivity', [
            'The Agent organises his activity with his own means, organisation and schedule, without being subject to working hours or to instructions from the Company beyond reasonable commercial guidance about its services. There is no employment relationship and no fixed remuneration.',
            'This agreement is not exclusive for either party. The Agent may work for other companies, and the Company may have other agents and sell directly.',
            'While this agreement is in force, the Agent will not offer the clients he introduces to the Company third-party services that compete with those the Company has proposed to them.',
            'The Agent is registered as self-employed (autónomo) or acts through his own company, and is solely responsible for his own taxes, social security contributions and formal obligations.',
        ]),
        ('Introduced client', [
            'A client is considered introduced by the Agent when the Agent notifies the Company by email, with the name of the company and of the contact person, provided that the Company did not already have a relationship or an open conversation with that client. The Company will confirm or reject the registration within five business days; if it does not reply, the registration is deemed accepted.',
            'The registration is valid for twelve months from its confirmation. If no project is signed within that period, the Agent may renew it if he keeps working on the opportunity.',
        ]),
        ('Commission', [
            'For each project the Company signs with an introduced client, the Agent receives a commission of 30% of the project amount according to the budget accepted by the client, excluding taxes.',
            'If the Agent introduces the Company to a third party (for example, an accounting firm, an agency or a professional) who in turn brings clients, each project from those clients generates 30% in total: 20% for the third party and 10% for the Agent. The Company pays each of them directly and signs its own agreement with the third party.',
            'The commission accrues when the client makes the first payment for the project. If the client never makes the first payment, there is no commission.',
            'On the maintenance or subscription fees that an introduced client pays the Company during the twelve months following the first payment for the project, the Agent receives a commission of 10% of the amount invoiced, excluding taxes. This commission accrues with each payment by the client and is invoiced and paid like any other. After those twelve months, maintenance generates no commission.',
        ]),
        ('Expenses', [
            'The Agent\'s expenses (travel, meals, events, tools) are borne by the Agent, unless the Company authorises a specific expense in writing before it is incurred.',
        ]),
        ('Invoicing and payment', [
            'The Company\'s clients normally make a first payment of around 40% when the project starts and pay the rest later. The Company notifies the Agent by email of the receipt of that first payment within the following five business days.',
            'For each commission, the Agent issues an invoice to Codeintime LLC with the Company details stated in this agreement, his tax identification number, his tax address, the description and the bank account (IBAN) where he wishes to be paid. The invoice carries no VAT, as the services are supplied to a business established outside the European Union (article 69 of Spanish VAT Law 37/1992), and the Company makes no withholding.',
            'The Company pays the invoice by bank transfer, in euros, from a bank account in the name of Codeintime LLC, within fifteen days of receiving it, so that the Agent receives his full commission, 30% of the project, shortly after the client\'s first payment.',
            'If the project is cancelled and the client ends up paying less than the accepted budget, the commission is recalculated on the amount actually collected, and the difference is deducted from the Agent\'s next commissions or, if there are none, the Agent repays it within thirty days.',
        ]),
        ('Way of working', [
            'The Agent uses the company email address provided by the Company to write to clients on its behalf, and uses it only for that purpose.',
            'The Agent only sends personalised, one-to-one emails. He does not send mass mailings, nor buy or use databases without the consent required by data protection law.',
            'The Agent makes no promises about timelines, prices, results or features that the Company has not confirmed in writing.',
            'The Agent keeps the Company informed of open opportunities at the frequency the parties agree, and the parties may hold follow-up meetings by mutual agreement.',
        ]),
        ('Material, brand and intellectual property', [
            'The Company provides the Agent with videos, brochures and other sales material, and authorises him to use the Codeintime brand solely to promote its services while this agreement is in force. When it ends, the Agent stops using them and deletes or returns the material.',
            'All rights in the Company\'s material, trademarks, software and proposals are and remain the Company\'s. This agreement does not assign any right in them to the Agent.',
        ]),
        ('Confidentiality and data protection', [
            'Each party keeps confidential the information of the other party and of its clients to which it has access (prices, proposals, code, client data) during this agreement and for two years after it ends.',
            'Each party complies on its own account with data protection law in processing the personal data it handles. The Agent only shares with the Company the contact details needed to prepare the proposal for the client, and processes them in accordance with Regulation (EU) 2016/679.',
        ]),
        ('Term and termination', [
            'This agreement starts on the date it is signed and lasts three months. If, when that period ends, the parties continue working together, it becomes an agreement for an indefinite term.',
            'Either party may terminate it by email with the notice required by Spanish Law 12/1992 on Agency Contracts: one month for each year in force, up to a maximum of six months. During the first year, the notice period is one month.',
            'Either party may terminate it without notice if the other party seriously breaches this agreement.',
            'After termination, the Agent continues to receive the commission on projects the Company signs with his introduced clients within the following three months, when they are mainly due to his work.',
        ]),
        ('General provisions', [
            'This agreement contains the entire agreement between the parties on its subject matter and supersedes any prior agreement or communication on it.',
            'Any amendment must be made in writing and accepted by both parties.',
            'If any clause is found to be void or unenforceable, the rest of the agreement remains in force.',
            'The Agent may not assign this agreement or the rights arising from it to third parties without the Company\'s written consent.',
            'Communications between the parties are made by email to the addresses stated in this agreement.',
        ]),
        ('Governing law and courts', [
            'This agreement is governed by Spanish law, in particular Law 12/1992 of 27 May on Agency Contracts. The courts of the Agent\'s domicile have jurisdiction over any dispute.',
        ]),
    ],
    cierre='In witness whereof, the parties sign this agreement in two counterparts, to a single effect, on the date of the last signature.',
    firma_llc='For CODEINTIME LLC',
    firma_llc_cargo='Andrea Donoso, Manager',
    firma_ag='The Agent',
    firma_lineas=['Signature', 'Name', 'Date'],
),
}

# direccion: la que dio cada uno por correo el 13-oct-2026 (confirmar que es la fiscal). nif: NIF o RUC; si falta,
# el contrato dice que lo indicará en cada factura. Scala Value (13-oct) pide los contratos cumplimentados del todo.
AGENTES = [
    dict(slug='Pedro-Latorre', nombre='Pedro Latorre', ciudad='Jaén', direccion='Calle La Rioja, nº 1, 3º A, 23009 Jaén', nif='', correo='pedrolatorremadrid@gmail.com', lang='es'),
    dict(slug='Lorenzo-Morbiani', nombre='Lorenzo Morbiani', ciudad='Barcelona', direccion='Carrer del Francolí 23b, 3º 1ª, 08006 Barcelona', nif='', correo='morbiani.lorenzo@gmail.com', lang='es'),
    dict(slug='Daniel-Granell', nombre='Daniel Granell', ciudad='A Coruña', direccion='', nif='', correo='danielosky68@gmail.com', lang='es'),
    dict(slug='Daniel-van-der-Vlag', nombre='Daniel van der Vlag', ciudad='Madrid', direccion='', nif='', correo='daanvandervlag@gmail.com', lang='en'),
]


def parrafo_agente(ag, lang):
    """Encabezado del agente: con dirección completa y NIF/RUC si los tenemos; si no, ciudad y la nota de la factura."""
    pais = {'es': 'España', 'en': 'Spain', 'es_ec': 'Ecuador'}[lang]
    doc = {'es': 'NIF', 'en': 'tax identification number', 'es_ec': 'RUC'}[lang]
    lugar = ag.get('direccion') or ag['ciudad']
    nif = ag.get('nif')
    if lang == 'en':
        s = f"{ag['nombre']}, of legal age, " + (f"with {doc} {nif} and " if nif else "with ") + \
            f"address at {lugar} ({pais}) and email {ag['correo']}, acting on his own behalf as an independent professional (hereinafter, \"the Agent\")."
        if not nif:
            s += ' The Agent will state his tax identification number and tax address on every invoice issued to the Company.'
    else:
        s = f"{ag['nombre']}, mayor de edad, " + (f"con {doc} {nif} y " if nif else "con ") + \
            f"domicilio en {lugar} ({pais}) y correo {ag['correo']}, que actúa en su propio nombre como profesional independiente (en adelante, «el Agente»)."
        if not nif:
            s += f' El Agente indicará su {doc} y su domicilio fiscal en cada factura que emita a la Empresa.'
    return s


# Variante para un agente que vive en Ecuador: no es autónomo español ni le aplica la Ley 12/1992.
import copy as _copy
_ec = _copy.deepcopy(T['es'])
_ec['titulo'] = 'Contrato de colaboración comercial'
_ec['exponen'][-1] = 'Que ambas partes acuerdan formalizar este contrato de colaboración comercial, que se rige por las siguientes'
for _tit, _ps in _ec['clausulas']:
    for _i, _p in enumerate(_ps):
        if _p.startswith('El Agente está dado de alta'):
            _ps[_i] = 'El Agente ejerce su actividad como profesional independiente conforme a la normativa de Ecuador y es el único responsable de sus impuestos, cotizaciones y obligaciones formales.'
        elif _p.startswith('El Agente emite por cada comisión una factura'):
            _ps[_i] = 'El Agente emite por cada comisión una factura a nombre de Codeintime LLC, con los datos de la Empresa que figuran en este contrato, su número de RUC, su domicilio fiscal, el concepto y la cuenta bancaria en la que quiere cobrar. La Empresa no practica retención alguna; los impuestos que correspondan en Ecuador son responsabilidad del Agente.'
        elif _p.startswith('La Empresa paga la factura por transferencia bancaria, en euros'):
            _ps[_i] = 'La Empresa paga la factura por transferencia bancaria, en la moneda que acuerden las partes, desde una cuenta a nombre de Codeintime LLC, dentro de los quince días siguientes a su recepción, de modo que el Agente cobra su comisión completa, el 30 % del proyecto, poco después del primer pago del cliente.'
        elif _p.startswith('Cualquiera de las partes puede terminarlo por correo electrónico con el preaviso'):
            _ps[_i] = 'Cualquiera de las partes puede terminarlo por correo electrónico con un mes de preaviso.'
        elif _p.startswith('El contrato se rige por la ley española'):
            _ps[_i] = 'El contrato se rige por la ley española. Para cualquier conflicto, las partes se someten a los juzgados de Valencia (España).'
T['es_ec'] = _ec
LLC['es_ec'] = LLC['es']

AGENTES = [a for a in AGENTES if a['slug'] != 'Daniel-Granell'] + [
    dict(slug='Manuel-Duenas', nombre='Carlos Manuel Intriago Dueñas', ciudad='Quito', direccion='Av. Eloy Alfaro y Amable Arauz, sector Conocoto, Quito', nif='', correo='carlosmanuel-in@hotmail.com', lang='es_ec'),
]
