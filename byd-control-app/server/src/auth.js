/**
 * BYD Control Server - Authentication
 * نظام المصادقة - JWT
 */
const jwt = require('jsonwebtoken');
const bcrypt = require('bcryptjs');
const db = require('./database');

const JWT_SECRET = process.env.JWT_SECRET || 'default-secret-change-me';
const JWT_EXPIRY = '7d';

/**
 * Register a new user
 */
function register(username, password, name, phone) {
    // Check if user exists
    const existing = db.prepare('SELECT id FROM users WHERE username = ?').get(username);
    if (existing) {
        throw new Error('اسم المستخدم موجود مسبقاً');
    }

    // Hash password
    const salt = bcrypt.genSaltSync(10);
    const hash = bcrypt.hashSync(password, salt);

    // Insert user
    const result = db.prepare(`
        INSERT INTO users (username, password_hash, name, phone)
        VALUES (?, ?, ?, ?)
    `).run(username, hash, name, phone);

    return { id: result.lastInsertRowid, username, name, phone };
}

/**
 * Login
 */
function login(username, password) {
    const user = db.prepare('SELECT * FROM users WHERE username = ?').get(username);
    if (!user) {
        throw new Error('اسم المستخدم غير موجود');
    }

    if (!bcrypt.compareSync(password, user.password_hash)) {
        throw new Error('كلمة المرور خاطئة');
    }

    // Update last login
    db.prepare('UPDATE users SET last_login = CURRENT_TIMESTAMP WHERE id = ?').run(user.id);

    // Generate JWT
    const token = jwt.sign(
        { id: user.id, username: user.username },
        JWT_SECRET,
        { expiresIn: JWT_EXPIRY }
    );

    return {
        token,
        user: { id: user.id, username: user.username, name: user.name, phone: user.phone }
    };
}

/**
 * Verify JWT token
 */
function verifyToken(token) {
    try {
        return jwt.verify(token, JWT_SECRET);
    } catch (err) {
        return null;
    }
}

/**
 * Auth middleware for Express
 */
function authMiddleware(req, res, next) {
    const authHeader = req.headers.authorization;
    if (!authHeader || !authHeader.startsWith('Bearer ')) {
        return res.status(401).json({ error: 'لم يتم توفير رمز المصادقة' });
    }

    const token = authHeader.substring(7);
    const decoded = verifyToken(token);
    if (!decoded) {
        return res.status(401).json({ error: 'رمز المصادقة غير صالح' });
    }

    req.user = decoded;
    next();
}

module.exports = { register, login, verifyToken, authMiddleware, JWT_SECRET };
