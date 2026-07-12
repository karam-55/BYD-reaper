/**
 * BYD Control Server - WebSocket Manager
 * مدير اتصال WebSocket للسيارة والموبايل
 */
const WebSocket = require('ws');
const { verifyToken, JWT_SECRET } = require('./auth');

// Connected clients
// carSockets: vehicleId -> WebSocket
// mobileSockets: userId -> Set<WebSocket>
const carSockets = new Map();
const mobileSockets = new Map();

let wss = null;

/**
 * Initialize WebSocket server
 */
function initWebSocketServer(server) {
    wss = new WebSocket.Server({ server, path: '/ws' });

    wss.on('connection', (ws, req) => {
        // Parse URL for token
        const url = new URL(req.url, `http://${req.headers.host}`);
        const token = url.searchParams.get('token');
        const clientType = url.searchParams.get('type'); // 'car' or 'mobile'
        const vehicleId = url.searchParams.get('vehicleId');

        // Verify token
        const decoded = verifyToken(token);
        if (!decoded) {
            ws.close(4001, 'Invalid token');
            return;
        }

        ws.userId = decoded.id;
        ws.username = decoded.username;
        ws.clientType = clientType;
        ws.vehicleId = vehicleId ? parseInt(vehicleId) : null;
        ws.isAlive = true;

        console.log(`[${clientType}] Connected: ${decoded.username} (vehicle: ${vehicleId})`);

        if (clientType === 'car') {
            // Register car socket
            carSockets.set(ws.vehicleId, ws);

            // Update vehicle online status
            const db = require('./database');
            db.prepare('UPDATE vehicles SET is_online = 1, last_seen = CURRENT_TIMESTAMP WHERE id = ?')
              .run(ws.vehicleId);

            // Notify mobile clients
            notifyMobile(ws.vehicleId, {
                type: 'car_online',
                vehicleId: ws.vehicleId,
                timestamp: Date.now()
            });
        } else if (clientType === 'mobile') {
            // Register mobile socket
            if (!mobileSockets.has(ws.userId)) {
                mobileSockets.set(ws.userId, new Set());
            }
            mobileSockets.get(ws.userId).add(ws);
        }

        // Handle messages
        ws.on('message', (data) => handleMessage(ws, data));

        // Handle ping/pong
        ws.on('pong', () => { ws.isAlive = true; });

        // Handle disconnect
        ws.on('close', () => handleDisconnect(ws));

        // Send welcome
        ws.send(JSON.stringify({
            type: 'connected',
            message: 'مرحباً بك في BYD Control Server',
            timestamp: Date.now()
        }));
    });

    // Heartbeat
    const interval = setInterval(() => {
        wss.clients.forEach((ws) => {
            if (!ws.isAlive) return ws.terminate();
            ws.isAlive = false;
            ws.ping();
        });
    }, 30000);

    wss.on('close', () => clearInterval(interval));
}

/**
 * Handle incoming WebSocket messages
 */
function handleMessage(ws, data) {
    let msg;
    try {
        msg = JSON.parse(data.toString());
    } catch (e) {
        console.error('Invalid message format:', e);
        return;
    }

    console.log(`[${ws.clientType}] Message: ${msg.type} from ${ws.username}`);

    switch (msg.type) {
        case 'status_update':
            // Car sends status update -> forward to mobile
            handleCarStatusUpdate(ws, msg);
            break;

        case 'command':
            // Mobile sends command -> forward to car
            handleMobileCommand(ws, msg);
            break;

        case 'command_result':
            // Car sends command result -> forward to mobile
            handleCommandResult(ws, msg);
            break;

        case 'ping':
            ws.send(JSON.stringify({ type: 'pong', timestamp: Date.now() }));
            break;

        default:
            console.log(`Unknown message type: ${msg.type}`);
    }
}

/**
 * Handle car status update
 */
