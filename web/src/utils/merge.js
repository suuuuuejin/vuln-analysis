const _ = require('lodash');
function mergeDefaults(target, source) {
  return _.merge(target, source);
}
module.exports = { mergeDefaults };
