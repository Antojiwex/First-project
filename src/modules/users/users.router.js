const { Router } = require('express');
const service = require('./users.service');
const { hasRequiredFields, isValidEmail, isValidId } = require('../../utils/validation');
const { ValidationError } = require('../../utils/errors');
const { success, created, noContent, paginated } = require('../../utils/response');
const asyncHandler = require('../../utils/asyncHandler');

const router = Router();

router.get(
  '/',
  asyncHandler((req, res) => {
    const page = Math.max(1, parseInt(req.query.page, 10) || 1);
    const limit = Math.min(100, Math.max(1, parseInt(req.query.limit, 10) || 10));
    const { items, total } = service.getAllUsers({ page, limit });
    return paginated(res, items, page, limit, total);
  })
);

router.get(
  '/:id',
  asyncHandler((req, res) => {
    if (!isValidId(req.params.id)) throw new ValidationError('Invalid user ID');
    const user = service.getUserById(req.params.id);
    return success(res, user);
  })
);

router.post(
  '/',
  asyncHandler((req, res) => {
    const { valid, missing } = hasRequiredFields(req.body, ['name', 'email']);
    if (!valid) throw new ValidationError('Missing required fields', { missing });
    if (!isValidEmail(req.body.email)) {
      throw new ValidationError('Invalid email format');
    }
    const user = service.createUser(req.body);
    return created(res, user);
  })
);

router.put(
  '/:id',
  asyncHandler((req, res) => {
    if (!isValidId(req.params.id)) throw new ValidationError('Invalid user ID');
    if (req.body.email && !isValidEmail(req.body.email)) {
      throw new ValidationError('Invalid email format');
    }
    const user = service.updateUser(req.params.id, req.body);
    return success(res, user);
  })
);

router.delete(
  '/:id',
  asyncHandler((req, res) => {
    if (!isValidId(req.params.id)) throw new ValidationError('Invalid user ID');
    service.deleteUser(req.params.id);
    return noContent(res);
  })
);

module.exports = router;
