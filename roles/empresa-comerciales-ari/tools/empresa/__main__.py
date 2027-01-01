"""./empresa <comando> — las automatizaciones de la empresa. Ayuda: ./empresa -h

Cada comando comprueba antes si el rol de este equipo puede usarlo (empresa.yaml → sistema.roles_herramienta).
"""
import argparse
from pathlib import Path


def parser():
    """Todos los comandos, agrupados por área (ap.grupos): de aquí salen la ayuda y los formularios de ./empresa web."""
    ap = argparse.ArgumentParser(prog="empresa", description="Automatizaciones de la empresa")
    sub = ap.add_subparsers(dest="cmd", required=True)
    ap.grupos, seccion = {}, None

    def add(nombre, ayuda):
        ap.grupos.setdefault(seccion, []).append(nombre)
        return sub.add_parser(nombre, help=ayuda)

    seccion = "Comercial"
    s = add("lead", "Oportunidad nueva en el CRM")
    s.add_argument("cliente"); s.add_argument("--contacto", default=""); s.add_argument("--origen", default="")
    s.add_argument("--comercial", default=""); s.add_argument("--sector", default=""); s.add_argument("--nota", default="")
    add("leads", "Oportunidades por estado")
    s = add("lead-estado", "Mueve una oportunidad: nuevo, reunion, presupuesto, firmado, perdido")
    s.add_argument("numero"); s.add_argument("estado"); s.add_argument("--nota", default="")
    s = add("presupuesto", "Presupuesto desde un YAML de tareas y horas (PDF + Drive + aviso)")
    s.add_argument("entrada")
    s = add("importar", "Importa un presupuesto JSON del sistema anterior de Codeintime")
    s.add_argument("json"); s.add_argument("--comercial", default=""); s.add_argument("--sin-precio", action="store_true")
    s = add("contrato", "Contrato de desarrollo y mantenimiento listo para firmar")
    s.add_argument("numero")
    s = add("aprobar", "El CEO aprueba un presupuesto por debajo del mínimo")
    s.add_argument("numero")
    s = add("firmado", "El cliente firma: factura del primer pago y carpeta del cliente")
    s.add_argument("numero")
    add("material", "Lista el material de venta generado")
    s = add("pdf", "Convierte un HTML (material de venta) en PDF dentro de material/")
    s.add_argument("html")
    s = add("grabar", "Graba la reunión en este equipo (micrófono + altavoces) y la transcribe al terminar")
    s.add_argument("nombre", help="cliente o tema, para el nombre del archivo"); s.add_argument("--minutos", type=float)
    s = add("vigilar-reuniones", "Graba sola cada reunión del calendario con un email de la empresa (servicio en segundo plano)")
    s.add_argument("--bucle", action="store_true")
    s = add("transcribir", "Transcribe la grabación de una reunión en local y gratis (faster-whisper)")
    s.add_argument("grabacion"); s.add_argument("--modelo", default="small")

    seccion = "Operaciones"
    s = add("horas", "Apunta horas a un proyecto")
    s.add_argument("numero"); s.add_argument("horas", type=float); s.add_argument("--quien", default="")
    s.add_argument("--perfil", default="senior"); s.add_argument("--nota", default="")
    s = add("avance", "Informe de avance del mes para el cliente")
    s.add_argument("numero"); s.add_argument("--mes")
    s = add("ticket", "Abre un ticket de mantenimiento (gravedad: crítica, grave, normal, consulta)")
    s.add_argument("numero"); s.add_argument("texto"); s.add_argument("--gravedad", default="normal")
    s = add("ticket-horas", "Apunta horas a un ticket respetando los límites del plan")
    s.add_argument("ticket"); s.add_argument("horas", type=float); s.add_argument("--aprobadas", action="store_true",
                                                                                  help="el cliente ha aprobado las horas extra")
    s.add_argument("--nota", default="")
    s = add("ticket-cerrar", "Cierra un ticket")
    s.add_argument("ticket"); s.add_argument("--nota", default="")
    s = add("hito", "Factura un hito de automatizacion.pagos (el último arranca el mantenimiento)")
    s.add_argument("numero"); s.add_argument("cual", help="nombre del hito en empresa.yaml (p. ej. intermedio, entrega)")

    seccion = "Dirección y finanzas"
    s = add("factura", "Factura suelta (horas extra, otros)")
    s.add_argument("--cliente", required=True); s.add_argument("--nif", default=""); s.add_argument("--pais", default="ES")
    s.add_argument("--concepto", required=True); s.add_argument("--importe", type=float, required=True, help="Base sin IVA")
    s = add("cobrada", "Marca una factura como cobrada")
    s.add_argument("numero"); s.add_argument("--fecha")
    add("cobros", "Revisión diaria de cobros (cron)")
    add("cuotas", "Cuotas de mantenimiento del mes (cron, día 1)")
    s = add("liquidacion", "Liquidación del mes con los pagos preparados (cron, día 5)")
    s.add_argument("--mes")
    s = add("aprobar-pagos", "Segunda llave: aprueba una liquidación que preparó otra persona")
    s.add_argument("numero")
    s = add("factura-llc", "Factura de la LLC a la SL con las horas reales del mes")
    s.add_argument("--mes")
    add("calendario", "Plazos fiscales próximos (cron diario)")
    s = add("horas-extra", "Factura las horas extra de mantenimiento aprobadas (cron, fin de mes)")
    s.add_argument("--mes")
    add("renovaciones", "Avisa y aplica la subida con IPC en cada aniversario (cron diario)")
    s = add("impuestos", "Resumen del trimestre para el 303 y el 349")
    s.add_argument("--trimestre", help="AAAA-NT, p. ej. 2026-4T; por defecto el último cerrado")
    add("kpi", "KPI de la semana de cada rol (cron, lunes)")
    s = add("informe", "Informe mensual con KPI y qué mejorar (cron, día 10)")
    s.add_argument("--mes", help="AAAA-MM; por defecto el mes anterior")

    seccion = "Todos"
    s = add("panel", "Abre el panel de tu rol")
    s.add_argument("--no-abrir", action="store_true")
    s = add("paquete", "Crea el .zip instalable de un rol")
    s.add_argument("rol"); s.add_argument("--persona", default=""); s.add_argument("--datos")
    add("subir", "Copia los datos a Google Drive")
    s = add("avisar", "Manda un mensaje al canal de Zoho Cliq")
    s.add_argument("texto")
    s = add("web", "Abre la herramienta en el navegador: panel, comandos y simulador")
    s.add_argument("--puerto", type=int, default=8765); s.add_argument("--no-abrir", action="store_true")
    return ap


