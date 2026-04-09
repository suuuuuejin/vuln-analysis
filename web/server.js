const express = require('express');
const app = express();
const { renderHome, renderProfile } = require('./src/pages');
const { proxyFetch } = require('./src/api/client');
app.use(express.json());
app.get('/', (req, res) => res.send(renderHome(req.query.msg || 'hello')));
app.get('/profile', (req, res) => res.send(renderProfile(req.query.name || 'guest')));
app.get('/proxy', async (req, res) => res.json(await proxyFetch(req.query.url || 'http://example.com')));
app.listen(3000);
