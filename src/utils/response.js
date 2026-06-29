/**
 * Shared API response helpers for consistent JSON responses.
 */

function success(res, data, statusCode = 200) {
  return res.status(statusCode).json({
    success: true,
    data,
  });
}

function created(res, data) {
  return success(res, data, 201);
}

function noContent(res) {
  return res.status(204).end();
}

function error(res, err) {
  const statusCode = err.statusCode || 500;
  const body = {
    success: false,
    error: {
      code: err.code || 'INTERNAL_ERROR',
      message: err.message || 'An unexpected error occurred',
    },
  };
  if (err.details) {
    body.error.details = err.details;
  }
  return res.status(statusCode).json(body);
}

function paginated(res, items, page, limit, total) {
  return res.status(200).json({
    success: true,
    data: items,
    pagination: {
      page,
      limit,
      total,
      totalPages: Math.ceil(total / limit),
    },
  });
}

module.exports = { success, created, noContent, error, paginated };
