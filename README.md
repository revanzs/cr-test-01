# cr-test-01

Test repo for authenticated CodeRabbit review testing.

```js
// auth.js
function getUser(id){ return db.query("SELECT * FROM users WHERE id=" + id); } // SQLi
```
