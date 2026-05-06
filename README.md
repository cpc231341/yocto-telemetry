# Sistema Embarcado Mínimo com Yocto e Telemetria MQTT

## Descrição

Este projeto apresenta o desenvolvimento de um sistema Linux embarcado mínimo utilizando o Yocto Project. O sistema é capaz de executar uma aplicação em Python para coleta de dados de telemetria, incluindo uso de CPU, memória e disco, transmitindo essas informações via protocolo MQTT para um host.

A solução foi validada em ambiente virtual utilizando QEMU, com execução automática da aplicação durante o boot do sistema.

---

## Objetivos

- Construir uma distribuição Linux mínima com Yocto
- Implementar coleta de métricas do sistema em Python
- Utilizar o protocolo MQTT para comunicação
- Garantir execução automática da aplicação no boot
- Validar o sistema em ambiente emulado (QEMU)

---

## Requisitos

### Sistema operacional
- Ubuntu 22.04 ou superior (recomendado 24.04)

### Dependências

```bash
sudo apt update
sudo apt install -y gawk wget git diffstat unzip texinfo gcc build-essential \
chrpath socat cpio python3 python3-pip python3-pexpect \
xz-utils debianutils iputils-ping python3-git python3-jinja2 \
libsdl1.2-dev mesa-common-dev zstd liblz4-tool file locales
```

---

## Implementação

### Broker MQTT (Host)

Instalar o broker MQTT e clientes:

```bash
sudo apt install mosquitto mosquitto-clients
```

### Preparação do Ambiente Yocto

Clonar o repositório do Yocto (Poky):

```bash
git clone git://git.yoctoproject.org/poky
cd poky
```

Inicializar o ambiente de build:

```bash
source oe-init-build-env
```

Configurar a arquitetura alvo no arquivo `conf/local.conf`:

```
MACHINE = "qemux86-64"
```

Adicionar os pacotes necessários:

```
IMAGE_INSTALL:append = " python3 python3-pip python3-psutil mosquitto mosquitto-clients python3-paho-mqtt"
```

### Construção do Sistema

Compilar a imagem mínima:

```bash
bitbake core-image-minimal
```

### Execução no QEMU

Executar o sistema embarcado:

```bash
runqemu qemux86-64 nographic slirp
```

Login padrão:

```
root
```

### Aplicação de Telemetria (MQTT)

A aplicação Python realiza:

- Coleta de dados do sistema com `psutil`
- Conversão para formato JSON
- Envio via MQTT para o host

Arquivo utilizado: `telemetry_mqtt.py`

### Execução Automática no Boot

Editar o arquivo:

```bash
vi /etc/inittab
```

Adicionar:

```
t1:2345:respawn:/usr/bin/python3 /home/telemetry.py
```

Aplicar alterações:

```bash
init q
```

### Execução do Broker MQTT (Host)

Iniciar o broker:

```bash
mosquitto -c mosquitto.conf -v
```

Monitorar dados:

```bash
mosquitto_sub -t device/telemetry
```

### Funcionamento

O sistema realiza:

- Inicialização do Linux embarcado
- Execução automática do script Python
- Coleta periódica de dados
- Envio via MQTT para o host
- Exibição em tempo real no subscriber

Exemplo de saída:

```json
{"cpu": 0.2, "mem": 18.7, "disk": 83.5}
```

### Testes

Validação da conectividade:

```bash
ping 10.0.2.2
```

Outros testes realizados:

- Monitoramento via MQTT
- Teste de persistência utilizando `kill` no processo

---

## Conclusão

O projeto demonstrou a viabilidade da construção de um sistema embarcado mínimo utilizando o Yocto Project, com execução automática e comunicação eficiente via MQTT.

Inicialmente, a comunicação foi implementada utilizando sockets TCP, devido à sua simplicidade e facilidade de desenvolvimento. Essa abordagem permitiu validar rapidamente a transmissão de dados entre o sistema embarcado e o host.

Posteriormente, foi realizada a migração para o protocolo MQTT, atendendo plenamente aos requisitos do projeto. O uso do MQTT proporcionou uma comunicação mais estruturada, baseada no modelo publish/subscribe, amplamente utilizado em sistemas embarcados e aplicações IoT.

Apesar disso, a abordagem com sockets continua sendo válida e pode ser considerada uma alternativa mais simples em cenários onde não há necessidade de um broker intermediário.

---

## Autor

Cristiano Peniche Ceccon  
Universidade do Estado do Amazonas