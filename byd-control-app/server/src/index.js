/**
 * BYD Control Server - Main Entry Point
 * نقطة الدخول الرئيسية للسيرفر
 */
const express = require('express');
const cors = require('cors');
const http = require('http');
const dotenv = require('dotenv');
const routes = require('./routes');
const { initWebSocketServer } = require('./websocket');

// Load environment
dotenv.config();

const app = express();
const server = http.createServer(app);

// Middleware
app.use(cors());
app.use(express.json({ limit: '10mb' }));
app.use(express.urlencoded({ extended: true }));

// Request logging
app.use((req, res, next) => {
    console.log(`${new Date().toISOString()} ${req.method} ${req.url}`);
    next();
});

// API routes
app.use('/api', routes);

// Health check
app.get('/health', (req, res) => {
    res.json({ status: 'ok', timestamp: Date.now() });
});

// Root
app.get('/', (req, res) => {
    res.json({
        name: 'BYD Control Server',
        version: '1.0.0',
        status: 'running',
        endpoints: {
            auth: '/api/auth/register, /api/auth/login',
            vehicles: '/api/vehicles',
            device: '/api/device/login, /api/device/status',
            websocket: '/ws?token=JWT&type=car|mobile&vehicleId=X'
        }
    });
});

// Initialize WebSocket
initWebSocketServer(server);

// Error handler
app.use((err, req, res, next) => {
    console.error('Error:', err.message);
    res.status(500).json({ error: 'خطأ في السيرفر', details: err.message });
});

// Start server
const PORT = process.env.PORT || 3000;
server.listen(PORT, () => {
    console.log('');
    console.log('========================================');
    console.log('  BYD Control Server v1.0.0');
    console.log('  سيرفر التحكم بسيارة BYD');
    console.log('========================================');
    console.log(`  REST API:  http://localhost:${PORT}`);
    console.log(`  WebSocket: ws://localhost:${PORT}/ws`);
    console.log(`  Health:    http://localhost:${PORT}/health`);
    console.log('========================================');
    console.log('');
    console.log('Ready for connections!');
    console.log('');
});

module.exports = app;
