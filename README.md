# Relatório de vendas por e-mail

Criei este projeto para praticar automação em Python, desde a leitura de uma planilha até o envio de um resumo pelo Gmail.

O script `automacao.py` abre o Chrome pelo menu Iniciar do Windows, acessa um link do Google Drive e usa cliques para baixar o relatório. Em seguida, lê o arquivo Excel no caminho configurado e mostra a tabela e os totais no terminal.

O faturamento é a soma da coluna `Valor Final`. A quantidade de produtos vendidos é a soma de `Quantidade`. O e-mail contém esses dois totais, sem anexo. Embora a mensagem diga “hoje”, o cálculo inclui todas as linhas da primeira aba, sem filtro de data.

**O último clique envia o e-mail sem pedir confirmação.** Confira o período da planilha, a conta aberta no Gmail, o destinatário e os pontos de clique antes de executar.

## Preparação

Com Python e uv instalados, abra o PowerShell na pasta do projeto. Para uma instalação nova, crie o ambiente e instale as dependências com os comandos abaixo.

```powershell
uv venv
uv pip install -r requirements.txt
```

O PyAutoGUI controla o teclado e o mouse. O pandas lê e soma os dados com suporte do openpyxl para arquivos `.xlsx`. O pyperclip copia o assunto e o corpo da mensagem para a área de transferência. O módulo `time`, incluído no Python, controla as esperas.

## Configuração local

Crie `config_local.py` ao lado de `automacao.py` e substitua os exemplos pelos seus dados. O Git ignora esse arquivo.

```python
link = "https://drive.google.com/drive/folders/ID_DA_PASTA"
caminho = r"C:\Users\Usuario\Downloads\Vendas.xlsx"
destinatario = "vendas@example.com"
```

- Abra o Chrome e confira se o perfil utilizado tem acesso ao Drive e ao Gmail. Verifique se o link leva à tela esperada e se os cliques correspondem ao local do relatório.
- Confira a pasta de download e o nome completo do arquivo. O script lê exatamente o caminho indicado. Se o navegador renomear uma cópia ou o download demorar, ele pode ler uma versão antiga ou falhar.
- Confira os nomes das colunas e revise o assunto, o texto e a assinatura em `automacao.py`. A tabela inteira aparece no terminal, então tenha cuidado ao compartilhar a tela.

## Como ajustar os cliques

Execute o utilitário uma vez para cada ponto desejado.

```powershell
.\.venv\Scripts\python.exe clique.py
```

Durante os **cinco segundos** de espera, posicione o cursor sobre o ponto desejado e mantenha-o ali. Ao fim da espera, o programa consulta a posição uma vez e imprime no terminal algo como `Point(x=648, y=421)`. Ele não clica.

Em `automacao.py`, substitua os valores de `x` e `y` nas chamadas de `pyautogui.click(...)` na ordem em que aparecem.

| Etapa | Coordenadas atuais |
| --- | --- |
| Acesso e download no Drive, antes de `pandas.read_excel` | (648, 421) duas vezes, primeiro com `clicks=2`, depois com clique simples, seguidas de (1789, 416), (1545, 527) e (980, 629) |
| Abrir a composição no Gmail | (44, 226) |
| Enviar depois de colar a mensagem | (1147, 1016) |

A resolução, a escala de exibição, o zoom e a posição das janelas afetam os cliques. Mantenha a mesma disposição usada na medição. Se mudar de navegador ou aplicativo, revise também a abertura pelo menu Iniciar, os atalhos e a sequência de Tab. Ajuste os intervalos de `time.sleep(...)` em segundos e a pausa global `pyautogui.PAUSE` conforme a velocidade do computador e da conexão.

## Execução

Depois de configurar e conferir os pontos de clique, execute no PowerShell.

```powershell
.\.venv\Scripts\python.exe automacao.py
```

Deixe o teclado e o mouse livres até o fim. O script usa esperas fixas e não verifica qual janela está ativa. Uma notificação ou uma página que ainda esteja carregando pode desviar os cliques e a digitação.
