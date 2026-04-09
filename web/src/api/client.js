const axios = require('axios');
async function proxyFetch(url) {
  const response = await axios.get(url, { timeout: 2000 });
  return { status: response.status, data: response.data };
}
module.exports = { proxyFetch };
