# Rede residencial com Wi-Fi de visitantes

**Resultado observado no modelo do laboratório no Streamlit**

Com o visitante na origem, alterne IPv4 e IPv6. O acesso ao computador permanece bloqueado pela ACL. Desconectar o AP muda a resposta para “Sem caminho”. Essa comparação separa uma política de acesso de uma falha física.

![Painel de teste do modelo de rede](Casa.png)

A captura registra a execução local do modelo. Montagem e validação no Cisco Packet Tracer pendentes. Nenhum arquivo .pkt foi gerado.

[Decisões do projeto](DECISOES.md) · [Roteiro de testes e evidências](TESTES.md)

## Demonstração no Streamlit

O painel permite experimentar as decisões da topologia no navegador. Ele prevê o resultado sem enviar pacotes. Os comandos e a montagem no Packet Tracer estão nas seções abaixo.

Com Python 3.12, a partir da raiz do repositório:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

No [Streamlit Community Cloud](https://share.streamlit.io/), selecione este repositório, a branch `main` e `app.py` como arquivo principal. Selecione Python 3.12 nas configurações avançadas. O painel funciona sem segredos ou serviços externos.

**Objetivo.** Ligar um computador e um servidor da casa e oferecer Wi-Fi em outra VLAN. A política impede que visitantes iniciem tráfego para a sub-rede da casa em IPv4 e IPv6.

![Topologia residencial com roteador, switch e ponto de acesso de visitantes](diagrama.svg)

## Equipamentos e portas

| Equipamento no Packet Tracer | Ligação |
| --- | --- |
| Cisco 2911 R1 | G0/0 ↔ G0/1 do SW1, trunk 802.1Q |
| Catalyst 2960 SW1 | Fa0/1 ↔ PC-Casa e Fa0/2 ↔ Servidor-Casa, VLAN 10 |
| Access Point-PT | Porta Ethernet ↔ Fa0/3 do SW1, VLAN 20 |
| Laptop-PT com interface sem fio | Wi-Fi com o SSID `Lab-Visitantes` |

Use cobre direto nos enlaces entre switch e dispositivos. Um AP dedicado permite associar a rede sem fio a uma VLAN sem depender de múltiplos SSIDs com tags na mesma porta do AP.

| Rede | IPv4 e gateway | IPv6 e gateway | Clientes |
| --- | --- | --- | --- |
| VLAN 10 · Casa | `192.168.10.0/24`, `192.168.10.1` | `2001:db8:10:10::/64`, R1 `::1` | DHCPv4 + SLAAC, exceto servidor |
| VLAN 20 · Visitantes | `192.168.20.0/24`, `192.168.20.1` | `2001:db8:10:20::/64`, R1 `::1` | DHCPv4 + SLAAC |

## Monte e configure

1. Crie uma topologia nova e renomeie os equipamentos conforme a tabela. Responda `no` se o roteador oferecer o diálogo inicial. Na aba **CLI**, aplique [SW1](config/SW1.ios) ao switch e [R1](config/R1.ios) ao roteador.
2. Configure o SSID no AP. Se o modelo oferecer WPA2-PSK/AES, habilite e escolha uma senha de laboratório. No Laptop-PT, use **Desktop → PC Wireless** para se associar. Se não houver interface, desligue o laptop na aba **Physical**, instale o módulo sem fio compatível e religue. A variante cabeada é ligar um PC à Fa0/3 para testar a política, registrando que ela não testa rádio.
3. Em **Desktop → IP Configuration**, use **DHCP** e **Auto Config** para o PC e o laptop. Atribua ao Servidor-Casa `192.168.10.10/24`, gateway `192.168.10.1`, e `2001:db8:10:10::10/64`, gateway `2001:db8:10:10::1`. Em **Services → HTTP**, ligue o serviço.
4. No SW1, confira `show vlan brief` e `show interfaces trunk`. No R1, use `show ip dhcp binding`, `show ip interface brief`, `show ipv6 interface brief` e `show ipv6 access-list`. Salve seu projeto no Packet Tracer.

## Validação e diagnóstico

| Origem → destino | Teste | Resultado esperado |
| --- | --- | --- |
| PC-Casa → servidor | Navegador em `http://192.168.10.10` | Página local abre |
| PC-Casa → servidor | `ping 2001:db8:10:10::10` | Responde |
| Laptop → seus gateways | `ping 192.168.20.1` e `ping 2001:db8:10:20::1` | Ambos respondem |
| Laptop → servidor | `ping 192.168.10.10`, `ping 2001:db8:10:10::10` e HTTP IPv4 | Bloqueado pela política de entrada da VLAN 20 |

Se os dois dispositivos da casa funcionarem, mas o laptop não receber IP, confira primeiro a associação ao SSID e depois a VLAN da porta do AP. Se o laptop alcançar o próprio gateway e falhar só para o servidor da casa, compare com a matriz antes de tratar como defeito. Primeiro ping pode exigir resolução ARP/ND.

**Camadas:** rádio e cabo na camada 1, associação Wi-Fi, Ethernet e VLAN na 2, IPv4/IPv6, gateway e ACL na 3, HTTP na aplicação. SLAAC utiliza anúncios de roteador, e o gateway aprendido pode aparecer como endereço link-local.

## Escolhas para uma casa real

Para uma instalação simples, um roteador Wi-Fi com rede de convidados isolada costuma bastar. Para múltiplos APs, prefira ligação Ethernet entre eles quando puder, gerenciamento com atualizações e um roteador com VLANs se precisar de regras próprias. Escolha WPA3 quando os clientes suportarem, ou WPA2-AES para compatibilidade, e verifique o isolamento em IPv6 também. Em casa maior, compare cobertura real e possibilidade de cabeamento antes de escolher mesh. Se tiver câmeras e dispositivos inteligentes, considere uma VLAN de IoT separada da rede de visitantes e autorize só as comunicações necessárias.

A topologia didática não tem provedor, NAT, acesso à internet ou isolamento entre clientes da mesma VLAN. A ACL filtra tráfego entre sub-redes e é sem estado. Em uma casa real, isolamento entre clientes e proteção WAN exigem controles específicos.

**Como explicar.** “O AP coloca o visitante na VLAN 20. Ele recebe IP e alcança o próprio gateway. Quando tenta acessar a rede da casa, o roteador aplica a política IPv4 ou IPv6 na entrada do segmento de visitantes.”

## Material do projeto

- [Cisco Packet Tracer e instruções de instalação](https://www.netacad.com/resources/lab-downloads).
- `config/` contém os blocos IOS para os equipamentos do diagrama. O arquivo `.pkt` é o entregável a salvar no simulador após seguir a montagem.
- [Registro dos testes](TESTES.md) traz as previsões e o espaço para guardar suas próprias evidências.
