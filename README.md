# MQTT Simple Service

Простой пример взаимодействия `mqtt_service` и `mqtt_client` через MQTT-брокер (`ping/pong`).

## Что делает проект

- `mqtt_client.py`:
  - подключается к брокеру;
  - публикует статус `online`;
  - слушает команду `ping`;
  - отвечает `pong`.
- `mqtt_service.py`:
  - подписывается на статусы и ответы всех клиентов;
  - при получении статуса клиента отправляет ему `ping`;
  - получает `pong`.

## Требования

- Python 3.10+ (подойдет и более новая версия)
- MQTT-брокер на `localhost:1883` (например, Mosquitto)

## Установка зависимостей

```powershell
pip install paho-mqtt
```

## Запуск MQTT-брокера (Mosquitto)

### Вариант 1: через Docker

```powershell
docker run --name mosquitto -p 1883:1883 eclipse-mosquitto
```

### Вариант 2: локально

Установите любой MQTT-брокер (например, Mosquitto) и убедитесь, что он слушает `localhost:1883`.

## Запуск проекта

Откройте 2 терминала в папке проекта.

### Терминал 1: сервис

```powershell
python mqtt_service.py
```

### Терминал 2: клиент

```powershell
python mqtt_client.py
```

## Ожидаемое поведение

1. Клиент подключается к брокеру.
2. Клиент публикует статус `online` в топик `test/clients/mqtt-client/status`.
3. Сервис получает статус и отправляет `ping` в `test/clients/mqtt-client/cmd/ping`.
4. Клиент получает `ping` и отправляет `pong` в `test/clients/mqtt-client/resp/ping`.
5. Сервис получает `pong`.

## Используемые топики

- Статус клиента: `test/clients/<client_id>/status`
- Команда ping клиенту: `test/clients/<client_id>/cmd/ping`
- Ответ pong от клиента: `test/clients/<client_id>/resp/ping`

Сервис подписывается на wildcard-топики:

- `test/clients/+/status`
- `test/clients/+/resp/ping`

## Важно

- В текущем `mqtt_client.py` `client_id` захардкожен как `mqtt-client`.
- Если запускать несколько клиентов одновременно, у каждого должен быть уникальный `MQTT_CLIENT_ID`, иначе брокер будет разрывать предыдущую сессию.