def main():
    a = parser().parse_args()
    from .base import permitir
    permitir(a.cmd)
    from . import crm, facturas, finanzas, informe, mantenimiento, nube, operaciones, panel, presupuesto
    from .base import ARCHIVO, avisar, euros, html_a_pdf, reglas

    match a.cmd:
        case "lead": crm.nuevo(a.cliente, a.contacto, a.origen, a.comercial, a.nota, a.sector)
        case "leads": crm.listar()
        case "lead-estado": crm.cambiar(a.numero, a.estado, a.nota)
        case "presupuesto": presupuesto.crear(a.entrada)
        case "importar":
            from .importar import desde_codeintime
            desde_codeintime(a.json, a.comercial or None, not a.sin_precio)
        case "aprobar": presupuesto.cambiar_estado(a.numero, "enviable")
        case "firmado": facturas.hito(a.numero, reglas()["pagos"][0]["hito"])
        case "material":
            for f in sorted((ARCHIVO / "material").glob("*.pdf")):
                print(f"  {f}")
        case "pdf":
            origen = Path(a.html)
            destino = html_a_pdf(origen.read_text(encoding="utf-8"), ARCHIVO / "material" / f"{origen.stem}.pdf")
            nube.subir(silencioso=True)
            print(f"  {destino}")
        case "grabar":
            from .reuniones import grabar
            grabar(a.nombre, a.minutos)
        case "vigilar-reuniones":
            from .reuniones import vigilar
            vigilar(a.bucle)
        case "transcribir":
            from .reuniones import transcribir
            transcribir(a.grabacion, a.modelo)
        case "ticket": mantenimiento.abrir(a.numero, a.texto, a.gravedad)
        case "ticket-horas": mantenimiento.apuntar(a.ticket, a.horas, a.aprobadas, a.nota)
        case "ticket-cerrar": mantenimiento.cerrar(a.ticket, a.nota)
        case "contrato":
            from .legal import contrato
            contrato(a.numero)
        case "horas-extra": mantenimiento.facturar_extra(a.mes)
        case "renovaciones": mantenimiento.renovaciones()
        case "impuestos": finanzas.impuestos(a.trimestre)
        case "kpi": finanzas.kpi_semanal()
        case "horas": operaciones.apuntar(a.numero, a.horas, a.quien, a.perfil, a.nota)
        case "avance": operaciones.avance(a.numero, a.mes)
        case "hito": facturas.hito(a.numero, a.cual)
        case "factura":
            num, total = facturas.emitir({"nombre": a.cliente, "nif": a.nif, "pais": a.pais}, a.concepto, a.importe)
            nube.subir(silencioso=True)
            avisar(f"🧾 {num}: {a.cliente} · {a.concepto} · {euros(total)}")
        case "cobrada": facturas.marcar_cobrada(a.numero, a.fecha)
        case "cobros": facturas.revisar_cobros()
        case "cuotas": facturas.cuotas()
        case "liquidacion": finanzas.liquidar(a.mes)
        case "aprobar-pagos": finanzas.aprobar_pagos(a.numero)
        case "factura-llc": finanzas.factura_llc(a.mes)
        case "calendario": finanzas.calendario()
        case "informe": informe.generar(a.mes)
        case "panel": panel.generar(not a.no_abrir)
        case "paquete":
            from .paquetes import construir
            construir(a.rol, a.persona, a.datos)
        case "subir": nube.subir()
        case "avisar": avisar(a.texto)
        case "web":
            from .web import servir
            servir(a.puerto, not a.no_abrir)


if __name__ == "__main__":
    main()
