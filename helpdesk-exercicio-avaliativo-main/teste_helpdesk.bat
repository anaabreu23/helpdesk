@echo off
chcp 65001 > nul
set BASE_URL=http://localhost:5000

echo ===================================================
echo   TESTE DE INTEGRACAO - API HELPDESK MVC
echo ===================================================
echo.

echo [1/15] Criando o primeiro usuario (TI)...
curl -X POST %BASE_URL%/usuarios ^
  -H "Content-Type: application/json" ^
  -d "{\"nome\": \"Joao Tecnico\", \"email\": \"joao.tecnico@cotemig.com.br\", \"setor\": \"TI\"}"
echo.
echo.

echo [2/15] Criando o segundo usuario (Vendas)...
curl -X POST %BASE_URL%/usuarios ^
  -H "Content-Type: application/json" ^
  -d "{\"nome\": \"Maria Solicitante\", \"email\": \"maria.vendas@cotemig.com.br\", \"setor\": \"Vendas\"}"
echo.
echo.

echo [3/15] Tentando criar usuario com email duplicado (Espera-se Erro)...
curl -X POST %BASE_URL%/usuarios ^
  -H "Content-Type: application/json" ^
  -d "{\"nome\": \"Joao Duplicado\", \"email\": \"joao.tecnico@cotemig.com.br\", \"setor\": \"Financeiro\"}"
echo.
echo.

echo [4/15] Tentando criar usuario com dados ausentes (Espera-se Erro)...
curl -X POST %BASE_URL%/usuarios ^
  -H "Content-Type: application/json" ^
  -d "{\"nome\": \"Sem Email\"}"
echo.
echo.

echo [5/15] Listando todos os usuarios cadastrados...
curl -X GET %BASE_URL%/usuarios
echo.
echo.

echo [6/15] Detalhando usuario ID 2...
curl -X GET %BASE_URL%/usuarios/2
echo.
echo.

echo [7/15] Tentando criar chamado sem usuario associado existente (Espera-se Erro)...
curl -X POST %BASE_URL%/chamados ^
  -H "Content-Type: application/json" ^
  -d "{\"titulo\": \"Meu Monitor Quebrou\", \"descricao\": \"O monitor nao esta ligando na tomada de energia\", \"prioridade\": \"Alta\", \"usuario_id\": 999}"
echo.
echo.

echo [8/15] Tentando criar chamado com titulo muito curto (Espera-se Erro)...
curl -X POST %BASE_URL%/chamados ^
  -H "Content-Type: application/json" ^
  -d "{\"titulo\": \"Erro\", \"descricao\": \"Descricao bem longa com mais de 10 caracteres\", \"prioridade\": \"Media\", \"usuario_id\": 2}"
echo.
echo.

echo [9/15] Tentando criar chamado com prioridade invalida (Espera-se Erro)...
curl -X POST %BASE_URL%/chamados ^
  -H "Content-Type: application/json" ^
  -d "{\"titulo\": \"Instalacao de Office\", \"descricao\": \"Necessito instalar o pacote office para trabalho\", \"prioridade\": \"Urgente\", \"usuario_id\": 2}"
echo.
echo.

echo [10/15] Criando chamado valido para Maria Solicitante (ID 2)...
curl -X POST %BASE_URL%/chamados ^
  -H "Content-Type: application/json" ^
  -d "{\"titulo\": \"Impressora sem papel\", \"descricao\": \"A impressora do setor de vendas esta sem folhas de papel\", \"prioridade\": \"Media\", \"usuario_id\": 2}"
echo.
echo.

echo [11/15] Iniciando o atendimento do chamado ID 1 (PATCH /iniciar)...
curl -X PATCH %BASE_URL%/chamados/1/iniciar
echo.
echo.

echo [12/15] Tentando transicao invalida (Aberto para Encerrado diretamente) (Espera-se Erro)...
echo Criando novo chamado...
curl -X POST %BASE_URL%/chamados ^
  -H "Content-Type: application/json" ^
  -d "{\"titulo\": \"Ajuste de Cadeira\", \"descricao\": \"Cadeira com regulagem quebrada no escritorio\", \"prioridade\": \"Baixa\", \"usuario_id\": 2}"
echo.
echo Tentando encerrar diretamente...
curl -X PATCH %BASE_URL%/chamados/2/encerrar
echo.
echo.

echo [13/15] Encerrando o chamado ID 1 (PATCH /encerrar)...
curl -X PATCH %BASE_URL%/chamados/1/encerrar
echo.
echo.

echo [14/15] Buscando estatisticas consolidadas do sistema...
curl -X GET %BASE_URL%/estatisticas
echo.
echo.

echo [15/15] Tentando excluir usuario que possui chamados (Espera-se Erro)...
curl -X DELETE %BASE_URL%/usuarios/2
echo.
echo.

echo ===================================================
echo   FIM DO TESTE DE INTEGRACAO
echo ===================================================
pause
