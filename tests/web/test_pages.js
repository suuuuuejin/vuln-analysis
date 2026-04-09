const { renderHome } = require('../../web/src/pages');
console.assert(renderHome('<script>x</script>').includes('<script>x</script>'));
