const fs = require('node:fs');
const path = require('node:path');
const { isDeepStrictEqual } = require('node:util');

const fixtures = JSON.parse(fs.readFileSync('checks.json', 'utf8'));
const results = {};
const exportName = process.argv[2] ?? 'selectInRange';

for (const fixture of fixtures) {
    const operation = require(path.resolve('compiled', `${fixture.name}.js`))[exportName];
    results[fixture.name] = fixture.tests.map(({ name, input, expected }) => {
        const args = exportName === 'groupRows' ? input.map(row => ({ ...row })) : [...input];
        const actual = operation(args);
        return { name, input, expected, actual, passed: isDeepStrictEqual(actual, expected) };
    });
}

process.stdout.write(JSON.stringify(results));
