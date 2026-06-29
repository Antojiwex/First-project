const { NotFoundError, ConflictError } = require('../../utils/errors');
const { createLogger } = require('../../utils/logger');
const { sanitizeString } = require('../../utils/validation');
const { slugify } = require('../../utils/formatting');

const logger = createLogger('ProductsService');

const products = new Map();
let nextId = 1;

function getAllProducts({ page = 1, limit = 10 } = {}) {
  const all = Array.from(products.values());
  const start = (page - 1) * limit;
  return {
    items: all.slice(start, start + limit),
    total: all.length,
  };
}

function getProductById(id) {
  const product = products.get(Number(id));
  if (!product) throw new NotFoundError('Product', id);
  return product;
}

function createProduct({ name, price, description }) {
  const slug = slugify(name);
  const existing = Array.from(products.values()).find((p) => p.slug === slug);
  if (existing) throw new ConflictError(`Product '${name}' already exists`);

  const product = {
    id: nextId++,
    name: sanitizeString(name),
    slug,
    price,
    description: sanitizeString(description || ''),
    createdAt: new Date().toISOString(),
  };
  products.set(product.id, product);
  logger.info('Product created', { id: product.id });
  return product;
}

function updateProduct(id, updates) {
  const product = getProductById(id);
  if (updates.name) {
    product.name = sanitizeString(updates.name);
    product.slug = slugify(updates.name);
  }
  if (updates.price !== undefined) product.price = updates.price;
  if (updates.description) product.description = sanitizeString(updates.description);
  product.updatedAt = new Date().toISOString();
  products.set(product.id, product);
  logger.info('Product updated', { id: product.id });
  return product;
}

function deleteProduct(id) {
  const product = getProductById(id);
  products.delete(product.id);
  logger.info('Product deleted', { id: product.id });
}

module.exports = {
  getAllProducts,
  getProductById,
  createProduct,
  updateProduct,
  deleteProduct,
};
