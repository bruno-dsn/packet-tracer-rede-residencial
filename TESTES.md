# Plano de testes no Packet Tracer

**Antes de começar:** use a [topologia e configuração](README.md). Salve uma cópia como `rede-residencial.pkt` antes de alterar o cenário. Os resultados abaixo são previsões. Registre a execução na sua versão do simulador.

| ID | De onde e o que testar | Esperado | Evidência |
| --- | --- | --- | --- |
| R01 | PC-Casa e laptop, **IP Configuration** após escolher DHCP e Auto Config | Cada um recebe endereço no segmento próprio | Uma imagem dos endereços por cliente |
| R02 | PC-Casa → `http://192.168.10.10` e ping a `2001:db8:10:10::10` | HTTP e ICMPv6 respondem | Janela do navegador e prompt |
| R03 | Laptop → `192.168.20.1` e `2001:db8:10:20::1` | Ambos os gateways respondem | Prompt com as duas tentativas |
| R04 | Laptop → `192.168.10.10` e `2001:db8:10:10::10` | Sem resposta nos dois protocolos | Prompt e saída das ACLs, se o modelo exibir contadores |
| R05 | Alternar para **Simulation**, filtrar ARP e ICMP e repetir um ping IPv4 local | A lista pode mostrar resolução ARP antes do ICMP, se a cache estiver vazia | Evento selecionado e campos observados |

## Diagnóstico guiado

1. Faça R01–R04 na topologia pronta.
2. Em uma cópia do projeto, desconecte apenas o cabo entre o AP e SW1. Confirme se o laptop ainda vê o SSID. Isso testa a diferença entre estar associado ao AP e chegar à rede cabeada.
3. Compare o gateway do laptop com o do PC-Casa. Um endereço que permaneceu no cliente pode ser uma concessão anterior. Repita o teste de conectividade mesmo que o endereço ainda apareça.
4. Reconecte o cabo, aguarde a porta e repita R03. Guarde notas de antes e depois.

Se a versão não aceitar `ipv6 traffic-filter` ou o AP não oferecer o modo previsto, anote modelo, versão e comando exato. Registre o teste correspondente como não executado e conserve o resultado dos demais.

| Registro | Preencher |
| --- | --- |
| Versão do Packet Tracer e data | |
| Teste que melhor explicou a política | |
| Uma falha observada e como você isolou a causa | |
| Arquivo e nome das capturas | |
