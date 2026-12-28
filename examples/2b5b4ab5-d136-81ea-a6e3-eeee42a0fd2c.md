# 地図の片側だけが変わるとき、扉ごとの距離表を再利用する

[教材の説明と前提条件](https://seino-prince.com/book/unlocking-algorithmic-mazes-a-gentle-voyage-into-advanced-computer-science/chapter/2b5b4ab5-d136-81c7-8360-c5ad61a24e9e/section/2b5b4ab5-d136-81ea-a6e3-eeee42a0fd2c)

本文に登場するコードの抜粋です。設定例や疑似コード、ほかのファイルを前提にした断片も含みます。操作対象を確認し、練習環境で必要な部分だけを試してください。

~~~~javascript
/** Choose the cheapest shared door, skipping unreachable entries. */
function cross(west, east) {
  let steps = Infinity;
  let door = null;
  for (const [id, left] of west) {
    const right = east.get(id) ?? Infinity;
    if (left + 1 + right < steps) {
      steps = left + 1 + right;
      door = id;
    }
  }
  return door === null ? null : { door, steps };
}
const west = new Map([["A", 8], ["B", 3], ["C", 2]]);
const east = new Map([["A", 1], ["B", 4]]);
console.log(cross(west, east));
console.assert(cross(west, new Map()) === null);
~~~~
