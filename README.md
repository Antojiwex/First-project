# First-project

A Node.js/Express REST API with shared utility modules.

## Project Structure

```
src/
  utils/           Shared utilities (validation, formatting, errors, logging, responses)
  middleware/      Express middleware (error handling, request logging)
  modules/
    users/         User CRUD operations
    products/      Product CRUD operations
  index.js         Application entry point
```

## Shared Utilities

| Module       | Purpose                                          |
|------------- |------------------------------------------------- |
| `validation` | Input validation (email, required fields, IDs)   |
| `formatting` | Currency, date, string formatting (slug, truncate) |
| `errors`     | Custom error classes (NotFound, Validation, etc) |
| `response`   | Consistent API response helpers                  |
| `logger`     | Structured logging with context                  |

Import from the barrel export:
```js
const { isValidEmail, formatCurrency, NotFoundError, createLogger } = require('./utils');
```

## Getting Started

```bash
npm install
npm start        # production
npm run dev      # development (auto-reload)
```

## API Endpoints

- `GET    /health`          - Health check
- `GET    /api/users`       - List users (paginated)
- `POST   /api/users`       - Create user
- `GET    /api/users/:id`   - Get user
- `PUT    /api/users/:id`   - Update user
- `DELETE /api/users/:id`   - Delete user
- `GET    /api/products`    - List products (paginated)
- `POST   /api/products`    - Create product
- `GET    /api/products/:id`- Get product
- `PUT    /api/products/:id`- Update product
- `DELETE /api/products/:id`- Delete product
