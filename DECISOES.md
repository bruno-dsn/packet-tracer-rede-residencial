# Por que separar a rede de visitantes

Em uma casa, a pessoa convidada precisa usar Wi-Fi. Ela não precisa chegar ao computador da família ou ao equipamento que guarda arquivos. Modelei as duas redes para conseguir testar essa diferença sem depender de um provedor.

**Uma VLAN para cada função.** Mantive o PC e o servidor na VLAN 10. Coloquei o AP de visitantes em uma porta de acesso da VLAN 20. Com dois domínios de camada 2, um broadcast Ethernet da rede de visitantes não chega à rede da casa. O roteador ainda pode encaminhar entre as redes, então apliquei uma ACL de entrada no lado de visitantes.

**Uma verificação para cada protocolo.** Configurei DHCPv4 para os clientes IPv4 e SLAAC para IPv6. O equipamento da casa tem dois endereços estáticos para que eu possa repetir os testes no mesmo destino. Há uma ACL IPv4 e outra IPv6, pois o bloqueio de um protocolo não cobre o outro.

**O teste que esclarece a causa.** Se o visitante recebe IP e alcança o próprio gateway, associação ao AP, DHCP e parte do caminho estão funcionando. Se falhar apenas ao tentar chegar ao servidor, verifico os contadores da ACL e comparo com a matriz. Essa sequência ajuda a distinguir comportamento esperado de erro no Wi-Fi.

**O que eu mudaria em casa.** Usaria o recurso de convidados de um roteador doméstico se ele oferecer isolamento adequado. Em uma rede com APs e câmeras, avaliaria uma VLAN de IoT separada, regras com estado, cobertura e atualização dos equipamentos. A topologia de estudo termina no roteador e não simula acesso à internet.

## Resposta para apresentar após executar

“Minha meta era permitir Wi-Fi a visitantes e proteger a rede principal. Coloquei cada grupo em uma VLAN e filtrei no roteador. Primeiro confirmei endereço e gateway do visitante. Depois comparei o acesso ao mesmo servidor a partir da rede principal e da rede de visitantes, em IPv4 e IPv6. No meu teste, observei [resultado real].”
