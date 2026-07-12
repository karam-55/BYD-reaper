/**
 * BYD Control Server - Database Layer
 * قاعدة البيانات - SQLite
 */
const Database = require('better-sqlite3');
const path = require('path');
const fs = require('fs');

// Ensure data directory exists
const dataDir = path.join(__dirname, '..', 'data');
if (!fs.existsSync(dataDir)) {
    fs.mkdirSync(dataDir, { recursive: true });
}

const dbPath = process.env.DB_PATH || path.join(dataDir, 'byd_control.db');
const db = new Database(dbPath);

// Enable WAL mode for better performance
db.pragma('journal_mode = WAL');

// Create tables
db.exec(`
    -- Users table (المستخدمون)
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        name TEXT,
        phone TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        last_login DATETIME
    );

    -- Vehicles table (السيارات)
    CREATE TABLE IF NOT EXISTS vehicles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        owner_id INTEGER NOT NULL,
        vin TEXT UNIQUE,
        name TEXT,
        model TEXT,
        year INTEGER,
        device_token TEXT UNIQUE,
        is_online INTEGER DEFAULT 0,
        last_seen DATETIME,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (owner_id) REFERENCES users(id)
    );

    -- Vehicle status (حالة السيارة - آخر قراءة)
    CREATE TABLE IF NOT EXISTS vehicle_status (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        vehicle_id INTEGER NOT NULL,
        battery_level REAL,
        battery_range REAL,
        charging_status TEXT,
        is_locked INTEGER,
        ac_on INTEGER,
        ac_temperature REAL,
        tire_pressure_fl REAL,
        tire_pressure_fr REAL,
        tire_pressure_rl REAL,
        tire_pressure_rr REAL,
        latitude REAL,
        longitude REAL,
        speed REAL,
        odometer REAL,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (vehicle_id) REFERENCES vehicles(id)
    );

    -- Command history (سجل الأوامر)
    CREATE TABLE IF NOT EXISTS commands (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        vehicle_id INTEGER NOT NULL,
        user_id INTEGER NOT NULL,
        command TEXT NOT NULL,
        parameters TEXT,
        status TEXT DEFAULT 'pending',
        result TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        executed_at DATETIME,
        FOREIGN KEY (vehicle_id) REFERENCES vehicles(id),
        FOREIGN KEY (user_id) REFERENCES users(id)
    );

    -- Indexes
    CREATE INDEX IF NOT EXISTS idx_vehicle_status_vehicle ON vehicle_status(vehicle_id);
    CREATE INDEX IF NOT EXISTS idx_commands_vehicle ON commands(vehicle_id);
    CREATE INDEX IF NOT EXISTS idx_commands_status ON commands(status);
`);

module.exports = db;
