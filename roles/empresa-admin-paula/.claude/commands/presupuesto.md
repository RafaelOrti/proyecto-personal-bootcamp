---
description: Presupuesto completo desde la transcripción o las notas de la reunión con el cliente
argument-hint: <ruta de la transcripción, notas o vídeo transcrito>
---
Haz el presupuesto entero sin pedir nada que puedas sacar tú. Objetivo: que nadie pierda tiempo.

1. Lee $ARGUMENTS (transcripción, notas o correo del cliente). Si es una carpeta, lee todo lo que haya.
2. Saca: datos del cliente (nombre, NIF, país, correo), nombre del proyecto, descripción de una frase,
   comercial que lo trae y lista de tareas.
3. Estima las horas de cada tarea con perfil `senior` o `middle`, como las estimaría Christian:
   tareas pequeñas y concretas, sin inflar (el 20 % de colchón lo suma el sistema). Plazo en semanas.
   Extras: IA del proyecto (100-400 € según tamaño), servidores y licencias si hacen falta.
4. Escribe la entrada en `archivo/entradas/<cliente>-<AAAAMMDD>.yaml` con el formato de
   `ejemplos/presupuesto.yaml` (pon entre comillas los textos con comas).
5. Ejecuta `./empresa presupuesto <esa ruta>`. Calcula precio, pagos y plan; genera el PDF, lo sube a
   Drive y avisa en Cliq.
6. Responde en 5 líneas como mucho: precio, margen, plan de mantenimiento, ruta del PDF y si necesita
   aprobación del CEO. Si faltaba un dato del cliente que no estaba en la fuente, dilo en una línea.
