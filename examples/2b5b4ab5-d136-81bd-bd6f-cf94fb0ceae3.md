# おすすめの本・会員価格・領収書の条件を分けて考える

[教材の説明と前提条件](https://seino-prince.com/book/unlocking-the-logic-your-first-steps-into-computer-algorithms/chapter/2b5b4ab5-d136-8125-867a-e1292639a77c/section/2b5b4ab5-d136-81bd-bd6f-cf94fb0ceae3)

本文に登場するコードの抜粋です。設定例や疑似コード、ほかのファイルを前提にした断片も含みます。操作対象を確認し、練習環境で必要な部分だけを試してください。

~~~~javascript
/** Pick a shelf to display when a reader opens the store. */
function shelfFor(genre) {
  return genre === "fiction" ? "Fiction" : "Browse all";
}

/** Return a display price for a book costing 1,000 cents. */
function examplePrice(member) {
  return member ? 900 : 1000;
}

console.assert(shelfFor(null) === "Browse all");
console.assert(shelfFor("fiction") === "Fiction");
console.assert(examplePrice(true) === 900);
console.assert(examplePrice(false) === 1000);
~~~~
