const { NotFoundError, ConflictError } = require('../../utils/errors');
const { createLogger } = require('../../utils/logger');
const { sanitizeString } = require('../../utils/validation');

const logger = createLogger('UsersService');

const users = new Map();
let nextId = 1;

function getAllUsers({ page = 1, limit = 10 } = {}) {
  const all = Array.from(users.values());
  const start = (page - 1) * limit;
  return {
    items: all.slice(start, start + limit),
    total: all.length,
  };
}

function getUserById(id) {
  const user = users.get(Number(id));
  if (!user) throw new NotFoundError('User', id);
  return user;
}

function createUser({ name, email }) {
  const existing = Array.from(users.values()).find((u) => u.email === email);
  if (existing) throw new ConflictError(`User with email '${email}' already exists`);

  const user = {
    id: nextId++,
    name: sanitizeString(name),
    email: email.toLowerCase().trim(),
    createdAt: new Date().toISOString(),
  };
  users.set(user.id, user);
  logger.info('User created', { id: user.id });
  return user;
}

function updateUser(id, updates) {
  const user = getUserById(id);
  if (updates.name) user.name = sanitizeString(updates.name);
  if (updates.email) user.email = updates.email.toLowerCase().trim();
  user.updatedAt = new Date().toISOString();
  users.set(user.id, user);
  logger.info('User updated', { id: user.id });
  return user;
}

function deleteUser(id) {
  const user = getUserById(id);
  users.delete(user.id);
  logger.info('User deleted', { id: user.id });
}

module.exports = { getAllUsers, getUserById, createUser, updateUser, deleteUser };
