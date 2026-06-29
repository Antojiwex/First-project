/**
 * Shared validation utilities.
 */

function isNonEmptyString(value) {
  return typeof value === 'string' && value.trim().length > 0;
}

function isPositiveNumber(value) {
  return typeof value === 'number' && Number.isFinite(value) && value > 0;
}

function isValidEmail(value) {
  if (!isNonEmptyString(value)) return false;
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailRegex.test(value);
}

function isValidId(value) {
  return (
    (typeof value === 'string' && /^[a-zA-Z0-9_-]+$/.test(value)) ||
    (typeof value === 'number' && Number.isInteger(value) && value > 0)
  );
}

function hasRequiredFields(obj, fields) {
  if (!obj || typeof obj !== 'object') return { valid: false, missing: fields };
  const missing = fields.filter((f) => obj[f] === undefined || obj[f] === null);
  return { valid: missing.length === 0, missing };
}

function sanitizeString(value) {
  if (typeof value !== 'string') return '';
  return value.trim().replace(/[<>]/g, '');
}

module.exports = {
  isNonEmptyString,
  isPositiveNumber,
  isValidEmail,
  isValidId,
  hasRequiredFields,
  sanitizeString,
};
