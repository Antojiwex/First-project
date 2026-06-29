const { Router } = require('express');
const service = require('./products.service');
const {
  hasRequiredFields,
  isValidId,
  isPositiveNumber,
} = require('../../utils/validation');
const { ValidationError } = require('../../utils/errors');
const { success, created, noContent, paginated } = require('../../utils/response');
const { formatCurrency } = require('../../utils/formatting');
const asyncHandler = require('../../utils/asyncHandler');

const router = Router();

router.get(
  '/',
  asyncHandler((req, res) => {
    const page = Math.max(1, parseInt(req.query.page, 10) || 1);
    const limit = Math.min(100, Math.max(1, parseInt(req.query.limit, 10) || 10));
    const { items, total } = service.getAllProducts({ page, limit });
    const formatted = items.map((p) => ({
      ...p,
      formattedPrice: formatCurrency(p.price),
    }));
    return paginated(res, formatted, page, limit, total);
  })
);

router.get(
  '/:id',
  asyncHandler((req, res) => {
    if (!isValidId(req.params.id)) throw new ValidationError('Invalid product ID');
    const product = service.getProductById(req.params.id);
    return success(res, {
      ...product,
      formattedPrice: formatCurrency(product.price),
    });
  })
);

router.post(
  '/',
  asyncHandler((req, res) => {
    const { valid, missing } = hasRequiredFields(req.body, ['name', 'price']);
    if (!valid) throw new ValidationError('Missing required fields', { missing });
    if (!isPositiveNumber(req.body.price)) {
      throw new ValidationError('Price must be a positive number');
    }
    const product = service.createProduct(req.body);
    return created(res, product);
  })
);

router.put(
  '/:id',
  asyncHandler((req, res) => {
    if (!isValidId(req.params.id)) throw new ValidationError('Invalid product ID');
    if (req.body.price !== undefined && !isPositiveNumber(req.body.price)) {
      throw new ValidationError('Price must be a positive number');
    }
    const product = service.updateProduct(req.params.id, req.body);
    return success(res, product);
  })
);

router.delete(
  '/:id',
  asyncHandler((req, res) => {
    if (!isValidId(req.params.id)) throw new ValidationError('Invalid product ID');
    service.deleteProduct(req.params.id);
    return noContent(res);
  })
);

module.exports = router;