function handleCarStatusUpdate(ws, msg) {
    const db = require('./database');

    // Save to database
    const status = msg.data || {};
    db.prepare(`
        INSERT INTO vehicle_status (
            vehicle_id, battery_level, battery_range, charging_status,
            is_locked, ac_on, ac_temperature,
            tire_pressure_fl, tire_pressure_fr, tire_pressure_rl, tire_pressure_rr,
            latitude, longitude, speed, odometer
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    `).run(
        ws.vehicleId,
        status.batteryLevel ?? null,
        status.batteryRange ?? null,
        status.chargingStatus ?? null,
        status.isLocked ? 1 : 0,
        status.acOn ? 1 : 0,
        status.acTemperature ?? null,
        status.tirePressureFL ?? null,
        status.tirePressureFR ?? null,
        status.tirePressureRL ?? null,
        status.tirePressureRR ?? null,
        status.latitude ?? null,
        status.longitude ?? null,
        status.speed ?? null,
        status.odometer ?? null
    );

    // Forward to mobile clients
    notifyMobile(ws.vehicleId, {
        type: 'status_update',
        vehicleId: ws.vehicleId,
        data: status,
        timestamp: Date.now()
    });
}

/**
 * Handle mobile command
 */
function handleMobileCommand(ws, msg) {
    const { vehicleId, command, parameters } = msg;

    // Save command to database
    const db = require('./database');
    const result = db.prepare(`
        INSERT INTO commands (vehicle_id, user_id, command, parameters, status)
        VALUES (?, ?, ?, ?, 'pending')
    `).run(vehicleId, ws.userId, command, JSON.stringify(parameters || {}));

    const commandId = result.lastInsertRowid;

    // Find car socket
    const carWs = carSockets.get(vehicleId);
    if (!carWs || carWs.readyState !== WebSocket.OPEN) {
        // Car is offline
        db.prepare('UPDATE commands SET status = ? WHERE id = ?')
          .run('failed', commandId);

        ws.send(JSON.stringify({
            type: 'command_result',
            commandId,
            success: false,
            error: 'السيارة غير متصلة',
            timestamp: Date.now()
        }));
        return;
    }

    // Forward command to car
    carWs.send(JSON.stringify({
        type: 'command',
        commandId,
        command,
        parameters: parameters || {},
        timestamp: Date.now()
    }));
}

/**
 * Handle command result from car
 */
function handleCommandResult(ws, msg) {
    const { commandId, success, result, error } = msg;
    const db = require('./database');

    // Update command status
    db.prepare(`
        UPDATE commands SET status = ?, result = ?, executed_at = CURRENT_TIMESTAMP
        WHERE id = ?
    `).run(
        success ? 'success' : 'failed',
        JSON.stringify(result || error),
        commandId
    );

    // Find the user who sent the command
    const cmd = db.prepare('SELECT user_id, vehicle_id FROM commands WHERE id = ?').get(commandId);
    if (cmd) {
        // Notify mobile client
        const userSockets = mobileSockets.get(cmd.user_id);
        if (userSockets) {
            userSockets.forEach(s => {
                if (s.readyState === WebSocket.OPEN) {
                    s.send(JSON.stringify({
                        type: 'command_result',
                        commandId,
                        success,
                        result,
                        error,
                        timestamp: Date.now()
                    }));
                }
            });
        }
    }
}

/**
 * Notify all mobile clients for a vehicle
 */
function notifyMobile(vehicleId, message) {
    const db = require('./database');
    const vehicle = db.prepare('SELECT owner_id FROM vehicles WHERE id = ?').get(vehicleId);
    if (!vehicle) return;

    const sockets = mobileSockets.get(vehicle.owner_id);
    if (sockets) {
        sockets.forEach(s => {
            if (s.readyState === WebSocket.OPEN) {
                s.send(JSON.stringify(message));
            }
        });
    }
}

/**
 * Handle client disconnect
 */
function handleDisconnect(ws) {
    console.log(`[${ws.clientType}] Disconnected: ${ws.username}`);

    if (ws.clientType === 'car') {
        carSockets.delete(ws.vehicleId);

        // Update vehicle offline status
        const db = require('./database');
        db.prepare('UPDATE vehicles SET is_online = 0 WHERE id = ?').run(ws.vehicleId);

        // Notify mobile
        notifyMobile(ws.vehicleId, {
            type: 'car_offline',
            vehicleId: ws.vehicleId,
            timestamp: Date.now()
        });
    } else if (ws.clientType === 'mobile') {
        const sockets = mobileSockets.get(ws.userId);
        if (sockets) {
            sockets.delete(ws);
            if (sockets.size === 0) {
                mobileSockets.delete(ws.userId);
            }
        }
    }
}

/**
 * Get online status
 */
function isCarOnline(vehicleId) {
    const ws = carSockets.get(vehicleId);
    return ws && ws.readyState === WebSocket.OPEN;
}

module.exports = { initWebSocketServer, isCarOnline };
