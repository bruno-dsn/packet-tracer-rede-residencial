"""Modelo didático da rede residencial, a partir das decisões do roteiro."""

DESTINOS = ("Gateway local", "Servidor da casa")


def avaliar(origem: str, destino: str, protocolo: str, enlace_ap: bool) -> dict:
    visitante = origem == "Laptop visitante"
    rede = "VLAN 20 · Visitantes" if visitante else "VLAN 10 · Casa"
    if protocolo == "IPv4":
        gateway = "192.168.20.1" if visitante else "192.168.10.1"
        servidor = "192.168.10.10"
        configuracao = "DHCPv4"
    else:
        gateway = "2001:db8:10:20::1" if visitante else "2001:db8:10:10::1"
        servidor = "2001:db8:10:10::10"
        configuracao = "SLAAC"
    endereco = gateway if destino == "Gateway local" else servidor
    if visitante and not enlace_ap:
        estado = "Sem caminho"
        explicacao = "O AP pode anunciar o SSID, mas o cabo até o switch foi retirado. O cliente fica sem caminho para o gateway."
        camada = "1 · Acesso físico"
    elif visitante and destino == "Servidor da casa":
        estado = "Bloqueado pela ACL"
        explicacao = f"O visitante chega ao roteador. A ACL de entrada da VLAN 20 bloqueia tráfego {protocolo} para a rede principal."
        camada = "3 · Rede e política"
    elif destino == "Servidor da casa":
        estado = "Alcançável"
        explicacao = "O PC e o servidor estão na mesma VLAN. Após resolução do vizinho, o switch entrega os quadros localmente."
        camada = "2 · Enlace local"
    else:
        estado = "Alcançável"
        explicacao = "O próprio gateway está no segmento da origem. O endereço está fora das redes de destino bloqueadas pela ACL."
        camada = "3 · Gateway local"
    return {
        "estado": estado, "rede": rede, "endereco": endereco, "configuracao": configuracao,
        "explicacao": explicacao, "camada": camada,
    }
