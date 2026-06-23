$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"

$root = "F:\gs\datasets\Heritage3DMtl"
$archiveDir = Join-Path $root "raw_archives"
$logDir = Join-Path $root "logs"
New-Item -ItemType Directory -Force -Path $archiveDir, $logDir | Out-Null

$files = @(
    @{ Name = "1-Montreal-City-Hall.zip"; Md5 = "5ab5d383acb8e3bb97af725934e8fc3f"; Size = "1.6 GB" },
    @{ Name = "10-Holy-Ghost-Ukrainian-Church.zip"; Md5 = "dc771630a3854f6c521be2bb866633a6"; Size = "449.9 MB" },
    @{ Name = "11-St-George-Church.zip"; Md5 = "498a3097041b15bd12f4c4118d6af02b"; Size = "471.8 MB" },
    @{ Name = "12-Maisonneuve Market.zip"; Md5 = "4b28d25ed28ae4d98a7b8b809f69e55a"; Size = "2.0 GB" },
    @{ Name = "13-Murugan-Temple.zip"; Md5 = "6b3d74c0532264486357046752a295f2"; Size = "1.2 GB" },
    @{ Name = "14-Hindu-Mandir.zip"; Md5 = "148fe44191384a22ecafd722eb42e02e"; Size = "1.3 GB" },
    @{ Name = "15-Congregation-Shaar-Hashomayim.zip"; Md5 = "b9ff5db9cdd45652d1d2c8022efdb94b"; Size = "738.3 MB" },
    @{ Name = "16-Islamic-Center-of-Quebec-El-MarkazIslami-Mosque.zip"; Md5 = "15e2fbba021f03e9d407e499cdaa3a24"; Size = "910.3 MB" },
    @{ Name = "17-Shaughnessy-Mansion.zip"; Md5 = "3e261266350094796267c44ce3dd1e3d"; Size = "904.6 MB" },
    @{ Name = "2-Resurrection-Chapel.zip"; Md5 = "d9d0aff897a661aec767ee6c7692c7c6"; Size = "1.7 GB" },
    @{ Name = "3-Maison_Louis-Hippolyte_Lafontaine.zip"; Md5 = "f6df3d5713ce116f009f1e470d005e6a"; Size = "720.3 MB" },
    @{ Name = "4-Thomas-More-Church.zip"; Md5 = "f79dd0ce953e414a7593e6a60f739c02"; Size = "899.8 MB" },
    @{ Name = "5-Gurdwara-Lasalle.zip"; Md5 = "8dea85f17634199a50fbdcadd4852379"; Size = "1.0 GB" },
    @{ Name = "6-Westmount-City-Hall.zip"; Md5 = "4ac62fe7dc2d8eea672e5bdc6a4e1e64"; Size = "466.1 MB" },
    @{ Name = "7-Clock-Tower.zip"; Md5 = "6518474555a4f02bd77a6845f65ba2a3"; Size = "940.8 MB" },
    @{ Name = "8-Saint-Joseph-Oratory.zip"; Md5 = "0615e6dec3c5a3ed6a7e6bc57b534505"; Size = "1.3 GB" },
    @{ Name = "9-Loyola-Chapel.zip"; Md5 = "ffe6fa957763dda10fee87667a3bb24d"; Size = "655.0 MB" },
    @{ Name = "Code_LOD3_Generation.zip"; Md5 = "8d1aca7868d4ebeeec613cddc77fe765"; Size = "29.0 kB" }
)

$manifestPath = Join-Path $root "zenodo_17063337_manifest.csv"
$files | ForEach-Object {
    [pscustomobject]@{
        name = $_.Name
        expected_md5 = $_.Md5
        listed_size = $_.Size
        url = "https://zenodo.org/records/17063337/files/$([uri]::EscapeDataString($_.Name))?download=1"
    }
} | Export-Csv -NoTypeInformation -Encoding UTF8 -Path $manifestPath

$downloadLog = Join-Path $logDir ("download_" + (Get-Date -Format "yyyyMMdd_HHmmss") + ".log")
"Heritage3DMtl download started: $(Get-Date -Format o)" | Tee-Object -FilePath $downloadLog
"Target: $archiveDir" | Tee-Object -FilePath $downloadLog -Append

foreach ($file in $files) {
    $name = $file.Name
    $dest = Join-Path $archiveDir $name
    $url = "https://zenodo.org/records/17063337/files/$([uri]::EscapeDataString($name))?download=1"
    if (Test-Path $dest) {
        $existing = Get-Item $dest
        if ($existing.Length -gt 0) {
            $existingHash = (Get-FileHash -Algorithm MD5 -Path $dest).Hash.ToLowerInvariant()
            if ($existingHash -eq $file.Md5) {
                "[$(Get-Date -Format o)] already verified $name md5=$existingHash" | Tee-Object -FilePath $downloadLog -Append
                continue
            }
        }
    }
    if ((Test-Path $dest) -and ((Get-Item $dest).Length -lt 1048576) -and ($name -ne "Code_LOD3_Generation.zip")) {
        Remove-Item -LiteralPath $dest -Force
    }
    "[$(Get-Date -Format o)] downloading $name ($($file.Size))" | Tee-Object -FilePath $downloadLog -Append
    & curl.exe -L -C - --retry 10 --retry-delay 10 --retry-all-errors --ssl-no-revoke --compressed `
        -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0 Safari/537.36" `
        -H "Referer: https://zenodo.org/records/17063337" `
        -H "Accept: application/zip,application/octet-stream,*/*" `
        -o $dest $url
    if ($LASTEXITCODE -ne 0) {
        throw "curl failed for $name with exit code $LASTEXITCODE"
    }
    $hash = (Get-FileHash -Algorithm MD5 -Path $dest).Hash.ToLowerInvariant()
    if ($hash -ne $file.Md5) {
        throw "MD5 mismatch for $name. expected=$($file.Md5) actual=$hash"
    }
    "[$(Get-Date -Format o)] verified $name md5=$hash" | Tee-Object -FilePath $downloadLog -Append
}

$verifyPath = Join-Path $root "verify_downloads.csv"
$files | ForEach-Object {
    $path = Join-Path $archiveDir $_.Name
    [pscustomobject]@{
        name = $_.Name
        bytes = (Get-Item $path).Length
        expected_md5 = $_.Md5
        actual_md5 = (Get-FileHash -Algorithm MD5 -Path $path).Hash.ToLowerInvariant()
    }
} | Export-Csv -NoTypeInformation -Encoding UTF8 -Path $verifyPath

"Heritage3DMtl download completed: $(Get-Date -Format o)" | Tee-Object -FilePath $downloadLog -Append
"Manifest: $manifestPath" | Tee-Object -FilePath $downloadLog -Append
"Verification: $verifyPath" | Tee-Object -FilePath $downloadLog -Append
