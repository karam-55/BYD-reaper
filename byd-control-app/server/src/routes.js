/**
 * BYD Control Server - REST API Routes
 * مسارات API للموبايل والسيارة
 */
const express = require('express');
const router = express.Router();
const db = require('./database');
const { authMiddleware, register, login } = require('./auth');
const { isCarOnline } = require('./websocket');

// ============ AUTH ROUTES ============

// Register
router.post('/auth/register', (req, res) => {
    try {
        const { username, password, name, phone } = req.body;
        if (!username || !password) {
            return res.status(400).json({ error: 'اسم المستخدم وكلمة المرور مطلوبان' });
        }
        const user = register(username, password, name, phone);
        res.json({ success: true, user });
    } catch (err) {
        res.status(400).json({ error: err.message });
    }
});

// Login
router.post('/auth/login', (req, res) => {
    try {
        const { username, password } = req.body;
        if (!username || !password) {
            return res.status(400).json({ error: 'اسم المستخدم وكلمة المرور مطلوبان' });
        }
        const result = login(username, password);
        res.json({ success: true, ...result });
    } catch (err) {
        res.status(401).json({ error: err.message });
    }
});

// ============ VEHICLE ROUTES (Mobile) ============

// Get user's vehicles
router.get('/vehicles', authMiddleware, (req, res) => {
    const vehicles = db.prepare(`
        SELECT v.*, 
               vs.battery_level, vs.battery_range, vs.is_locked, vs.ac_on,
               vs.ac_temperature, vs.latitude, vs.longitude, vs.updated_at
        FROM vehicles v
        LEFT JOIN vehicle_status vs ON vs.vehicle_id = v.id
            AND vs.id = (SELECT MAX(id) FROM vehicle_status WHERE vehicle_id = v.id)
        WHERE v.owner_id = ?
    `).all(req.user.id);

    res.json({ success: true, vehicles });
});

// Register a new vehicle (generate device token)
router.post('/vehicles', authMiddleware, (req, res) => {
    const { vin, name, model, year } = req.body;
    const token = require('crypto').randomBytes(32).toString('hex');

    try {
        const result = db.prepare(`
            INSERT INTO vehicles (owner_id, vin, name, model, year, device_token)
            VALUES (?, ?, ?, ?, ?, ?)
        `).run(req.user.id, vin, name, model, year, token);

        const vehicle = db.prepare('SELECT * FROM vehicles WHERE id = ?').get(result.lastInsertRowid);
        res.json({ success: true, vehicle });
    } catch (err) {
        res.status(400).json({ error: err.message });
    }
});

// Get vehicle status
router.get('/vehicles/:id/status', authMiddleware, (req, res) => {
    const status = db.prepare(`
        SELECT * FROM vehicle_status
        WHERE vehicle_id = ?
        ORDER BY id DESC LIMIT 1
    `).get(req.params.id);

    res.json({ success: true, status });
});

// Get command history
router.get('/vehicles/:id/commands', authMiddleware, (req, res) => {
    const commands = db.prepare(`
        SELECT * FROM commands
        WHERE vehicle_id = ?
        ORDER BY id DESC LIMIT 50
    `).all(req.params.id);

    res.json({ success: true, commands });
});

// Send command (REST fallback - prefer WebSocket)
router.post('/vehicles/:id/command', authMiddleware, (req, res) => {
    const { command, parameters } = req.body;
    const vehicleId = parseInt(req.params.id);

    if (!isCarOnline(vehicleId)) {
        return res.status(503).json({ error: 'السيارة غير متصلة' });
    }

    // Save command
    const result = db.prepare(`
        INSERT INTO commands (vehicle_id, user_id, command, parameters, status)
        VALUES (?, ?, ?, ?, 'pending')
    `).run(vehicleId, req.user.id, command, JSON.stringify(parameters || {}));

    // Note: WebSocket will handle actual delivery
    res.json({ success: true, commandId: result.lastInsertRowid, message: 'تم إرسال الأمر' });
});

// ============ CAR DEVICE ROUTES ============

// Car login with device token
router.post('/device/login', (req, res) => {
    const { deviceToken } = req.body;
    if (!deviceToken) {
        return res.status(400).json({ error: 'Device token required' });
    }

    const vehicle = db.prepare('SELECT * FROM vehicles WHERE device_token = ?').get(deviceToken);
    if (!vehicle) {
        return res.status(401).json({ error: 'Invalid device token' });
    }

    // Generate a temporary JWT for the car
    const jwt = require('jsonwebtoken');
    const token = jwt.sign(
        { id: vehicle.owner_id, vehicleId: vehicle.id, role: 'car' },
        process.env.JWT_SECRET || 'default-secret',
        { expiresIn: '30d' }
    );

    res.json({
        success: true,
        token,
        vehicle: { id: vehicle.id, name: vehicle.name, model: vehicle.model }
    });
});

// Car sends status update (REST fallback)
router.post('/device/status', authMiddleware, (req, res) => {
    const vehicleId = req.user.vehicleId;
    if (!vehicleId) {
        return res.status(403).json({ error: 'Not a car device' });
    }

    const s = req.body;
    db.prepare(`
        INSERT INTO vehicle_status (
            vehicle_id, battery_level, battery_range, charging_status,
            is_locked, ac_on, ac_temperature,
            tire_pressure_fl, tire_pressure_fr, tire_pressure_rl, tire_pressure_rr,
            latitude, longitude, speed, odometer
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    `).run(
        vehicleId,
        s.batteryLevel, s.batteryRange, s.chargingStatus,
        s.isLocked ? 1 : 0, s.acOn ? 1 : 0, s.acTemperature,
        s.tirePressureFL, s.tirePressureFR, s.tirePressureRL, s.tirePressureRR,
        s.latitude, s.longitude, s.speed, s.odometer
    );

    // Update last seen
    db.prepare('UPDATE vehicles SET last_seen = CURRENT_TIMESTAMP WHERE id = ?').run(vehicleId);

    res.json({ success: true });
});

module.exports = router;
