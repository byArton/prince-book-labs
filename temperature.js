/** 有限な数値の配列を受け取り、最高値、空ならnullを返す。 */
function highestReading(values) {
  if (!Array.isArray(values)) throw new TypeError("Expected an array");
  let best = null;
  for (const value of values) {
    if (!Number.isFinite(value)) throw new TypeError("Invalid reading");
    if (best === null || value > best) best = value;
  }
  return best;
}

console.assert(highestReading([-7, -3, -9]) === -3);
console.assert(highestReading([0, -1]) === 0);
console.assert(highestReading([]) === null);
for (const values of [[-7, -3, -9], [0, -1], []]) {
  console.log(highestReading(values));
}
