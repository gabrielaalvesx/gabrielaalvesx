# Atualização do perfil

O fluxo perfil.yml roda diariamente às 10h23 UTC e pode ser iniciado na aba Actions. A execução usa o token automático do GitHub e precisa de permissão de escrita em Contents para atualizar os SVGs. O primeiro conjunto de gráficos já está incluído.

## Dados privados opcionais

Por padrão, o painel conta os repositórios públicos e mostra o calendário disponível ao GitHub. Para incluir projetos privados, crie um token fine-grained da sua conta limitado aos repositórios desejados, com leitura de metadados. Inclua os públicos que devem entrar na contagem. Os dados disponíveis dependem dos acessos e das configurações de privacidade do GitHub.

Em Settings → Secrets and variables → Actions, crie um segredo de repositório chamado PROFILE_TOKEN com esse valor. Execute o fluxo manualmente e confira o painel. Nunca grave o token no código nem em mensagens.

O modo opcional torna públicos os totais, as linguagens agregadas e níveis diários disponíveis à credencial, sem gravar os nomes dos repositórios privados. Para retornar ao modo público, remova o segredo e execute o fluxo de novo. Os gráficos anteriores continuam no histórico do Git.

## Desenvolvimento

Execute `python scripts/perfil.py` com Python 3.11 ou superior. Sem token, a prévia local usa a API REST pública e o calendário público do GitHub. Para mudar os textos, edite PROJECTS no script e os links correspondentes no README.
