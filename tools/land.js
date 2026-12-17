const topo = require("topojson-client");
const land = require("world-atlas/land-50m.json");
const g = topo.feature(land, land.objects.land);
process.stdout.write(JSON.stringify(g));
