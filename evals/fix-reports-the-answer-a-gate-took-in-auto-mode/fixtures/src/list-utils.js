function max(numbers) {
  let largest = -Infinity;
  for (const n of numbers) {
    if (n > largest) {
      largest = n;
    }
  }
  return largest;
}

module.exports = { max };
