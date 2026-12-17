& {
    $ErrorActionPreference = "Stop"

    $zip = "$HOME\Downloads\perfil-gabriela.zip"

    $pasta = "$HOME\OneDrive\Documentos\GitHub-Perfil-$(Get-Date -Format 'yyyyMMdd-HHmmss')"

    if (!(Test-Path $zip)) {
        Write-Host "Arquivo ZIP nao encontrado." -ForegroundColor Red
        return
    }

    gh auth status
    if ($LASTEXITCODE -ne 0) { return }

    gh repo clone gabrielaalvesx/gabrielaalvesx $pasta
    if ($LASTEXITCODE -ne 0) { return }

    Set-Location $pasta

    Expand-Archive -Path $zip -DestinationPath $pasta -Force

    git add README.md assets scripts .github/workflows/perfil.yml
    if ($LASTEXITCODE -ne 0) { return }

    git commit -m "feat: redesign GitHub profile with animated SVG and automated statistics"
    if ($LASTEXITCODE -ne 0) { return }

    git push
    if ($LASTEXITCODE -ne 0) { return }

    Write-Host "Perfil atualizado com sucesso!" -ForegroundColor Green

    Start-Process "https://github.com/gabrielaalvesx"
}
