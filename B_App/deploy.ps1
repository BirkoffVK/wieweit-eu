# Wie weit? – build i objava svega što ima KOD (Sprint 78: sadržaj je u bazi i ne traži build).
# Redoslijed (pravilo projekta): 1 igra (web build) → 2 Worker (igra iz web/out + stranice) → 3 Edge funkcija fahrt → 4 admin.
# Staje na prvoj grešci. Tajni ključevi se čitaju iz web/.env.local unutar skripti – ovdje se ništa ne ispisuje.
#
#   .\deploy.ps1                      sve
#   .\deploy.ps1 -Samo web,worker     samo izabrani dijelovi (web, worker, edge, admin)
#   .\deploy.ps1 -BezPitanja          bez potvrde na početku
param(
  [ValidateSet("web", "worker", "edge", "admin")]
  [string[]]$Samo = @("web", "worker", "edge", "admin"),
  [switch]$BezPitanja
)

$ErrorActionPreference = "Stop"
$App = $PSScriptRoot
$Projekt = "fjbgvvpywfjjprdkdnxv"
$start = Get-Date

function Korak([string]$naslov, [string]$mapa, [string[]]$naredbe) {
  Write-Host ""
  Write-Host "=== $naslov ===" -ForegroundColor Cyan
  Push-Location (Join-Path $App $mapa)
  try {
    foreach ($n in $naredbe) {
      Write-Host "> $n" -ForegroundColor DarkGray
      cmd /c $n
      if ($LASTEXITCODE -ne 0) { throw "Greška u koraku '$naslov' ($n), izlazni kod $LASTEXITCODE" }
    }
  } finally {
    Pop-Location
  }
}

Write-Host "Objava: $($Samo -join ', ')" -ForegroundColor Yellow
if (-not $BezPitanja) {
  $ok = Read-Host "Nastaviti? (d/n)"
  if ($ok -notin @("d", "da", "y", "j")) { Write-Host "Prekinuto."; exit 1 }
}

try {
  # 1 – igra: tekstovi (novi ključevi u bazu, de-DE iz baze) + Next build u web/out
  if ($Samo -contains "web") { Korak "1/4 Igra (web build)" "web" @("npm run build") }

  # 2 – Worker: CSS + wrangler deploy (statična igra iz web/out, stranice iz baze)
  if ($Samo -contains "worker") {
    if (-not (Test-Path (Join-Path $App "web\out\index.html"))) { throw "Nema web\out – najprije build igre (-Samo web)." }
    Korak "2/4 Worker" "worker" @("npm run deploy")
  }

  # 3 – Edge funkcija: zajednički lib/ iz weba u _shared, pa deploy
  if ($Samo -contains "edge") {
    Korak "3/4 Edge – kopija lib/" "web" @("npm run supabase:sync")
    Korak "3/4 Edge – deploy fahrt" "." @("npx supabase functions deploy fahrt --remote=$Projekt --use-api")
  }

  # 4 – admin: build (out/) + Cloudflare (admin.wieweit.com iza Accessa)
  if ($Samo -contains "admin") { Korak "4/4 Admin" "admin-app" @("npm run build", "npx wrangler@4 deploy") }
} catch {
  Write-Host ""
  Write-Host $_ -ForegroundColor Red
  exit 1
}

$min = [math]::Round(((Get-Date) - $start).TotalMinutes, 1)
Write-Host ""
Write-Host "Gotovo ($min min): $($Samo -join ', ')." -ForegroundColor Green
if ($Samo -contains "edge") { Write-Host "Javi Claudeu da je Edge objavljen – onda uključuje satne poslove (78-01b)." -ForegroundColor Yellow }
