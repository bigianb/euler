const fs = require('fs');

function readFromFile(filename) {
    const fileData = fs.readFileSync(filename, 'utf8');

    const lines = fileData.split(/\n/);
    return lines.map(line => BigInt(parseInt(line)))
}

function evolve(number)
{
    let next = BigInt(number)
    next = (next ^ (next * 64n)) % 16777216n;
    next = (next ^ (next / 32n)) % 16777216n;
    next = (next ^ (next * 2048n)) % 16777216n;
    return next;
}

function evolveSeq(number, steps)
{
    for (let step=0; step < steps; ++step)
    {
        number = evolve(number)
    }
    return number;
}

function part1(numbers)
{
    let sum = 0n;
    for (let number of numbers){
        sum += evolveSeq(number, 2000);
    }

    return sum;
}

function part2(numbers)
{
    let sequences = [];
    for (let number of numbers){
        let seq = [];
        for (let step=0; step < 2000; ++step){
            seq.push(number % 10n);
            number = evolve(number);
        }
        seq.push(number % 10n);
        sequences.push(seq);
    }

    let orders = new Map();
    for (let seq of sequences){
        const map = new Map()
        for (let i=4; i<seq.length; ++i){
            let d0 = seq[i - 3] - seq[i-4];
            let d1 = seq[i - 2] - seq[i-3];
            let d2 = seq[i - 1] - seq[i-2];
            let d3 = seq[i] - seq[i-1];
            let key = `${d0}_${d1}_${d2}_${d3}`;
            if (!map.has(key)){
                map.set(key, seq[i]);
            }
        }
        for (let [key, value] of map){
            if (!orders.has(key)){
                orders.set(key, value)
            } else {
                orders.set(key, orders.get(key) + value)
            }
        }
    }

    return [...orders.values()].sort((a, b) => Number(b - a))[0]

}

console.log(Number(part1(readFromFile('./inputs/day22_example.txt'))));
console.log(Number(part1(readFromFile('./inputs/day22.txt'))));
console.log(Number(part2([1n, 2n, 3n, 2024n])));
console.log(Number(part2(readFromFile('./inputs/day22.txt'))));  