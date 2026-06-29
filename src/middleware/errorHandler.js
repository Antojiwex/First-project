const { AppError } = require('../utils/errors');
const { error: errorResponse } = require('../utils/response');
const { createLogger } = require('../utils/logger');

const logger = createLogger('ErrorHandler');

function errorHandler(err, req, res, _next) {
  if (err instanceof AppError) {
    logger.warn(err.message, { code: err.code, statusCode: err.statusCode });
    return errorResponse(res, err);
  }

  logger.error('Unhandled error', { message: err.message, stack: err.stack });
  return errorResponse(res, {
    statusCode: 500,
    code: 'INTERNAL_ERROR',
    message: 'An unexpected error occurred',
  });
}

module.exports = errorHandler;
