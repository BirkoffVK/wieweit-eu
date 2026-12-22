# Izvodi pripremljene SQL datoteke izdanja redom i seli ih u Done/ (staje na prvoj grešci; ponovno pokretanje nastavlja gdje je stalo).
#   powershell: .\B_App\tools\izdanje\izvedi_sql.ps1 [-Uzorak "20261222*_ed04_nac_*.sql"]
param([string]$Uzorak = "20261222*_ed04_nac_*.sql")
$mig = (Resolve-Path "$PSScriptRoot\..\..\supabase\migrations").Path
$sve = Get-ChildItem $mig -Filter $Uzorak -File | Sort-Object Name
Push-Location (Resolve-Path "$PSScriptRoot\..\..\web").Path
$i = 0
try {
    foreach ($f in $sve) {
        $i++
        $o = npx supabase db query --remote --yes -f ($f.FullName -replace '\\', '/') --output-format json 2>&1 | Out-String
        if ($LASTEXITCODE -ne 0 -or $o -match '"_tag":"Error"') { Write-Host "GREŠKA $($f.Name)`n$o"; exit 1 }
        Move-Item $f.FullName (Join-Path $mig 'Done')
        Write-Host "$i / $($sve.Count) $($f.Name)"
    }
} finally { Pop-Location }
