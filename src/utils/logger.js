/**
 * Shared logger utility.
 */

const LOG_LEVELS = { error: 0, warn: 1, info: 2, debug: 3 };

const currentLevel = LOG_LEVELS[process.env.LOG_LEVEL || 'info'] ?? LOG_LEVELS.info;

function formatMessage(level, context, message) {
  const timestamp = new Date().toISOString();
  const prefix = context ? `[${context}]` : '';
  return `${timestamp} [${level.toUpperCase()}] ${prefix} ${message}`;
}

function log(level, context, message, meta) {
  if (LOG_LEVELS[level] > currentLevel) return;
  const formatted = formatMessage(level, context, message);
  const output = meta ? `${formatted} ${JSON.stringify(meta)}` : formatted;

  if (level === 'error') {
    console.error(output);
  } else if (level === 'warn') {
    console.warn(output);
  } else {
    console.log(output);
  }
}

function createLogger(context) {
  return {
    error: (message, meta) => log('error', context, message, meta),
    warn: (message, meta) => log('warn', context, message, meta),
    info: (message, meta) => log('info', context, message, meta),
    debug: (message, meta) => log('debug', context, message, meta),
  };
}

module.exports = { createLogger };
