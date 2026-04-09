const { wrap } = require('../components/layout');
function renderHome(msg) {
  return wrap(`<h1>Home</h1><div>${msg}</div>`);
}
function renderProfile(name) {
  return wrap(`<h1>Profile</h1><p>${name}</p>`);
}
module.exports = { renderHome, renderProfile };
