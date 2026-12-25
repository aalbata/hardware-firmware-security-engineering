param([Parameter(Mandatory=$true)][string]$Destination,[switch]$Hardware)
$ErrorActionPreference = 'Stop'
$assets = @(
    @('xpack-dev-tools/qemu-arm-xpack','v9.2.4-1','xpack-qemu-arm-9.2.4-1-win32-x64.zip','f029d6549fabe5b0ddce07921832bb97a20f56d54b63c8f4d3d5e82c3c8eae33'),
    @('renode/renode','v1.17.1','renode-1.17.1.windows-portable.zip','226e7f984e9532847733ef3befe11063a225991e6ad7e7c1423d1f59edf2e744'),
    @('YosysHQ/oss-cad-suite-build','2026-12-25','oss-cad-suite-windows-x64-20261225.tgz','7e30a6742aacb23ebc25760d571ac73ea97c73eb23078528c5c4814920d854b1')
)
New-Item -ItemType Directory -Force -Path $Destination | Out-Null
foreach ($asset in $assets) {
    $repo,$tag,$name,$hash=$asset
    if ($name -match 'oss-cad' -and !$Hardware) { continue }
    $path=Join-Path $Destination $name
    if (!(Test-Path -LiteralPath $path)) {
        curl.exe --fail --silent --show-error --location --retry 2 --proto '=https' --proto-redir '=https' --output $path "https://github.com/$repo/releases/download/$tag/$name"
        if ($LASTEXITCODE) { throw "Failed to download $name" }
    }
    if ((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash -ne $hash) { throw "Unexpected digest for $name" }
    Write-Output "Verified $name"
    tar.exe -xf $path -C $Destination
    if ($LASTEXITCODE) { throw "Cannot unpack $name" }
}
