const { createLogger } = require('../utils/logger');

const logger = createLogger('HTTP');

function requestLogger(req, res, next) {
  const start = Date.now();

  res.on('finish', () => {
    const duration = Date.now() - start;
    logger.info(`${req.method} ${req.originalUrl} ${res.statusCode}`, {
      duration: `${duration}ms`,
    });
  });

  next();
}

module.exports = requestLogger;
