# Instalación en Windows: clic derecho → «Ejecutar con PowerShell», o: powershell -ExecutionPolicy Bypass -File install.ps1
# Hace lo mismo que install.sh: entorno de Python, configuración, tareas programadas (en vez de cron) y un acceso directo.
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$py = if (Get-Command py -ErrorAction SilentlyContinue) { "py" } elseif (Get-Command python -ErrorAction SilentlyContinue) { "python" } else { $null }
if (-not $py) { Write-Host "Instala Python 3.12 desde https://www.python.org (marca 'Add to PATH') y vuelve a ejecutar."; exit 1 }
if (-not (Test-Path .venv)) { & $py -m venv .venv }
& .venv\Scripts\python.exe -m pip install -q pyyaml icalendar recurring-ical-events
if ($args -contains "--reuniones") { & .venv\Scripts\python.exe -m pip install -q faster-whisper; Write-Host "OK Transcripción instalada (empresa transcribir grabacion.mp4)"; exit 0 }

if (-not (Test-Path config.local.yaml)) {   # los paquetes por rol ya traen el suyo
    Copy-Item config.ejemplo.yaml config.local.yaml
    Write-Host "-> Rellena 'rol', 'persona' y 'emisor' en config.local.yaml."
}

$dir = (Get-Location).Path
$rol = ((Select-String -Path config.local.yaml -Pattern '^rol:\s*(\S+)').Matches.Groups[1].Value)
if ($rol -in @("admin", "ceo")) {
    $r = Read-Host "¿Programar las automatizaciones diarias en este equipo? (s/n) [s]"
    if ($r -ne "n") {
        $tareas = @(
            @("cobros",       "/SC WEEKLY /D MON,TUE,WED,THU,FRI /ST 09:00"),
            @("calendario",   "/SC DAILY /ST 09:00"),
            @("renovaciones", "/SC DAILY /ST 09:05"),
            @("kpi",          "/SC WEEKLY /D MON /ST 08:00"),
            @("cuotas",       "/SC MONTHLY /D 1 /ST 08:30"),
            @("liquidacion",  "/SC MONTHLY /D 5 /ST 07:00"),
            @("informe",      "/SC MONTHLY /D 10 /ST 09:00"),
            @("impuestos",    "/SC MONTHLY /M JAN,APR,JUL,OCT /D 10 /ST 09:00"),
            @("horas-extra",  "/SC MONTHLY /MO LASTDAY /M * /ST 20:30"),
            @("factura-llc",  "/SC MONTHLY /MO LASTDAY /M * /ST 20:00"),
            @("subir",        "/SC DAILY /ST 23:00")
        )
        New-Item -ItemType Directory -Force archivo | Out-Null
        foreach ($t in $tareas) {
            $accion = "cmd /c `"`"$dir\empresa.bat`" $($t[0]) >> `"$dir\archivo\tareas.log`" 2>&1`""
            schtasks /Create /F /TN "Empresa\$($t[0])" /TR $accion $($t[1].Split(" ")) | Out-Null
        }
        Write-Host "OK Tareas programadas (Programador de tareas → carpeta Empresa): cobros L-V 9:00, plazos fiscales y renovaciones a diario, KPI los lunes, cuotas día 1, liquidación día 5, informe día 10, IVA del trimestre, factura LLC y horas extra el último día, copia a Drive cada noche."
    }
}

$atajo = (New-Object -ComObject WScript.Shell).CreateShortcut("$([Environment]::GetFolderPath('Desktop'))\Empresa.lnk")
$atajo.TargetPath = "$dir\empresa.bat"
$atajo.Arguments = "web"
$atajo.WorkingDirectory = $dir
$atajo.Save()

if (-not (Get-Command rclone -ErrorAction SilentlyContinue)) { Write-Host "-> Para subir a Drive instala rclone: winget install Rclone.Rclone (guía en docs\guias\nube.md)." }
Write-Host "OK Listo. Doble clic en 'Empresa' del escritorio abre la herramienta en el navegador. En terminal: .\empresa.bat -h"
