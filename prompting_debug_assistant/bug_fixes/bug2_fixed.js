#!/usr/bin/node
function countVowels(text) {
  const vowels = "aeiou";
  let count = 0;

  for (const char of text.toLowerCase()) {
    if (vowels.includes(char)) {
      count += 1;
    }
  }

  return count;
}

console.log(countVowels("Debugging Assistant"));
