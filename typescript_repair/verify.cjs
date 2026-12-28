const fs = require('node:fs');
const path = require('node:path');
const { isDeepStrictEqual } = require('node:util');

const fixtures = JSON.parse(fs.readFileSync('checks.json', 'utf8'));
const results = {};

for (const fixture of fixtures) {
    const { selectInRange } = require(path.resolve('compiled', `${fixture.name}.js`));
    results[fixture.name] = fixture.tests.map(({ name, input, expected }) => {
        const actual = selectInRange([...input]);
        return { name, input, expected, actual, passed: isDeepStrictEqual(actual, expected) };
    });
}

process.stdout.write(JSON.stringify(results));
