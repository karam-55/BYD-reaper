# BYD Control Protocol - بروتوكول الاتصال

## 📡 WebSocket Protocol

### الاتصال:
```
ws://SERVER:3000/ws?token=JWT&type=car|mobile&vehicleId=ID
```

### الرسائل (JSON):

#### 1. Server → Client (connected)
```json
{
  "type": "connected",
  "message": "مرحباً بك في BYD Control Server",
  "timestamp": 1234567890
}
```

#### 2. Car → Server (status_update)
```json
{
  "type": "status_update",
  "data": {
    "batteryLevel": 75.5,
    "batteryRange": 320.0,
    "isLocked": true,
    "acOn": false,
    "acTemperature": 22.0,
    "chargingStatus": "discharging",
    "latitude": 24.7136,
    "longitude": 46.6753,
    "speed": 0,
    "odometer": 15000.5,
    "tirePressureFL": 2.3,
    "tirePressureFR": 2.3,
    "tirePressureRL": 2.3,
    "tirePressureRR": 2.3
  }
}
```

#### 3. Mobile → Server (command)
```json
{
  "type": "command",
  "vehicleId": 1,
  "command": "lock",
  "parameters": {}
}
```

#### 4. Server → Car (command)
```json
{
  "type": "command",
  "commandId": 42,
  "command": "lock",
  "parameters": {},
  "timestamp": 1234567890
}
```

#### 5. Car → Server (command_result)
```json
{
  "type": "command_result",
  "commandId": 42,
  "success": true,
  "result": "تم قفل الأبواب"
}
```

#### 6. Server → Mobile (command_result)
```json
{
  "type": "command_result",
  "commandId": 42,
  "success": true,
  "result": "تم قفل الأبواب",
  "timestamp": 1234567890
}
```

#### 7. Server → Mobile (car_online / car_offline)
```json
{
  "type": "car_online",
  "vehicleId": 1,
  "timestamp": 1234567890
}
```

## 📋 الأوامر المدعومة:

| الأمر | الوصف | المعطيات |
|-------|-------|----------|
| `lock` | قفل الأبواب | - |
| `unlock` | فتح الأبواب | - |
| `ac_start` | تشغيل المكيف | `temperature`: 16-30 |
| `ac_stop` | إيقاف المكيف | - |
| `find_car` | إيجاد السيارة (ضوء/بوري) | - |
| `get_status` | طلب حالة فورية | - |

---

## 🔐 REST API:

### Auth:
- `POST /api/auth/register` - تسجيل جديد
- `POST /api/auth/login` - تسجيل دخول

### Vehicles:
- `GET /api/vehicles` - قائمة السيارات
- `POST /api/vehicles` - إضافة سيارة
- `GET /api/vehicles/:id/status` - حالة السيارة
- `GET /api/vehicles/:id/commands` - سجل الأوامر
- `POST /api/vehicles/:id/command` - إرسال أمر (REST)

### Device (Car):
- `POST /api/device/login` - دخول السيارة (Device Token)
- `POST /api/device/status` - إرسال حالة (REST fallback)
